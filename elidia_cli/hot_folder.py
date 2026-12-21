"""Hot Folder — ingest documents dropped into a folder into the RAG knowledge base.

A user designates one folder. Every supported document dropped into it is
extracted to text and stored in an AiUtils RAG collection, so the agent can
retrieve it in this and later sessions without being asked to read it again.

Design rules:

* **Honest state, never silent success.** A file whose format is unsupported,
  whose extractor is missing, that looks like a credential, or that exceeds a
  size cap is recorded with the reason and shown in the status list. It is
  never counted as ingested.
* **No duplicates.** A file is re-processed only when its size or mtime
  changes. Unchanged files are skipped without even reading them.
* **No secrets leave the machine.** Hidden files, credential-shaped names
  (``.env``, ``id_rsa``, ``*.pem``, ...), symlinks and anything inside
  Elidia's own home are skipped.
* **No destructive follow-up.** Removing a file from the folder marks its
  state row ``missing``; the ingested copy stays in the knowledge base. RAG
  document deletion is not performed here.
* **No invented parsers.** Office formats go through the repo's lazy-install
  allowlist (``tools.lazy_deps``); when the package cannot be installed the
  file fails with the install hint instead of being skipped silently.
"""

from __future__ import annotations

import codecs
import html
import json
import logging
import os
import re
import threading
import time
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Tuple

from elidia_cli.config import get_elidia_home, load_config

logger = logging.getLogger(__name__)

# ---------------------------------------------------------------------------
# Constants
# ---------------------------------------------------------------------------

CONFIG_SECTION = "hot_folder"
STATE_FILENAME = "hot_folder_state.json"
DEFAULT_COLLECTION = "hot-folder"
DEFAULT_POLL_SECONDS = 30
MIN_POLL_SECONDS = 5
MAX_POLL_SECONDS = 3600
# Same ceiling the aiutils_rag_ingest tool enforces. Longer text is split on
# paragraph boundaries into several documents rather than truncated, so nothing
# the user dropped silently disappears.
MAX_INGEST_CHARS = 200_000
# A single scan is bounded so a misconfigured folder (a synced drive, a
# build tree) cannot pin the watcher thread for minutes.
MAX_FILES_PER_SCAN = 2_000
MAX_DIRECTORY_DEPTH = 8
MAX_TEXT_FILE_BYTES = 5 * 1024 * 1024
MAX_OFFICE_FILE_BYTES = 25 * 1024 * 1024
# Rows kept in the state file. Older ``missing`` rows are pruned first.
MAX_STATE_ROWS = 5_000
STATUS_LIST_LIMIT = 50

TEXT_EXTENSIONS = frozenset(
    {
        ".txt",
        ".md",
        ".markdown",
        ".rst",
        ".log",
        ".csv",
        ".tsv",
        ".json",
        ".yaml",
        ".yml",
        ".ini",
        ".toml",
        ".xml",
        ".html",
        ".htm",
    }
)

# Extension → lazy-deps feature. The feature names match the ``documents``
# extra in pyproject.toml (see tools/lazy_deps.py).
OFFICE_EXTENSIONS: Dict[str, str] = {
    ".pdf": "documents.pdf",
    ".docx": "documents.docx",
    ".xlsx": "documents.xlsx",
    ".pptx": "documents.pptx",
}

_EXCLUDED_DIRS = frozenset(
    {
        ".git",
        ".hg",
        ".svn",
        "node_modules",
        "__pycache__",
        ".venv",
        "venv",
        "dist",
        "build",
        ".cache",
    }
)

# Credential-shaped file names. Matched against the bare name, case-insensitive.
_SECRET_NAME_RE = re.compile(
    r"^(?:"
    r"\.env(?:\..*)?"
    r"|id_rsa.*|id_ed25519.*|id_ecdsa.*"
    r"|credentials(?:\.json)?"
    r"|.*\.(?:pem|key|p12|pfx|kdbx|keystore|jks)"
    r")$",
    re.IGNORECASE,
)

_COLLECTION_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._-]{0,63}$")

_HTML_SCRIPT_RE = re.compile(r"<(script|style)\b[^>]*>.*?</\1\s*>", re.IGNORECASE | re.DOTALL)
_HTML_BREAK_RE = re.compile(r"<\s*(?:br|/p|/div|/li|/tr|/h[1-6])\s*/?\s*>", re.IGNORECASE)
_HTML_TAG_RE = re.compile(r"<[^>]+>")
_BLANK_LINES_RE = re.compile(r"\n{3,}")


class HotFolderError(ValueError):
    """A configuration or ingest problem that should be shown to the user."""


class ExtractionError(HotFolderError):
    """A document could not be turned into text. The message is user-facing."""


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------


def normalize_hot_folder_config(raw: Any) -> Dict[str, Any]:
    """Return the effective config with defaults filled in and no validation."""
    raw = raw if isinstance(raw, dict) else {}

    path = raw.get("path")
    path = str(path).strip() if path else None
    collection = str(raw.get("collection") or "").strip() or DEFAULT_COLLECTION

    try:
        poll = int(raw.get("poll_seconds") or DEFAULT_POLL_SECONDS)
    except (TypeError, ValueError):
        poll = DEFAULT_POLL_SECONDS
    poll = max(MIN_POLL_SECONDS, min(poll, MAX_POLL_SECONDS))

    return {
        "enabled": bool(raw.get("enabled", False)),
        "path": path or None,
        "collection": collection,
        "recursive": bool(raw.get("recursive", False)),
        "poll_seconds": poll,
    }


def validate_hot_folder_config(raw: Any, *, home: Optional[Path] = None) -> Dict[str, Any]:
    """Validate and canonicalise a config update.

    Raises :class:`HotFolderError` with a user-facing message. ``home``
    overrides Elidia's home for tests.
    """
    cfg = normalize_hot_folder_config(raw)

    if cfg["enabled"] and not cfg["path"]:
        raise HotFolderError("Choose a folder before turning the hot folder on.")

    if not _COLLECTION_RE.match(cfg["collection"]):
        raise HotFolderError(
            "Collection names start with a letter or digit and use only letters, "
            "digits, '.', '_' and '-' (64 characters max)."
        )

    if cfg["path"]:
        candidate = Path(cfg["path"]).expanduser()
        if not candidate.exists():
            raise HotFolderError(f"{candidate} does not exist.")
        if not candidate.is_dir():
            raise HotFolderError(f"{candidate} is not a folder.")
        resolved = candidate.resolve()

        if resolved == Path(resolved.anchor):
            raise HotFolderError(
                "The filesystem root is not a usable hot folder — choose a dedicated folder."
            )
        if resolved == Path.home().resolve():
            raise HotFolderError(
                "Your home folder is not a usable hot folder — choose a dedicated folder."
            )
        elidia_home = (home or get_elidia_home()).expanduser().resolve()
        if resolved == elidia_home or elidia_home in resolved.parents:
            raise HotFolderError(
                "That folder is inside Elidia's own home, where config, logs and "
                "credentials live. Choose a different folder."
            )

        cfg["path"] = str(resolved)

    return cfg


def save_hot_folder_config(raw: Any) -> Dict[str, Any]:
    """Validate ``raw``, persist it under ``config.yaml`` and return it.

    Persisting goes through :func:`elidia_cli.config.save_config` so the
    normal write path (permissions, atomic replace) is used.
    """
    from elidia_cli.config import save_config

    cfg = validate_hot_folder_config(raw)
    config = load_config()
    config[CONFIG_SECTION] = cfg
    save_config(config)
    return cfg


# ---------------------------------------------------------------------------
# State file
# ---------------------------------------------------------------------------


def state_path() -> Path:
    return get_elidia_home() / STATE_FILENAME


def _empty_state() -> Dict[str, Any]:
    return {"version": 1, "last_scan_at": None, "files": {}}


def load_state() -> Dict[str, Any]:
    """Read the state file. A corrupt file yields an empty state, never a crash."""
    path = state_path()
    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        return _empty_state()
    except (OSError, ValueError) as exc:
        logger.warning("hot folder state is unreadable, starting fresh: %s", exc)
        return _empty_state()

    if not isinstance(raw, dict):
        return _empty_state()
    files = raw.get("files")
    state = _empty_state()
    state["last_scan_at"] = raw.get("last_scan_at")
    state["files"] = files if isinstance(files, dict) else {}
    return state


def _prune_state_files(files: Dict[str, Any]) -> None:
    """Keep the state file bounded, dropping stale ``missing`` rows first."""
    if len(files) <= MAX_STATE_ROWS:
        return

    def _sort_key(item: Tuple[str, Any]) -> Tuple[int, str]:
        row = item[1] if isinstance(item[1], dict) else {}
        missing_first = 0 if row.get("status") == "missing" else 1
        return (missing_first, str(row.get("at") or ""))

    for key, _ in sorted(files.items(), key=_sort_key)[: len(files) - MAX_STATE_ROWS]:
        files.pop(key, None)


def _write_state(state: Dict[str, Any]) -> None:
    files = state.get("files")
    if isinstance(files, dict):
        _prune_state_files(files)

    path = state_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(f"{path.name}.tmp")
    payload = json.dumps(state, ensure_ascii=False, indent=2, sort_keys=True)
    # 0600: the file lists absolute paths the user dropped, which can be
    # sensitive on a shared machine.
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp, path)
    except BaseException:
        try:
            tmp.unlink()
        except OSError:
            pass
        raise


# ---------------------------------------------------------------------------
# Extraction
# ---------------------------------------------------------------------------


def _read_text(path: Path) -> Tuple[str, str]:
    """Decode a text file. Returns ``(text, encoding)``.

    utf-8 (with or without BOM) is tried first, then utf-16 when a BOM is
    present, then cp1252. The encoding is reported so a lossy decode is
    visible rather than assumed clean.
    """
    raw = path.read_bytes()
    if raw.startswith(codecs.BOM_UTF8):
        return raw.decode("utf-8-sig"), "utf-8"
    if raw.startswith((codecs.BOM_UTF16_LE, codecs.BOM_UTF16_BE)):
        return raw.decode("utf-16"), "utf-16"
    try:
        return raw.decode("utf-8"), "utf-8"
    except UnicodeDecodeError:
        return raw.decode("cp1252", errors="replace"), "cp1252 (lossy)"


def _html_to_text(raw: str) -> str:
    without_scripts = _HTML_SCRIPT_RE.sub(" ", raw)
    with_breaks = _HTML_BREAK_RE.sub("\n", without_scripts)
    stripped = _HTML_TAG_RE.sub(" ", with_breaks)
    return _BLANK_LINES_RE.sub("\n\n", html.unescape(stripped)).strip()


def _ensure_office_parser(feature: str) -> None:
    from tools.lazy_deps import FeatureUnavailable, ensure

    try:
        ensure(feature, prompt=False)
    except FeatureUnavailable as exc:
        raise ExtractionError(
            f"Reading this file type needs {feature}, which is not installed "
            f"({exc}). Install it and the next scan will pick the file up."
        ) from exc


def _extract_pdf(path: Path) -> Tuple[str, Dict[str, Any]]:
    _ensure_office_parser("documents.pdf")
    try:
        from pypdf import PdfReader
    except ImportError as exc:  # pragma: no cover - ensure() would have failed
        raise ExtractionError("pypdf is not importable.") from exc

    try:
        reader = PdfReader(str(path))
        if getattr(reader, "is_encrypted", False):
            raise ExtractionError(
                "This PDF is password-protected, so its text cannot be read."
            )
        pages: List[str] = []
        for index, page in enumerate(reader.pages, start=1):
            text = (page.extract_text() or "").strip()
            if text:
                pages.append(f"## Page {index}\n\n{text}")
    except ExtractionError:
        raise
    except Exception as exc:
        raise ExtractionError(f"pypdf could not read this PDF: {exc}") from exc

    if not pages:
        raise ExtractionError(
            "No extractable text — this looks like a scanned PDF. OCR is not "
            "available in the hot folder; run OCR on it first."
        )
    return "\n\n".join(pages), {"pages": len(pages)}


def _extract_docx(path: Path) -> Tuple[str, Dict[str, Any]]:
    _ensure_office_parser("documents.docx")
    try:
        from docx import Document
    except ImportError as exc:  # pragma: no cover
        raise ExtractionError("python-docx is not importable.") from exc

    try:
        document = Document(str(path))
        blocks: List[str] = [p.text.strip() for p in document.paragraphs if p.text.strip()]
        for table in document.tables:
            for row in table.rows:
                cells = [cell.text.strip() for cell in row.cells]
                line = " | ".join(cells).strip()
                if line.strip(" |"):
                    blocks.append(line)
    except Exception as exc:
        raise ExtractionError(f"python-docx could not read this document: {exc}") from exc

    if not blocks:
        raise ExtractionError("The document contains no text.")
    return "\n\n".join(blocks), {"tables": len(document.tables)}


def _extract_xlsx(path: Path) -> Tuple[str, Dict[str, Any]]:
    _ensure_office_parser("documents.xlsx")
    try:
        from openpyxl import load_workbook
    except ImportError as exc:  # pragma: no cover
        raise ExtractionError("openpyxl is not importable.") from exc

    workbook = None
    try:
        workbook = load_workbook(str(path), read_only=True, data_only=True)
        sheets: List[str] = []
        truncated = False
        for sheet in workbook.worksheets:
            lines = [f"## Sheet: {sheet.title}"]
            for row_index, row in enumerate(sheet.iter_rows(values_only=True), start=1):
                if row_index > 20_000:
                    truncated = True
                    lines.append("… sheet truncated at 20,000 rows …")
                    break
                cells = ["" if value is None else str(value) for value in row]
                if any(cell.strip() for cell in cells):
                    lines.append("\t".join(cells).rstrip())
            if len(lines) > 1:
                sheets.append("\n".join(lines))
        meta = {"sheets": len(workbook.worksheets), "truncated": truncated}
    except Exception as exc:
        raise ExtractionError(f"openpyxl could not read this workbook: {exc}") from exc
    finally:
        if workbook is not None:
            try:
                workbook.close()
            except Exception:  # pragma: no cover - close is best-effort
                pass

    if not sheets:
        raise ExtractionError("The workbook contains no non-empty cells.")
    return "\n\n".join(sheets), meta


def _extract_pptx(path: Path) -> Tuple[str, Dict[str, Any]]:
    _ensure_office_parser("documents.pptx")
    try:
        from pptx import Presentation
    except ImportError as exc:  # pragma: no cover
        raise ExtractionError("python-pptx is not importable.") from exc

    try:
        presentation = Presentation(str(path))
        slides: List[str] = []
        for index, slide in enumerate(presentation.slides, start=1):
            texts: List[str] = []
            for shape in slide.shapes:
                frame = getattr(shape, "text_frame", None)
                if frame is None:
                    continue
                text = (getattr(frame, "text", "") or "").strip()
                if text:
                    texts.append(text)
            if texts:
                slides.append(f"## Slide {index}\n\n" + "\n".join(texts))
    except Exception as exc:
        raise ExtractionError(f"python-pptx could not read this presentation: {exc}") from exc

    if not slides:
        raise ExtractionError("The presentation contains no text.")
    return "\n\n".join(slides), {"slides": len(slides)}


def extract_document(path: Path) -> Dict[str, Any]:
    """Extract ``path`` into text.

    Returns ``{"text", "format", "meta"}``. Raises :class:`ExtractionError`
    with a user-facing message when the file cannot be read.
    """
    suffix = path.suffix.lower()

    if suffix in TEXT_EXTENSIONS:
        text, encoding = _read_text(path)
        if suffix in {".html", ".htm"}:
            text = _html_to_text(text)
            meta: Dict[str, Any] = {"encoding": encoding, "html": True}
        else:
            meta = {"encoding": encoding}
        if not text.strip():
            raise ExtractionError("The file contains no text.")
        return {"text": text, "format": suffix.lstrip("."), "meta": meta}

    extractors: Dict[str, Callable[[Path], Tuple[str, Dict[str, Any]]]] = {
        ".pdf": _extract_pdf,
        ".docx": _extract_docx,
        ".xlsx": _extract_xlsx,
        ".pptx": _extract_pptx,
    }
    extractor = extractors.get(suffix)
    if extractor is None:
        raise ExtractionError(f"{suffix or 'No extension'} is not a supported document type.")

    text, meta = extractor(path)
    return {"text": text, "format": suffix.lstrip("."), "meta": meta}


def split_content(text: str, limit: int = MAX_INGEST_CHARS) -> List[str]:
    """Split ``text`` into parts no longer than ``limit``.

    Cuts on paragraph boundaries so each part stays readable, and hard-cuts a
    paragraph that is itself over the limit. Every character of ``text`` lands
    in exactly one part — the join of the result reproduces the input.
    """
    if limit <= 0:
        raise ValueError("limit must be positive")
    if len(text) <= limit:
        return [text]

    parts: List[str] = []
    start = 0
    total = len(text)
    while start < total:
        end = min(start + limit, total)
        if end < total:
            boundary = text.rfind("\n\n", start + 1, end)
            if boundary != -1:
                end = boundary + 2
        parts.append(text[start:end])
        start = end
    return [part for part in parts if part.strip()]


# ---------------------------------------------------------------------------
# Scanning
# ---------------------------------------------------------------------------


def _skip_reason(path: Path, *, size: Optional[int] = None) -> Optional[str]:
    """Return why ``path`` must not be ingested, or ``None`` when it may be."""
    name = path.name

    if _SECRET_NAME_RE.match(name):
        return (
            "Looks like a credential file, so it is skipped — keys and passwords "
            "never go to the knowledge base."
        )
    if name.startswith("."):
        return "Hidden files are skipped."
    if path.is_symlink():
        return "Symlinks are skipped so the folder cannot pull in files from outside it."

    suffix = path.suffix.lower()
    if suffix not in TEXT_EXTENSIONS and suffix not in OFFICE_EXTENSIONS:
        return f"{suffix or 'No extension'} is not a supported document type."

    if size is None:
        try:
            size = path.stat().st_size
        except OSError as exc:
            return f"Could not read the file size: {exc}"
    if size == 0:
        return "Empty file."

    cap = MAX_OFFICE_FILE_BYTES if suffix in OFFICE_EXTENSIONS else MAX_TEXT_FILE_BYTES
    if size > cap:
        return f"{size / 1_000_000:.1f} MB is larger than the {cap // 1_000_000} MB limit."
    return None


def iter_documents(cfg: Dict[str, Any]) -> List[Path]:
    """Return the candidate files in the configured folder.

    Skips excluded directories and symlinked directories during traversal, and
    stops at :data:`MAX_FILES_PER_SCAN`.
    """
    root_value = cfg.get("path")
    if not root_value:
        return []
    root = Path(root_value)
    if not root.is_dir():
        return []

    found: List[Path] = []
    recursive = bool(cfg.get("recursive"))

    def _walk(directory: Path, depth: int) -> None:
        if len(found) >= MAX_FILES_PER_SCAN:
            return
        try:
            entries = sorted(directory.iterdir(), key=lambda p: p.name.lower())
        except OSError as exc:
            logger.warning("hot folder: cannot list %s: %s", directory, exc)
            return
        for entry in entries:
            if len(found) >= MAX_FILES_PER_SCAN:
                return
            try:
                if entry.is_symlink():
                    # Listed so the status row explains why it was skipped;
                    # never followed, and never recursed into.
                    if entry.is_file():
                        found.append(entry)
                    continue
                if entry.is_dir():
                    if recursive and depth < MAX_DIRECTORY_DEPTH and entry.name not in _EXCLUDED_DIRS:
                        _walk(entry, depth + 1)
                    continue
                if entry.is_file():
                    found.append(entry)
            except OSError as exc:
                logger.warning("hot folder: cannot stat %s: %s", entry, exc)

    _walk(root, 0)
    return found


def _fingerprint(path: Path) -> Dict[str, int]:
    stat = path.stat()
    return {"size": stat.st_size, "mtime_ns": stat.st_mtime_ns}


def _default_ingest(*, collection: str, content: str, title: str, source_ref: str) -> Any:
    from tools import aiutils_client

    if not aiutils_client.check_aiutils_requirements():
        raise HotFolderError(
            "The AiUtils SDK or Developer API key is missing, so documents cannot "
            "be stored. Add the key in Settings → Keys."
        )
    client = aiutils_client.get_client()
    return client.rag.ingest(
        collection=collection,
        content=content,
        title=title,
        source_ref=source_ref,
        source_type="file",
    )


def _ingest_error_message(exc: Exception) -> str:
    try:
        from tools import aiutils_client

        handled = aiutils_client.handle_sdk_error(exc, action="hot folder ingest")
    except Exception:  # pragma: no cover - helper is best-effort
        handled = None
    return handled or f"Could not store the document: {exc}"


def _ingest_document(
    path: Path,
    cfg: Dict[str, Any],
    ingest: Callable[..., Any],
) -> Dict[str, Any]:
    extracted = extract_document(path)
    text = extracted["text"]
    parts = split_content(text)

    document_ids: List[str] = []
    chunks = 0
    skipped_parts = 0
    for index, part in enumerate(parts, start=1):
        title = path.name if len(parts) == 1 else f"{path.name} (part {index}/{len(parts)})"
        result = ingest(
            collection=cfg["collection"],
            content=part,
            title=title,
            source_ref=str(path),
        )
        document_id = str(getattr(result, "document_id", "") or "")
        if document_id:
            document_ids.append(document_id)
        chunks += int(getattr(result, "chunks", 0) or 0)
        if bool(getattr(result, "skipped", False)):
            skipped_parts += 1

    return {
        "status": "ingested",
        "document_id": document_ids[0] if document_ids else None,
        "document_ids": document_ids,
        "chunks": chunks,
        "parts": len(parts),
        "skipped": skipped_parts == len(parts),
        "format": extracted["format"],
        "meta": extracted["meta"],
        "reason": None,
    }


_SCAN_LOCK = threading.Lock()
_LAST_RESULT: Optional[Dict[str, Any]] = None
_LAST_ERROR: Optional[str] = None


def scan_once(
    *,
    config: Optional[Dict[str, Any]] = None,
    ingest: Optional[Callable[..., Any]] = None,
    state: Optional[Dict[str, Any]] = None,
    now: Optional[str] = None,
) -> Dict[str, Any]:
    """Scan the folder once and ingest new or changed documents.

    Returns a summary dict. Never raises for a per-file problem — those are
    recorded on the file row. Raises nothing for a disabled/missing config;
    the summary says so.
    """
    global _LAST_RESULT, _LAST_ERROR

    if not _SCAN_LOCK.acquire(blocking=False):
        return {"status": "busy", "message": "A scan is already running."}

    try:
        cfg = config or normalize_hot_folder_config(load_config().get(CONFIG_SECTION))
        if not cfg.get("enabled") or not cfg.get("path"):
            summary = {
                "status": "disabled",
                "message": "The hot folder is turned off or has no folder selected.",
            }
            _LAST_RESULT = summary
            return summary

        stamp = now or time.strftime("%Y-%m-%dT%H:%M:%S%z")
        ingest_fn = ingest or _default_ingest
        state = state if state is not None else load_state()
        files: Dict[str, Any] = state.setdefault("files", {})

        rows: List[Dict[str, Any]] = []
        counts = {"ingested": 0, "unchanged": 0, "failed": 0, "skipped": 0}
        seen: set[str] = set()

        candidates = iter_documents(cfg)
        if len(candidates) >= MAX_FILES_PER_SCAN:
            logger.warning(
                "hot folder: reached the %d file limit; remaining files wait for "
                "the next scan",
                MAX_FILES_PER_SCAN,
            )

        for path in candidates:
            key = str(path)
            seen.add(key)
            previous = files.get(key) if isinstance(files.get(key), dict) else {}

            try:
                fingerprint = _fingerprint(path)
            except OSError as exc:
                row = {
                    "path": key,
                    "name": path.name,
                    "status": "failed",
                    "reason": f"Could not read the file: {exc}",
                    "at": stamp,
                }
                files[key] = {**previous, **row}
                rows.append(row)
                counts["failed"] += 1
                continue

            unchanged = (
                previous.get("status") == "ingested"
                and previous.get("size") == fingerprint["size"]
                and previous.get("mtime_ns") == fingerprint["mtime_ns"]
            )
            if unchanged:
                counts["unchanged"] += 1
                continue

            skip = _skip_reason(path, size=fingerprint["size"])
            if skip:
                row = {
                    "path": key,
                    "name": path.name,
                    "status": "skipped",
                    "reason": skip,
                    "at": stamp,
                    **fingerprint,
                }
                files[key] = {**previous, **row}
                rows.append(row)
                counts["skipped"] += 1
                continue

            try:
                result = _ingest_document(path, cfg, ingest_fn)
            except ExtractionError as exc:
                row = {
                    "path": key,
                    "name": path.name,
                    "status": "failed",
                    "reason": str(exc),
                    "at": stamp,
                    **fingerprint,
                }
                files[key] = {**previous, **row}
                rows.append(row)
                counts["failed"] += 1
                continue
            except Exception as exc:
                logger.warning("hot folder: ingest failed for %s: %s", path, exc)
                row = {
                    "path": key,
                    "name": path.name,
                    "status": "failed",
                    "reason": _ingest_error_message(exc),
                    "at": stamp,
                    **fingerprint,
                }
                files[key] = {**previous, **row}
                rows.append(row)
                counts["failed"] += 1
                continue

            row = {
                "path": key,
                "name": path.name,
                "status": "ingested",
                "reason": None,
                "at": stamp,
                **fingerprint,
                **result,
            }
            files[key] = row
            rows.append(row)
            counts["ingested"] += 1

        # Files that vanished from the folder: the ingested copy stays, but the
        # status must not claim the file is still there.
        for key, previous in list(files.items()):
            if key in seen or not isinstance(previous, dict):
                continue
            if previous.get("status") == "missing":
                continue
            if Path(key).exists():
                continue
            files[key] = {
                **previous,
                "status": "missing",
                "reason": (
                    "The file is no longer in the folder. Its ingested copy stays "
                    "in the knowledge base; delete the document there if you want it gone."
                ),
                "at": stamp,
            }

        state["last_scan_at"] = stamp
        _write_state(state)

        summary = {
            "status": "ok",
            "scanned": len(candidates),
            "ingested": counts["ingested"],
            "unchanged": counts["unchanged"],
            "failed": counts["failed"],
            "skipped": counts["skipped"],
            "last_scan_at": stamp,
            "collection": cfg["collection"],
            "files": rows,
        }
        _LAST_RESULT = summary
        _LAST_ERROR = None
        return summary
    except Exception as exc:  # noqa: BLE001 - the watcher must keep running
        _LAST_ERROR = str(exc)
        logger.exception("hot folder scan failed")
        raise
    finally:
        _SCAN_LOCK.release()


# ---------------------------------------------------------------------------
# Status
# ---------------------------------------------------------------------------


def _recent_files(state: Dict[str, Any], limit: int = STATUS_LIST_LIMIT) -> List[Dict[str, Any]]:
    files = state.get("files")
    if not isinstance(files, dict):
        return []
    rows = [row for row in files.values() if isinstance(row, dict)]
    rows.sort(key=lambda row: str(row.get("at") or ""), reverse=True)
    return [
        {
            "name": row.get("name"),
            "path": row.get("path"),
            "status": row.get("status"),
            "reason": row.get("reason"),
            "chunks": row.get("chunks", 0),
            "at": row.get("at"),
        }
        for row in rows[:limit]
    ]


def _aiutils_ready() -> bool:
    try:
        from tools import aiutils_client

        return bool(aiutils_client.check_aiutils_requirements())
    except Exception:  # pragma: no cover - an import problem is "not ready"
        return False


def status() -> Dict[str, Any]:
    """Everything the settings page needs, in one read."""
    cfg = normalize_hot_folder_config(load_config().get(CONFIG_SECTION))
    state = load_state()
    watcher = _WATCHER
    return {
        "config": cfg,
        "watcher_running": bool(watcher and watcher.is_running()),
        "scanning": _SCAN_LOCK.locked(),
        "last_scan_at": state.get("last_scan_at"),
        "last_summary": _LAST_RESULT,
        "last_error": _LAST_ERROR,
        "files": _recent_files(state),
        "aiutils_ready": _aiutils_ready(),
        "supported_extensions": sorted(set(TEXT_EXTENSIONS) | set(OFFICE_EXTENSIONS)),
        "limits": {
            "max_text_mb": MAX_TEXT_FILE_BYTES // 1_000_000,
            "max_office_mb": MAX_OFFICE_FILE_BYTES // 1_000_000,
            "max_files_per_scan": MAX_FILES_PER_SCAN,
        },
    }


# ---------------------------------------------------------------------------
# Watcher
# ---------------------------------------------------------------------------


class HotFolderWatcher:
    """A daemon thread that rescans the folder on an interval.

    The interval and enabled flag are re-read from config every cycle, so a
    settings change takes effect without restarting the process.
    """

    def __init__(self) -> None:
        self._thread: Optional[threading.Thread] = None
        self._stop = threading.Event()
        self._wake = threading.Event()
        self._lock = threading.Lock()
        self._scans = 0

    def is_running(self) -> bool:
        thread = self._thread
        return bool(thread and thread.is_alive())

    def start(self) -> bool:
        with self._lock:
            if self.is_running():
                return False
            self._stop.clear()
            self._wake.clear()
            self._thread = threading.Thread(
                target=self._run, name="elidia-hot-folder", daemon=True
            )
            self._thread.start()
            return True

    def stop(self, *, timeout: float = 5.0) -> bool:
        with self._lock:
            thread = self._thread
            if not thread:
                return False
            self._stop.set()
            self._wake.set()
        thread.join(timeout=timeout)
        with self._lock:
            self._thread = None
        return not thread.is_alive()

    def request_scan(self) -> None:
        self._wake.set()

    def _run(self) -> None:
        while not self._stop.is_set():
            interval = DEFAULT_POLL_SECONDS
            try:
                cfg = normalize_hot_folder_config(load_config().get(CONFIG_SECTION))
                interval = cfg["poll_seconds"]
                if cfg["enabled"] and cfg["path"]:
                    scan_once(config=cfg)
                    self._scans += 1
            except Exception:  # noqa: BLE001 - one bad cycle must not kill the thread
                logger.exception("hot folder watcher cycle failed")

            if self._stop.is_set():
                break
            self._wake.wait(interval)
            self._wake.clear()


_WATCHER: Optional[HotFolderWatcher] = None
_WATCHER_LOCK = threading.Lock()


def _watcher_disabled_by_env() -> bool:
    return os.environ.get("ELIDIA_DISABLE_HOT_FOLDER", "").strip().lower() in {
        "1",
        "true",
        "yes",
        "on",
    }


def get_watcher() -> HotFolderWatcher:
    global _WATCHER
    with _WATCHER_LOCK:
        if _WATCHER is None:
            _WATCHER = HotFolderWatcher()
        return _WATCHER


def start_watcher_if_enabled() -> bool:
    """Start the watcher when config enables it. Returns whether it is running."""
    if _watcher_disabled_by_env():
        return False
    cfg = normalize_hot_folder_config(load_config().get(CONFIG_SECTION))
    if not cfg["enabled"] or not cfg["path"]:
        return False
    return get_watcher().start()


def apply_config(cfg: Dict[str, Any]) -> None:
    """Start or stop the watcher to match ``cfg``."""
    if _watcher_disabled_by_env():
        return
    watcher = get_watcher()
    if cfg.get("enabled") and cfg.get("path"):
        watcher.start()
    else:
        watcher.stop()


def stop_watcher() -> None:
    global _WATCHER
    with _WATCHER_LOCK:
        watcher = _WATCHER
    if watcher is not None:
        watcher.stop()


def request_scan() -> Dict[str, Any]:
    """Start a scan in the background unless one is already running."""
    global _LAST_ERROR

    if _SCAN_LOCK.locked():
        return {"started": False, "running": True, "message": "A scan is already running."}

    def _run() -> None:
        global _LAST_ERROR
        try:
            scan_once()
        except Exception as exc:  # noqa: BLE001 - surfaced through status()
            _LAST_ERROR = str(exc)

    _LAST_ERROR = None
    threading.Thread(target=_run, name="elidia-hot-folder-scan", daemon=True).start()
    return {"started": True, "running": True}


__all__ = [
    "CONFIG_SECTION",
    "DEFAULT_COLLECTION",
    "ExtractionError",
    "HotFolderError",
    "HotFolderWatcher",
    "MAX_INGEST_CHARS",
    "OFFICE_EXTENSIONS",
    "TEXT_EXTENSIONS",
    "apply_config",
    "extract_document",
    "get_watcher",
    "iter_documents",
    "load_state",
    "normalize_hot_folder_config",
    "request_scan",
    "save_hot_folder_config",
    "scan_once",
    "split_content",
    "start_watcher_if_enabled",
    "state_path",
    "status",
    "stop_watcher",
    "validate_hot_folder_config",
]

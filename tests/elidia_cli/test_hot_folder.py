"""Tests for elidia_cli.hot_folder — document extraction and ingestion state."""

from __future__ import annotations

import json
import os
import stat
import sys
from pathlib import Path
from types import SimpleNamespace

import pytest

from elidia_cli import hot_folder


@pytest.fixture(autouse=True)
def _reset_module_state():
    hot_folder._LAST_RESULT = None
    hot_folder._LAST_ERROR = None
    yield
    hot_folder._LAST_RESULT = None
    hot_folder._LAST_ERROR = None


@pytest.fixture
def ingest_calls():
    """A fake ingest callable that records every call and succeeds."""
    calls = []

    def _ingest(*, collection, content, title, source_ref):
        calls.append(
            {
                "collection": collection,
                "content": content,
                "title": title,
                "source_ref": source_ref,
            }
        )
        return SimpleNamespace(document_id=f"doc-{len(calls)}", chunks=2, skipped=False)

    _ingest.calls = calls
    return _ingest


def _cfg(folder: Path, **overrides) -> dict:
    cfg = hot_folder.normalize_hot_folder_config(
        {"enabled": True, "path": str(folder), "collection": "inbox", **overrides}
    )
    return cfg


# ---------------------------------------------------------------------------
# Extraction
# ---------------------------------------------------------------------------


def test_extracts_plain_text(tmp_path):
    path = tmp_path / "notes.md"
    path.write_text("# Title\n\nSome notes.", encoding="utf-8")

    result = hot_folder.extract_document(path)

    assert result["format"] == "md"
    assert result["text"].startswith("# Title")
    assert result["meta"]["encoding"] == "utf-8"


def test_html_is_reduced_to_text(tmp_path):
    path = tmp_path / "page.html"
    path.write_text(
        "<html><head><style>p{color:red}</style>"
        "<script>alert('x')</script></head>"
        "<body><h1>Quarterly</h1><p>Revenue &amp; costs</p></body></html>",
        encoding="utf-8",
    )

    result = hot_folder.extract_document(path)

    assert "Quarterly" in result["text"]
    assert "Revenue & costs" in result["text"]
    # Scripts and styles must not leak into the knowledge base as text.
    assert "alert(" not in result["text"]
    assert "color:red" not in result["text"]
    assert "<h1>" not in result["text"]


def test_csv_is_kept_verbatim(tmp_path):
    path = tmp_path / "ledger.csv"
    path.write_text("date,amount\n2026-01-01,100\n", encoding="utf-8")

    result = hot_folder.extract_document(path)

    assert result["format"] == "csv"
    assert result["text"] == "date,amount\n2026-01-01,100\n"


def test_utf16_file_is_decoded(tmp_path):
    path = tmp_path / "wide.txt"
    path.write_bytes("wide characters".encode("utf-16"))

    result = hot_folder.extract_document(path)

    assert result["text"] == "wide characters"
    assert result["meta"]["encoding"] == "utf-16"


def test_whitespace_only_file_fails_honestly(tmp_path):
    path = tmp_path / "blank.txt"
    path.write_text("   \n\n\t\n", encoding="utf-8")

    with pytest.raises(hot_folder.ExtractionError, match="no text"):
        hot_folder.extract_document(path)


def test_unsupported_extension_is_reported(tmp_path):
    path = tmp_path / "photo.png"
    path.write_bytes(b"\x89PNG\r\n")

    with pytest.raises(hot_folder.ExtractionError, match="not a supported document type"):
        hot_folder.extract_document(path)


def test_office_extraction_names_the_missing_parser(tmp_path, monkeypatch):
    from tools import lazy_deps

    def _refuse(feature, *, prompt=True):
        raise lazy_deps.FeatureUnavailable(feature, (), "lazy installs disabled")

    monkeypatch.setattr(lazy_deps, "ensure", _refuse)
    path = tmp_path / "report.pdf"
    path.write_bytes(b"%PDF-1.4")

    with pytest.raises(hot_folder.ExtractionError) as excinfo:
        hot_folder.extract_document(path)

    message = str(excinfo.value)
    assert "documents.pdf" in message
    assert "not installed" in message


def test_split_content_keeps_every_character():
    text = "\n\n".join(["A" * 70, "B" * 70, "C" * 30])

    parts = hot_folder.split_content(text, limit=100)

    assert all(len(part) <= 100 for part in parts)
    assert "".join(parts) == text


def test_split_content_hard_splits_one_huge_paragraph():
    parts = hot_folder.split_content("X" * 250, limit=100)

    assert [len(part) for part in parts] == [100, 100, 50]


# ---------------------------------------------------------------------------
# Scan behaviour
# ---------------------------------------------------------------------------


def test_scan_ingests_with_collection_title_and_source(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    path = folder / "brief.txt"
    path.write_text("The brief.", encoding="utf-8")

    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    assert summary["status"] == "ok"
    assert summary["ingested"] == 1
    assert ingest_calls.calls == [
        {
            "collection": "inbox",
            "content": "The brief.",
            "title": "brief.txt",
            "source_ref": str(path),
        }
    ]
    assert summary["files"][0]["document_id"] == "doc-1"


def test_unchanged_file_is_not_read_or_reingested(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    path = folder / "once.txt"
    path.write_text("Only once.", encoding="utf-8")

    state = {}
    first = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)
    second = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)

    assert first["ingested"] == 1
    assert second["ingested"] == 0
    assert second["unchanged"] == 1
    assert len(ingest_calls.calls) == 1


def test_changed_file_is_reingested(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    path = folder / "live.txt"
    path.write_text("Version one.", encoding="utf-8")

    state = {}
    hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)

    path.write_text("Version two, edited.", encoding="utf-8")
    os.utime(path, ns=(path.stat().st_atime_ns, path.stat().st_mtime_ns + 1_000_000_000))
    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)

    assert summary["ingested"] == 1
    assert [call["content"] for call in ingest_calls.calls] == ["Version one.", "Version two, edited."]


def test_secret_and_hidden_files_never_reach_the_ingest(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / ".env").write_text("API_KEY=super-secret\n", encoding="utf-8")
    (folder / "id_rsa").write_text("private\n", encoding="utf-8")
    (folder / "server.pem").write_text("cert\n", encoding="utf-8")
    (folder / ".hidden-notes.txt").write_text("hidden\n", encoding="utf-8")
    (folder / "keep.txt").write_text("keep me\n", encoding="utf-8")

    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    assert summary["ingested"] == 1
    assert summary["skipped"] == 4
    assert [call["title"] for call in ingest_calls.calls] == ["keep.txt"]
    reasons = {row["name"]: row["reason"] for row in summary["files"] if row["status"] == "skipped"}
    assert "credential" in reasons[".env"]
    assert "credential" in reasons["id_rsa"]
    assert "credential" in reasons["server.pem"]
    assert "Hidden" in reasons[".hidden-notes.txt"]


def test_oversized_file_is_skipped_with_the_limit(tmp_path, ingest_calls, monkeypatch):
    monkeypatch.setattr(hot_folder, "MAX_TEXT_FILE_BYTES", 10)
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "big.txt").write_text("far longer than ten bytes", encoding="utf-8")

    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    assert summary["skipped"] == 1
    assert ingest_calls.calls == []
    assert "larger than" in summary["files"][0]["reason"]


def test_empty_file_is_skipped(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "empty.txt").write_text("", encoding="utf-8")

    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    assert summary["skipped"] == 1
    assert summary["files"][0]["reason"] == "Empty file."


def test_ingest_failure_is_recorded_not_hidden(tmp_path):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "doc.txt").write_text("text", encoding="utf-8")

    def _failing(**kwargs):
        raise RuntimeError("gateway unreachable")

    state = {}
    summary = hot_folder.scan_once(config=_cfg(folder), ingest=_failing, state=state)

    assert summary["failed"] == 1
    assert summary["ingested"] == 0
    row = summary["files"][0]
    assert row["status"] == "failed"
    assert "gateway unreachable" in row["reason"]
    # The failed fingerprint is stored, so a retry does not need a file change
    # to be noticed — the status simply is not "ingested".
    assert state["files"][str(folder / "doc.txt")]["status"] == "failed"


def test_failed_file_is_retried_on_the_next_scan(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "retry.txt").write_text("retry me", encoding="utf-8")

    def _failing(**kwargs):
        raise RuntimeError("first attempt failed")

    state = {}
    hot_folder.scan_once(config=_cfg(folder), ingest=_failing, state=state)
    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)

    assert summary["ingested"] == 1
    assert len(ingest_calls.calls) == 1


def test_deleted_file_is_marked_missing_and_rag_is_untouched(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    path = folder / "temporary.txt"
    path.write_text("temporary", encoding="utf-8")

    state = {}
    hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)
    path.unlink()
    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state=state)

    assert summary["ingested"] == 0
    assert len(ingest_calls.calls) == 1  # no second call, nothing deleted
    row = state["files"][str(path)]
    assert row["status"] == "missing"
    assert "stays in the knowledge base" in row["reason"]


def test_scan_is_disabled_when_turned_off(tmp_path, ingest_calls):
    summary = hot_folder.scan_once(
        config=hot_folder.normalize_hot_folder_config({"enabled": False, "path": str(tmp_path)}),
        ingest=ingest_calls,
        state={},
    )

    assert summary["status"] == "disabled"
    assert ingest_calls.calls == []


def test_scan_refuses_to_run_twice_concurrently(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "a.txt").write_text("a", encoding="utf-8")

    assert hot_folder._SCAN_LOCK.acquire(blocking=False)
    try:
        summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})
    finally:
        hot_folder._SCAN_LOCK.release()

    assert summary["status"] == "busy"
    assert ingest_calls.calls == []


def test_recursive_scan_skips_excluded_directories(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    (folder / "nested").mkdir(parents=True)
    (folder / "node_modules").mkdir()
    (folder / "top.txt").write_text("top", encoding="utf-8")
    (folder / "nested" / "deep.txt").write_text("deep", encoding="utf-8")
    (folder / "node_modules" / "vendor.txt").write_text("vendor", encoding="utf-8")

    flat = hot_folder.iter_documents(_cfg(folder))
    recursive = hot_folder.iter_documents(_cfg(folder, recursive=True))

    assert [path.name for path in flat] == ["top.txt"]
    assert sorted(path.name for path in recursive) == ["deep.txt", "top.txt"]


@pytest.mark.skipif(sys.platform == "win32", reason="symlink creation needs privileges on Windows")
def test_symlinked_file_is_skipped(tmp_path, ingest_calls):
    outside = tmp_path / "outside.txt"
    outside.write_text("secret outside the folder", encoding="utf-8")
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "link.txt").symlink_to(outside)

    summary = hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    assert summary["skipped"] == 1
    assert ingest_calls.calls == []
    assert "Symlinks" in summary["files"][0]["reason"]


def test_state_file_lists_paths_with_owner_only_permissions(tmp_path, ingest_calls):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "doc.txt").write_text("doc", encoding="utf-8")

    hot_folder.scan_once(config=_cfg(folder), ingest=ingest_calls, state={})

    path = hot_folder.state_path()
    payload = json.loads(path.read_text(encoding="utf-8"))
    assert str(folder / "doc.txt") in payload["files"]
    if sys.platform != "win32":
        assert stat.S_IMODE(path.stat().st_mode) == 0o600


# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------


def test_config_defaults_are_off(tmp_path):
    cfg = hot_folder.normalize_hot_folder_config(None)

    assert cfg == {
        "enabled": False,
        "path": None,
        "collection": "hot-folder",
        "recursive": False,
        "poll_seconds": 30,
    }


def test_config_rejects_missing_folder(tmp_path):
    with pytest.raises(hot_folder.HotFolderError, match="does not exist"):
        hot_folder.validate_hot_folder_config({"enabled": True, "path": str(tmp_path / "nope")})


def test_config_rejects_a_file_as_folder(tmp_path):
    file_path = tmp_path / "a.txt"
    file_path.write_text("x", encoding="utf-8")

    with pytest.raises(hot_folder.HotFolderError, match="not a folder"):
        hot_folder.validate_hot_folder_config({"path": str(file_path)})


def test_config_rejects_enabling_without_a_folder():
    with pytest.raises(hot_folder.HotFolderError, match="Choose a folder"):
        hot_folder.validate_hot_folder_config({"enabled": True})


def test_config_rejects_elidia_home(tmp_path, monkeypatch):
    monkeypatch.setenv("ELIDIA_HOME", str(tmp_path / "home"))
    (tmp_path / "home").mkdir()

    with pytest.raises(hot_folder.HotFolderError, match="Elidia's own home"):
        hot_folder.validate_hot_folder_config({"path": str(tmp_path / "home")}, home=tmp_path / "home")


def test_config_rejects_home_directory(tmp_path, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path))

    with pytest.raises(hot_folder.HotFolderError, match="home folder"):
        hot_folder.validate_hot_folder_config({"path": str(tmp_path)})


def test_config_rejects_bad_collection_name(tmp_path):
    with pytest.raises(hot_folder.HotFolderError, match="Collection names"):
        hot_folder.validate_hot_folder_config(
            {"path": str(tmp_path), "collection": "has spaces"}
        )


def test_config_canonicalises_the_path(tmp_path):
    folder = tmp_path / "docs"
    folder.mkdir()

    cfg = hot_folder.validate_hot_folder_config({"path": str(folder / ".." / "docs")})

    assert cfg["path"] == str(folder.resolve())


def test_poll_seconds_is_clamped():
    cfg = hot_folder.normalize_hot_folder_config({"poll_seconds": 1})

    assert cfg["poll_seconds"] == hot_folder.MIN_POLL_SECONDS

    cfg = hot_folder.normalize_hot_folder_config({"poll_seconds": 999_999})
    assert cfg["poll_seconds"] == hot_folder.MAX_POLL_SECONDS


# ---------------------------------------------------------------------------
# Status
# ---------------------------------------------------------------------------


def test_status_reports_config_and_recent_files(tmp_path, ingest_calls, monkeypatch):
    folder = tmp_path / "inbox"
    folder.mkdir()
    (folder / "doc.txt").write_text("doc", encoding="utf-8")
    cfg = hot_folder.validate_hot_folder_config(_cfg(folder))

    monkeypatch.setattr(
        "elidia_cli.hot_folder.load_config", lambda: {"hot_folder": cfg}
    )
    hot_folder.scan_once(config=cfg, ingest=ingest_calls, state={})

    status = hot_folder.status()

    assert status["config"]["path"] == str(folder.resolve())
    assert status["files"][0]["name"] == "doc.txt"
    assert status["files"][0]["status"] == "ingested"
    assert status["last_scan_at"]
    assert ".pdf" in status["supported_extensions"]
    assert status["limits"]["max_files_per_scan"] == hot_folder.MAX_FILES_PER_SCAN


def test_status_never_reports_a_scan_result_it_did_not_get(tmp_path, monkeypatch):
    monkeypatch.setattr(
        "elidia_cli.hot_folder.load_config",
        lambda: {"hot_folder": {"enabled": False, "path": None}},
    )

    status = hot_folder.status()

    assert status["last_summary"] is None
    assert status["files"] == []
    assert status["watcher_running"] is False


def test_ingest_limit_matches_the_rag_tool_constant():
    # The hot folder splits at the same ceiling the ingest tool enforces; if
    # the tool's limit moves, the splitter must move with it.
    from tools.aiutils_rag import MAX_INGEST_CHARS

    assert hot_folder.MAX_INGEST_CHARS == MAX_INGEST_CHARS

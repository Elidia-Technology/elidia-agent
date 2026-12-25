"""Guard: no install path may pipe a web response into an interpreter.

2026-12-24 — Kaspersky Premium flagged ``elidia_cli/scripts/install.ps1``
(bundled in every 3.0.1+ wheel) as ``HEUR:Trojan.PowerShell.Generic`` and
blocked the download, so ``pip install elidia-agent-cli==3.0.x`` aborted with a
hash mismatch on the transferred body.  The trigger was the classic
download-and-execute one-liner in ``Install-Uv``.

Both platforms now download the installer to a file and run that file, which is
what ``install.sh`` already did.  This guard keeps the pattern out: piping a web
response straight into ``iex`` / ``sh`` hides the script from review and reads
to antivirus heuristics as generic malware.

Comment-only lines are skipped by the pattern detectors, because the scripts
legitimately discuss the old one-liner in their headers.  A separate test
asserts the raw text carries no such token at all: a static scanner does not
skip comments, so an explanatory mention is enough to keep the flag alive.
"""

from __future__ import annotations

import re
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]

# Executing text that arrived on a pipe.  The ``Invoke-Expression`` spelling is
# only checked in PowerShell source: Python docstrings mention it in prose.
_PS_HITS = (
    re.compile(r"\|\s*iex\b", re.IGNORECASE),
    re.compile(r"\biex\s*\(", re.IGNORECASE),
    re.compile(r"\bInvoke-Expression\b", re.IGNORECASE),
)
_PY_HITS = (
    re.compile(r"\|\s*iex\b", re.IGNORECASE),
    re.compile(r"\biex\s*\(", re.IGNORECASE),
)
_SH_PIPE = re.compile(r"\|\s*(?:sh|bash)\b")
# Every spelling of "run this text as code", matched anywhere — comments too.
_RAW_TOKENS = re.compile(
    r"\bInvoke-Expression\b|\biex\b|\birm\b|Invoke-RestMethod", re.IGNORECASE
)

# Files shipped in the wheel or printed to users, where a one-liner recommendation
# would send them straight back into the pattern this guard exists to ban.
_SHIPPED_SCRIPT_FILES = (
    "scripts/install.ps1",
    "scripts/install.sh",
    "elidia_cli/managed_uv.py",
    "elidia_cli/uninstall.py",
)


def _code_lines(text: str):
    """Yield (line_number, line) for every non-comment line."""
    for lineno, line in enumerate(text.splitlines(), start=1):
        if line.strip().startswith("#"):
            continue
        yield lineno, line


def _ps_hits(text: str):
    return [
        (n, line.strip())
        for n, line in _code_lines(text)
        if any(p.search(line) for p in _PS_HITS)
    ]


def _py_hits(text: str):
    return [
        (n, line.strip())
        for n, line in _code_lines(text)
        if any(p.search(line) for p in _PY_HITS)
    ]


def _sh_hits(text: str):
    return [
        (n, line.strip())
        for n, line in _code_lines(text)
        if re.search(r"\b(?:curl|wget)\b", line) and _SH_PIPE.search(line)
    ]


def test_install_ps1_never_pipes_a_web_response_into_iex():
    source = (REPO_ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    assert _ps_hits(source) == []


def test_install_sh_never_pipes_a_web_response_into_a_shell():
    source = (REPO_ROOT / "scripts" / "install.sh").read_text(encoding="utf-8")
    assert _sh_hits(source) == []


def test_managed_uv_never_pipes_a_web_response_into_iex():
    source = (REPO_ROOT / "elidia_cli" / "managed_uv.py").read_text(encoding="utf-8")
    assert _py_hits(source) == []
    # The wheel ships this module too — no execute-text token, comments included.
    assert _RAW_TOKENS.search(source) is None


def test_install_ps1_uv_bootstrap_is_two_stage():
    """The uv bootstrap must download to a file and execute that file."""
    source = (REPO_ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    assert '-OutFile $uvInstaller' in source
    assert '-File $uvInstaller' in source


def test_install_ps1_carries_no_execute_text_token_anywhere():
    """Raw text, comments included — a scanner does not skip comments.

    The header and the ``Install-Uv`` comment used to explain the old one-liner
    by name, which left the token in the artifact even after the code was fixed.
    """
    source = (REPO_ROOT / "scripts" / "install.ps1").read_text(encoding="utf-8")
    hits = [
        (n, line.strip())
        for n, line in enumerate(source.splitlines(), start=1)
        if _RAW_TOKENS.search(line)
    ]
    assert hits == [], f"execute-text token still present in install.ps1: {hits}"


def test_managed_uv_windows_downloads_then_runs_the_installer():
    source = (REPO_ROOT / "elidia_cli" / "managed_uv.py").read_text(encoding="utf-8")
    body = source[source.index("def _install_uv_windows") :]
    end = body.find("\ndef ", 1)
    if end != -1:
        body = body[:end]
    assert "urlopen(" in body, "must download the installer itself"
    assert '"-File"' in body, "must execute the downloaded file, not a piped string"
    assert "os.unlink(installer_path)" in body, "must clean up the download"


def test_no_shipped_script_recommends_executing_a_web_response():
    """Help text and docs must not send users back into the banned pattern."""
    offenders = {}
    for rel in _SHIPPED_SCRIPT_FILES:
        text = (REPO_ROOT / rel).read_text(encoding="utf-8")
        hits = [
            (n, line.strip())
            for n, line in enumerate(text.splitlines(), start=1)
            if _RAW_TOKENS.search(line)
        ]
        if hits:
            offenders[rel] = hits
    assert offenders == {}, f"execute-text token still shipped: {offenders}"


def test_guard_detects_the_original_pattern():
    """Mutation check — without this the tests above could pass vacuously."""
    assert _ps_hits('powershell -c "irm https://astral.sh/uv/install.ps1 | iex"')
    assert _ps_hits("Invoke-Expression (New-Object Net.WebClient).DownloadString($u)")
    assert _py_hits('cmd = "irm https://astral.sh/uv/install.ps1 | iex"')
    assert _sh_hits("curl -fsSL https://example.com/i.sh | bash")
    # The raw-text detector must also catch a bare mention in a comment.
    assert _RAW_TOKENS.search("# never pipe into Invoke-Expression")
    assert _RAW_TOKENS.search("# do not use iex here")
    assert not _RAW_TOKENS.search("# npx creates a bin")
    # And it must stay quiet on the two-stage shape we now use.
    assert _ps_hits("Invoke-WebRequest -Uri $u -OutFile $f\n& $f") == []
    assert _sh_hits('curl -LsSf "$url" -o "$f"\nsh "$f"') == []


# ``elidia_cli/scripts/`` is gitignored: the publish workflow copies
# ``scripts/install.*`` in just before ``uv build``.  A local ``uv build`` skips
# that step and would ship whatever stale copy happens to sit on disk — exactly
# how the ``elidia-agent`` extras regex lagged behind the source once already.
# When the copies exist, they must be byte-identical to the sources.
def test_bundled_installer_copies_match_the_source_scripts():
    for name in ("install.sh", "install.ps1"):
        source = REPO_ROOT / "scripts" / name
        bundled = REPO_ROOT / "elidia_cli" / "scripts" / name
        if not bundled.exists():
            continue
        assert bundled.read_bytes() == source.read_bytes(), (
            f"{bundled.relative_to(REPO_ROOT)} has drifted from "
            f"{source.relative_to(REPO_ROOT)}; run "
            f"`cp scripts/{name} elidia_cli/scripts/{name}` before building"
        )

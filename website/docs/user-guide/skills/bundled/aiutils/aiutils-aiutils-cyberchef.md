---
title: "Aiutils Cyberchef"
sidebar_label: "Aiutils Cyberchef"
description: "Local-first byte-level forensics using CyberChef operations — hash, encode/decode, encrypt/decrypt, compress, parse certificates, analyze entropy"
---

{/* This page is auto-generated from the skill's SKILL.md by website/scripts/generate-skill-docs.py. Edit the source SKILL.md, not this page. */}

# Aiutils Cyberchef

Local-first byte-level forensics using CyberChef operations — hash, encode/decode, encrypt/decrypt, compress, parse certificates, analyze entropy. Everything runs on-device. Nothing is uploaded.

## Skill metadata

| | |
|---|---|
| Source | Bundled (installed by default) |
| Path | `skills/aiutils/aiutils-cyberchef` |
| Version | `1.0.0` |
| Author | Elidia Agent |
| License | MIT |
| Platforms | linux, macos, windows |
| Tags | `forensics`, `crypto`, `encoding`, `hashing`, `cyberchef`, `local-only`, `privacy`, `byte-analysis` |
| Related skills | [`aiutils-evidentia`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-evidentia), [`aiutils-exiftool`](/docs/user-guide/skills/bundled/aiutils/aiutils-aiutils-exiftool) |

## Reference: full SKILL.md

:::info
The following is the complete skill definition that Elidia loads when this skill is triggered. This is what the agent sees as instructions when the skill is active.
:::

# CyberChef byte-level forensics (local-first)

Perform byte-level analysis on local files using **CyberChef** (GCHQ, https://github.com/gchq/CyberChef, MIT license) — a "Cyber Swiss Army Knife" with 300+ operations for encoding, decoding, hashing, encryption, compression, and data format analysis. Everything runs on-device. The file never leaves the machine.

## Hard boundary — read this first

**Local-only.** All operations run on local file bytes.

- **Never** upload file bytes or analysis results to any remote service.
- **Never** send hashes, decoded content, or entropy data to the cloud.
- CyberChef operations are implemented as local Python functions or the CyberChef web UI served locally.

## What CyberChef provides

300+ operations across these categories (all relevant to forensics):

| Category | Operations |
|----------|-----------|
| **Hashing** | MD5, SHA-1, SHA-256, SHA-512, SHA-3, BLAKE2, CRC-32, HMAC |
| **Encoding** | Base64, Base32, Hex, URL encode/decode, HTML entities, Unicode |
| **Encryption** | AES, DES, 3DES, Blowfish, ChaCha20, RSA, XOR |
| **Compression** | Gzip, Zip, Bzip2, LZMA, Zlib, Brotli |
| **Certificates** | X.509 parse, ASN.1 decode, DER/PEM conversion |
| **Data formats** | JSON, XML, CSV, YAML parse/format |
| **Analysis** | Entropy, byte frequency, hex dump, strings extraction, diff |
| **Networking** | IP/URL parsing, DNS records, HTTP headers |
| **Steganography** | LSB extraction, byte plane visualization |

## When to use this skill

The user has local files and wants to:
- Hash files for integrity verification
- Decode encoded payloads (base64, hex, URL-encoded)
- Analyze encrypted or obfuscated content
- Parse X.509 certificates from files
- Compute entropy to detect encryption/compression
- Extract strings from binary files
- Compare two files byte-by-byte
- Extract embedded data (steganography)

## Workflow

### 1. Hash a file (integrity verification)

```python
import hashlib

def hash_file(path: str, algorithm: str = "sha256") -> str:
    """Stream a file and return its hex digest. Never loads whole file."""
    h = hashlib.new(algorithm)
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

# Usage
sha256 = hash_file("/path/to/file", "sha256")
sha512 = hash_file("/path/to/file", "sha512")
md5 = hash_file("/path/to/file", "md5")
```

### 2. Decode encoded payloads

```python
import base64
import urllib.parse
import codecs

def decode_base64(data: str) -> bytes:
    """Decode base64 (with padding fix)."""
    padding = 4 - len(data) % 4
    if padding != 4:
        data += "=" * padding
    return base64.b64decode(data)

def decode_hex(data: str) -> bytes:
    """Decode hex string to bytes."""
    return bytes.fromhex(data.replace(" ", "").replace("\n", ""))

def decode_url(data: str) -> str:
    """URL-decode a string."""
    return urllib.parse.unquote(data)

def decode_rot13(data: str) -> str:
    """ROT13 decode."""
    return codecs.decode(data, "rot_13")
```

### 3. Compute entropy (detect encryption/compression)

```python
import math
from collections import Counter

def shannon_entropy(data: bytes) -> float:
    """Shannon entropy in bits/byte (0-8). High entropy = encrypted/compressed."""
    if not data:
        return 0.0
    freq = Counter(data)
    total = len(data)
    entropy = 0.0
    for count in freq.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

# Interpretation:
# 0-1: highly ordered (padding, null bytes)
# 1-4: structured data (text, code)
# 4-6: compressed or lightly encoded
# 6-8: encrypted or random (high entropy)
```

### 4. Extract strings from binary files

```python
import re

def extract_strings(path: str, min_length: int = 4) -> list[str]:
    """Extract printable ASCII strings from a binary file."""
    with open(path, "rb") as f:
        data = f.read()
    pattern = rb"[\x20-\x7e]{" + str(min_length).encode() + rb",}"
    return [s.decode("ascii") for s in re.findall(pattern, data)]

def extract_unicode_strings(path: str, min_length: int = 4) -> list[str]:
    """Extract UTF-16LE strings (common in Windows files)."""
    with open(path, "rb") as f:
        data = f.read()
    pattern = rb"(?:[\x20-\x7e]\x00){" + str(min_length).encode() + rb",}"
    return [s.decode("utf-16le") for s in re.findall(pattern, data)]
```

### 5. Parse X.509 certificates

```python
from cryptography import x509
from cryptography.hazmat.primitives import hashes

def parse_certificate(path: str) -> dict:
    """Parse a DER or PEM X.509 certificate."""
    with open(path, "rb") as f:
        data = f.read()

    # Try PEM first, then DER
    try:
        cert = x509.load_pem_x509_certificate(data)
    except ValueError:
        cert = x509.load_der_x509_certificate(data)

    return {
        "subject": cert.subject.rfc4514_string(),
        "issuer": cert.issuer.rfc4514_string(),
        "serial_number": str(cert.serial_number),
        "not_valid_before": cert.not_valid_before.isoformat(),
        "not_valid_after": cert.not_valid_after.isoformat(),
        "signature_algorithm": cert.signature_algorithm_oid._name,
        "public_key_type": type(cert.public_key()).__name__,
    }
```

### 6. Byte-level file comparison (diff)

```python
def byte_diff(path1: str, path2: str) -> dict:
    """Compare two files byte-by-byte. Returns differences."""
    with open(path1, "rb") as f1, open(path2, "rb") as f2:
        data1 = f1.read()
        data2 = f2.read()

    differences = []
    min_len = min(len(data1), len(data2))
    for i in range(min_len):
        if data1[i] != data2[i]:
            differences.append({
                "offset": i,
                "file1_byte": hex(data1[i]),
                "file2_byte": hex(data2[i]),
            })

    return {
        "file1_size": len(data1),
        "file2_size": len(data2),
        "size_difference": len(data1) - len(data2),
        "byte_differences": len(differences),
        "first_20_diffs": differences[:20],
    }
```

### 7. Hex dump

```python
def hex_dump(path: str, offset: int = 0, length: int = 256) -> str:
    """Generate a hex dump of file bytes."""
    with open(path, "rb") as f:
        f.seek(offset)
        data = f.read(length)

    lines = []
    for i in range(0, len(data), 16):
        chunk = data[i:i + 16]
        hex_part = " ".join(f"{b:02x}" for b in chunk)
        ascii_part = "".join(chr(b) if 32 <= b < 127 else "." for b in chunk)
        lines.append(f"{offset + i:08x}  {hex_part:<48}  |{ascii_part}|")
    return "\n".join(lines)
```

### 8. LSB steganography extraction

```python
from PIL import Image
import numpy as np

def extract_lsb(path: str, bit_plane: int = 0) -> bytes:
    """Extract LSB data from an image (bit_plane 0 = least significant)."""
    img = Image.open(path)
    arr = np.array(img)

    # Extract the specified bit plane
    mask = 1 << bit_plane
    bits = (arr & mask) >> bit_plane

    # Flatten and convert bits to bytes
    flat_bits = bits.flatten()
    n_bytes = len(flat_bits) // 8
    byte_array = np.zeros(n_bytes, dtype=np.uint8)
    for i in range(n_bytes):
        for j in range(8):
            byte_array[i] |= flat_bits[i * 8 + j] << (7 - j)

    return byte_array.tobytes()
```

## Honesty rules

- **Never** claim a file is "encrypted" based on entropy alone — high entropy can also be compressed data.
- **Never** claim a hash "proves" authenticity — a hash proves byte identity, not provenance.
- **Always** state limitations: decoded content may still be encoded further; entropy analysis is probabilistic.
- **Always** cite the operation used (SHA-256, base64 decode, Shannon entropy, etc.).
- **Report honestly**: if a decode fails or produces garbage, say so — don't force an interpretation.

## Common forensic patterns

### Detect hidden data in images
```python
# Check LSB planes for embedded data
for plane in range(3):
    data = extract_lsb(image_path, bit_plane=plane)
    entropy = shannon_entropy(data[:1024])
    if entropy > 7.0:
        print(f"Bit plane {plane}: high entropy ({entropy:.2f}) — possible hidden data")
```

### Verify file integrity
```python
# Compare hash against known-good value
expected_hash = "abc123..."
actual_hash = hash_file(evidence_path, "sha256")
if actual_hash == expected_hash:
    print("Hash matches — byte identity confirmed")
else:
    print(f"Hash MISMATCH — file has been modified since hash was recorded")
```

### Decode obfuscated payload
```python
# Multi-layer decode: URL → base64 → hex
step1 = decode_url(encoded_string)
step2 = decode_base64(step1)
step3 = decode_hex(step2.decode())
```

### Analyze suspicious file
```python
# 1. Compute entropy (detect encryption/compression)
entropy = shannon_entropy(file_bytes)
# 2. Extract strings
strings = extract_strings(file_path)
# 3. Hex dump first 256 bytes
dump = hex_dump(file_path)
# 4. Hash for integrity
sha256 = hash_file(file_path, "sha256")
```

## CyberChef web UI (optional)

For interactive analysis, the CyberChef web UI can be served locally:

```bash
# Download CyberChef (MIT license, ~2MB single HTML file)
curl -o cyberchef.html https://gchq.github.io/CyberChef/build/CyberChef_v10.19.4.html

# Open in browser (no server needed — it's a self-contained HTML file)
open cyberchef.html  # macOS
xdg-open cyberchef.html  # Linux
```

The web UI provides a visual interface for chaining operations (e.g., "From Hex → Gunzip → From Base64"). All operations run in-browser with no network requests.

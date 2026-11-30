#!/usr/bin/env python3
"""Scan tracked files and ZIP contents. Findings contain locations, never values.

This detects common credential formats, not every possible secret. Mesh payloads
can coincidentally contain a key-shaped substring; token boundaries exclude those.
"""
import argparse
import io
import json
from pathlib import Path
import re
import subprocess
import zipfile

ROOT = Path(__file__).resolve().parents[1]
PATTERNS = {
    'Google API key': rb'AIza[0-9A-Za-z_-]{35}',
    'GitHub token': rb'gh[pousr]_[A-Za-z0-9]{36}',
    'Private key': rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----\r?\n(?:[A-Za-z0-9+/=]{16,}\r?\n){2,}-----END (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
}

def scan_bytes(name, data):
    findings = []
    if name.lower().endswith('.zip') and zipfile.is_zipfile(io.BytesIO(data)):
        with zipfile.ZipFile(io.BytesIO(data)) as z:
            for entry in z.infolist():
                if not entry.is_dir():
                    findings.extend(scan_bytes(name + '!' + entry.filename, z.read(entry)))
        return findings
    for kind, pattern in PATTERNS.items():
        for match in re.finditer(pattern, data):
            token_chars = b'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789_+/-'
            if kind != 'Private key' and ((match.start() and data[match.start()-1] in token_chars) or (match.end() < len(data) and data[match.end()] in token_chars)):
                continue
            findings.append({'path': name, 'line': data.count(b'\n', 0, match.start()) + 1, 'type': kind})
    return findings

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--staged', action='store_true', help='Read the Git index rather than working files')
    args = parser.parse_args()
    command = ['git', 'diff', '--cached', '--name-only', '--diff-filter=ACMR', '-z'] if args.staged else ['git', 'ls-files', '-z']
    paths = subprocess.check_output(command, cwd=ROOT).decode().split('\0')
    findings = []
    for name in paths:
        if not name:
            continue
        if args.staged:
            data = subprocess.check_output(['git', 'show', ':' + name], cwd=ROOT)
        else:
            path = ROOT / name
            if not path.is_file():
                continue
            data = path.read_bytes()
        findings.extend(scan_bytes(name, data))
    if findings:
        print(json.dumps(findings, indent=2))
        return 1
    print('Credential scan passed: tracked files and ZIP contents; no values displayed.')
    return 0

if __name__ == '__main__':
    raise SystemExit(main())

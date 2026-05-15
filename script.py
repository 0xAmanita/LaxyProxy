#!/usr/bin/env python3

# LaxyProxy

import subprocess
import re
from pathlib import Path

OUTPUT_FILE = "proxies.txt"

# Command to execute
COMMAND = [
    "proxybroker2",
    "find",
    "--types",
    "SOCKS5",
    "HTTP",
    "--lvl",
    "Anonymous",
    "--countries",
    "PH",
    "SG",
    "MY",
    "TH",
    "ID",
    "VN",
    "MM",
    "--limit",
    "50",
]

# Regex pattern:
# SOCKS5 1.2.3.4:1080
proxy_pattern = re.compile(
    r"(SOCKS5|HTTP).*?(\d+\.\d+\.\d+\.\d+):(\d+)",
    re.IGNORECASE
)

found = set()

print("[*] Running proxybroker2...")

process = subprocess.Popen(
    COMMAND,
    stdout=subprocess.PIPE,
    stderr=subprocess.STDOUT,
    text=True,
    bufsize=1
)

for line in process.stdout:
    print(line, end="")

    match = proxy_pattern.search(line)
    if match:
        protocol = match.group(1).upper()
        ip = match.group(2)
        port = match.group(3)

        proxy_entry = f"{protocol} {ip} {port}"
        found.add(proxy_entry)

process.wait()

# Save results
output_path = Path(OUTPUT_FILE)

with output_path.open("w") as f:
    for proxy in sorted(found):
        f.write(proxy + "\n")

# Output
print(f"\n[+] Saved {len(found)} proxies to {OUTPUT_FILE}")
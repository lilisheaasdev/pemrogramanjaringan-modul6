# Lab06 — SSH MikroTik

This folder contains an improved example for Praktikum 6 using `paramiko`.

Files:
- `praktikum6_ssh_npm.py`: improved CLI SSH client example.

Usage:
```pwsh
python praktikum6_ssh_npm.py -H 192.168.2.1 -u pjar -p 1234 -c "system identity print"
```

Requirements:
- paramiko (install with `pip install paramiko`)

Notes:
- For convenience the script will auto-add host keys (not recommended for production).
- Use `--no-agent` to disable agent forwarding.

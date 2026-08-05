# SSH Honeypot & Credential Logger

Simulates a low-interaction SSH server designed to capture authentication attempts, logged credentials (usernames and passwords), and session commands from brute-force attackers.

## Features
- **Custom SSH Service**: Implements custom SSH server interface using `paramiko`.
- **Credential Logging**: Logs username, password, timestamp, and source IP to a structured file/database.
- **Interactive Shell Simulation**: Emulates basic bash prompt environment (`whoami`, `ls`, `cat`) to capture post-login reconnaissance commands.

## Installation & Setup
```bash
pip install paramiko
python honeypot.py --port 2222
```

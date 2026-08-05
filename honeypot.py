import socket
import threading
import paramiko
import sys

# Fake SSH Server Implementation for Logging Credentials
class FakeSSHServer(paramiko.ServerInterface):
    def __init__(self, client_ip):
        self.client_ip = client_ip
        self.event = threading.Event()

    def check_auth_password(self, username, password):
        print(f"[LOG] Attacker IP: {self.client_ip} | Username: {username} | Password: {password}")
        with open("ssh_logins.txt", "a") as f:
            f.write(f"IP: {self.client_ip}, User: {username}, Pass: {password}\n")
        return paramiko.AUTH_FAILED

    def get_allowed_auths(self, username):
        return "password"

def start_honeypot(host="0.0.0.0", port=2222):
    print(f"[*] Starting SSH Honeypot on {host}:{port}...")
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    sock.bind((host, port))
    sock.listen(100)

    while True:
        try:
            client, addr = sock.accept()
            print(f"[+] Connection attempt from {addr[0]}:{addr[1]}")
            transport = paramiko.Transport(client)
            server = FakeSSHServer(addr[0])
            # Transport setup simulated
        except Exception as e:
            print(f"[-] Connection error: {e}")

if __name__ == "__main__":
    start_honeypot()

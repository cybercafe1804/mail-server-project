import socket
import threading
import os

HOST = "0.0.0.0"
PORT = 5000

INBOX_DIR = "messages"
os.makedirs(INBOX_DIR, exist_ok=True)

def handle_client(conn, addr):
    data = conn.recv(4096).decode()
    parts = data.split("|")

    if parts[0] == "SEND":
        _, sender, receiver, subject, body = parts

        filename = os.path.join(INBOX_DIR, f"{receiver}.txt")
        with open(filename, "a") as f:f.write(f"From: {sender}\nSubject: {subject}\nMessage: {body}\n---\n")

        conn.send(b"Message stored")

    elif parts[0] == "LIST":
        _, user = parts
        filename = os.path.join(INBOX_DIR, f"{user}.txt")

        if os.path.exists(filename):
            with open(filename, "r") as f:
                conn.send(f.read().encode())
        else:
            conn.send(b"No messages")

    elif parts[0] == "IDENTITY":
        hostname = socket.gethostname()
        ip = socket.gethostbyname(hostname)
        conn.send(f"{hostname} | {ip}".encode())

    conn.close()

def start_server():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen()

    print(f"Server running on {HOST}:{PORT}")

    while True:
        conn, addr = server.accept()
        thread = threading.Thread(target=handle_client, args=(conn, addr))
        thread.start()

if __name__ == "__main__":
    start_server()
import socket
import sys

def send(host, port, sender, receiver, subject, body):
    msg = f"SEND|{sender}|{receiver}|{subject}|{body}"
    run(host, port, msg)

def list_messages(host, port, user):
    msg = f"LIST|{user}"
    run(host, port, msg)

def identity(host, port):
    msg = "IDENTITY"
    run(host, port, msg)

def run(host, port, message):
    s = socket.socket()
    s.connect((host, int(port)))
    s.send(message.encode())
    print(s.recv(4096).decode())
    s.close()

if __name__ == "__main__":
    cmd = sys.argv[1]

    if cmd == "send":
        send(*sys.argv[2:])
    elif cmd == "list":
        list_messages(*sys.argv[2:])
    elif cmd == "identity":
        identity(*sys.argv[2:])

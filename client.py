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

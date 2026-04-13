# Mail Server Project

Simple client-server mail system built in Python.

## What it does
- Send messages between users
- Save messages into inbox files
- List messages for a user

## How to run

Start server:
python3 server.py

Send message:
python3 client.py send 127.0.0.1 5000 user1 user2 test hello

List messages:
python3 client.py list 127.0.0.1 5000 user2

## Environment
Built and tested in VMware Ubuntu

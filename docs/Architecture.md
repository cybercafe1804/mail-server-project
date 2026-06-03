# Mail Server Architecture

## Overview

This project is a lightweight mail routing system built with Python sockets and Docker.

## Components

Client (client.py)
- Sends commands to the server
- Supports IDENTITY, SEND, and LIST operations

Server (server.py)
- Listens on TCP port 5000
- Processes client requests
- Stores and retrieves messages

Storage Layer
- Messages stored in text files under the messages/ directory

Docker
- Containerized deployment
- Exposes port 5000
- Supports repeatable execution across environments

## Data Flow

Client → TCP Socket → Server → Message Storage → Client Response


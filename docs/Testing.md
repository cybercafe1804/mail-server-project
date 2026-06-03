# Testing Results

## Identity Test

Command:
python3 client.py identity localhost 5000

Result:
Successful connection to the running mail server.

## Send Test

Command:
python3 client.py send localhost 5000 alice testuser "hello" "this is a test message"

Result:
Message successfully stored.

## List Test

Command:
python3 client.py list localhost 5000 testuser

Result:
Stored messages successfully retrieved.

## Docker Test

Command:
docker compose up --build

Result:
Container built and started successfully.


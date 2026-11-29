# NetaMon - Network Monitoring over TCP

NetaMon grabs network info from a Linux machine and saves it as JSON.

- **Part 1 (`localmon.py`)** - checks the local machine and saves the results to a file.
- **Part 2 (`remotemon.py`)** - a server collects the info and sends it to a client over TCP.

## What you need

- Linux (I tested it on an Ubuntu VM in VirtualBox)
- Python 3
- The `ip` command (comes with `iproute2`, already on Ubuntu)
- No extra installs, only the standard Python library

## Part 1 - run it locally

From the main NetaMon folder:

```bash
python3 localmon.py
```

It saves the results to `data/local_network.json`.

## Part 2 - run the server and client

Open two terminals, both in the main NetaMon folder.

**Terminal 1 - start the server:**

```bash
python3 remotemon.py -r
```

**Terminal 2 - start the client:**

```bash
python3 remotemon.py -t
```

The client connects, asks for the data, gets it back, prints the size in bytes,
and saves it to `remote/remote_network.json`.

### The flags

- `-r` - server mode
- `-t` - client mode
- `-p PORT` - the port to use (default `7777`)
- `-ip SERVER_IP` - the server's IP address (default `127.0.0.1`)

Pick either `-r` or `-t`, not both. Pick both or neither and you get an error message.

Example with a different IP and port:

```bash
python3 remotemon.py -r -p 8000
python3 remotemon.py -t -ip 192.168.56.101 -p 8000
```

## How the messages work (the protocol)

Every message has a small fixed header, followed by the JSON data.

The header is 9 bytes, in network byte order (big-endian), packed with `struct`
using the format `"! 4s B I"`:

- **Magic** - 4 bytes - always `NMON`, so we know the message is one of ours
- **Message type** - 1 byte - what kind of message it is
- **Length** - 4 bytes - how many bytes of JSON come after the header

Message types:

- `1` - request (client to server, asking for the network data)
- `2` - response (server to client, carrying the network data)

The JSON body is converted to bytes with UTF-8.

TCP doesn't keep messages separate. It's one long stream of bytes. So the
receiver uses `recv_exact()` to read exactly 9 bytes for the header first, then
reads exactly `length` bytes for the JSON.

## Files

- `localmon.py` - Part 1 program
- `remotemon.py` - Part 2 program (server and client modes)
- `server_helpers/server_soc.py` - the server
- `server_helpers/client_soc.py` - the client
- `server_helpers/messages.py` - `make_message()` and `read_message()`
- `server_helpers/recv_exact.py` - keeps reading until it has the full message
- `helpers/subprocess_tools/` - runs the `ip` commands (reused from Part 1)
- `data/local_network.json` - sample output from Part 1
- `remote/remote_network.json` - sample data the client received in Part 2
- `archieve/` - older practice versions, not part of the main program

## Known limitations

- The server handles one client at a time.
- It has only been tested on one VM, using loopback (`127.0.0.1`).
- Linux only, because it needs the `ip` command.
- There's no maximum message size check yet.

## Use of AI

I used Claude to help explain concepts, debug errors and plan the structure.
The code was written by me.

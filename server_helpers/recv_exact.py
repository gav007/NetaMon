# The client/server SOCK
# num_of_bytes = how many bytes we need to collect
def recv_exact(sock, num_of_bytes):
    """Receive exactly num_of_bytes from the socket."""
    dataInBytes = b''
    while len(dataInBytes) < num_of_bytes:
        moreData = sock.recv(num_of_bytes-len(dataInBytes))
        if not moreData:
            break      # break from loop when server closes connection
        dataInBytes += moreData
        if dataInBytes == b"":
            print("Connection error")
            break

    return dataInBytes
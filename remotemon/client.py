import socket

def client(IP,PORT):

    y = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    y.connect((IP,PORT))

    return y

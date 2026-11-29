import socket

def server(IP,PORT):

    x = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    x.bind((IP,PORT))
    x.listen(5)

    return x

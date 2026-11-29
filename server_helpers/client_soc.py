#!/usr/bin/env python3
'''Get local_network_data TCP Client   '''
import socket

from server_helpers.messages import make_message, read_message

def runclient(serverIP, serverPort):
    # Step 1 - Create socket
    clientSock = socket.socket(socket.AF_INET, socket. SOCK_STREAM)

    # Step 2:  Connect to server on specified IP address and port
    serverSockAddr = (serverIP, serverPort)     
    clientSock.connect(serverSockAddr)   
    print("Connected to", serverSockAddr)   

    # Step 3:  Send request to server
    clientSock.sendall(make_message(1, "Give me the local network data"))  

    # Step 4:  Receive response from server
    msg_type, received_data, length = read_message(clientSock)

    print("Received data from server:", received_data)

if __name__=="__main__":
    print("Starting TCP Client Program")
    runclient("127.0.0.1", 7777)    # Fill in server's IP address




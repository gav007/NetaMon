#!/usr/bin/env python3
'''Get local_network_data TCP Client   '''
import socket
import json

from server_helpers.messages import make_message, read_message

def runclient(serverIP, serverPort):
    # Step 1 - Create socket
    clientSock = socket.socket(socket.AF_INET, socket. SOCK_STREAM)

    # Step 2:  Connect to server on specified IP address and port
    serverSockAddr = (serverIP, serverPort)     
    try:
        clientSock.connect(serverSockAddr)   
        print("Connected to", serverSockAddr)   

        # Step 3:  Send request to server
        clientSock.sendall(make_message(1, "Give me the local network data"))  

        # Step 4:  Receive response from server
        msg_type, received_data, length = read_message(clientSock)


        print(f"Received the data with message type {msg_type} and length in bytes ({length})")

        with open("remote/received_net_stats.json", "w") as file:
            json.dump(received_data, file, indent=2)
    except OSError as e:
        print("Something happened... maybe check with gav", e)
        

if __name__=="__main__":
    print("Starting TCP Client Program")
    runclient("127.0.0.1", 7777)    # Fill in server's IP address




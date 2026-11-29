#!/usr/bin/env python3
'''Get local_network_data TCP Client   '''
import socket

def runclient(serverIP, serverPort):
    # Step 1 - Create socket
    clientSock = socket.socket(socket.AF_INET, socket. SOCK_STREAM)

    # Step 2:  Connect to server on specified IP address and port
    serverSockAddr = (serverIP, serverPort)     
    clientSock.connect(serverSockAddr)   
    print("Connected to", serverSockAddr)   

    # Step 3 – send filename to server
    filename = "local_network.json"
    clientSock.sendall(filename.encode('utf-8'))
       
    # Step 4 – read bytes received from server
    dataInBytes = b''
    while True:
        moreData = clientSock.recv(1024)
        if not moreData:
            break      # break from loop when server closes connection
        dataInBytes += moreData
        
    print(f"Received {len(dataInBytes)} bytes ")
    clientSock.close()  
    
    # Step 5 – Write image file out to testfile
    fout = open("local_network_copy.json", "wb")
    fout.write(dataInBytes)
    fout.close()
    print("copy of local_network_copy.json saved to file")       

if __name__=="__main__":
    print("Starting TCP Client Program")
    runclient("127.0.0.1", 9999)    # Fill in server's IP address




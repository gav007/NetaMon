import socket

def runserver(serverPort):
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSock.bind(('', serverPort))
    serverSock.listen()

    while True:    
        print( "Waiting for connection at port", serverPort)
        connectSock, clientAddr = serverSock.accept()
        print( "Connection from", clientAddr)

        # read filename received from client
        filename = connectSock.recv(1024).decode('utf-8')
        
        # Fetch data from image file    
        fin = open(filename, "rb")
        dataOutBytes = fin.read()
        fin.close()
        print("num bytes sent", len(dataOutBytes))
        
        # Send data to client   
        connectSock.sendall(dataOutBytes)

        # close socket
        connectSock.close()

if __name__=="__main__":
        print("Starting TCP Server Program")        
        port = 7777
        runserver(port)
    



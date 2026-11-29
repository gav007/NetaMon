import socket
from server_helpers.messages import make_message, read_message
from helpers.subprocess_tools.sub_interface import run_sub_interface

def runserver(serverPort):
    serverSock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    serverSock.bind(('', serverPort))
    serverSock.listen()

    while True:    
        print( "Waiting for connection at port", serverPort)
        connectSock, clientAddr = serverSock.accept()
        print( "Connection from", clientAddr)


        msg_type, request, length = read_message(connectSock)
        data =run_sub_interface()
        connectSock.sendall(make_message(2, data))

        
        # close socket
        connectSock.close()

if __name__=="__main__":
        print("Starting TCP Server Program")        
        port = 7777
        runserver(port)
    



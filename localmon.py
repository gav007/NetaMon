#! /usr/bin/env python3

# Server
from localMonServer import server

# Modules
import time
import subprocess
import socket

# Sub interface Tools
from helpers.subprocess_tools.sub_interface import run_sub_interface
from helpers.subprocess_tools.sub_file_out import sub_file_out

# CONST
IP = "192.168.56.101"
PORT = 7777


def main(): 


    run_server = server(IP, PORT)

    print("Hello")
    
    client_sock, address = run_server.accept()
    print(f"Listening on {IP}:{PORT}")
    
    message = client_sock.recv(1024).decode()
    print(message)

    server_response = b"Let me look after that for you"
    client_sock.send(server_response)
    run_server.close()

    # Run SUBPROCESs
    # try:
    #     # All command here, not modular yet
    #     subprocess_data = run_sub_interface()
            
    #     # Data Out ==> File
    #     sub_file_out(subprocess_data)
    
    # except subprocess.CalledProcessError as error:
    #     print("Banjaxed somewhere, call the admin..", error)

            

if __name__ == "__main__":
    main()

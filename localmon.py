#! /usr/bin/env python3

# Modules
import time
import subprocess
import socket

# Sub interface Tools
from helpers.subprocess_tools.sub_interface import run_sub_interface
from helpers.subprocess_tools.sub_file_out import sub_file_out



def localmon(): 

    # Run SUBPROCESs
    try:
        # All command here, not modular yet
        subprocess_data = run_sub_interface()
            
        # Data Out ==> File
        sub_file_out(subprocess_data)
    
    except subprocess.CalledProcessError as error:
        print("Banjaxed somewhere, call the admin..", error)

            

if __name__ == "__main__":
    localmon()

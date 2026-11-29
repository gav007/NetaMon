#! /usr/bin/env python3

import argparse


from server_helpers.client_soc import runclient
from server_helpers.server_soc import runserver


def remotemon():


    parser = argparse.ArgumentParser()
    parser.add_argument("-r", action="store_true", help="server mode")
    parser.add_argument("-t", action="store_true", help="client mode")
    parser.add_argument("-p", type=int, default=7777, help="port")
    parser.add_argument("-ip", default="127.0.0.1", help="server IP")
    args = parser.parse_args()
    
    if args.r and args.t:
        print("Can't choose Server and Client mode at the same time")
    elif args.r:
        runserver(args.p)
    elif args.t:
        runclient(args.ip, args.p)
    else:
        print("You need to include a -r | -t flag")
    
            



if __name__ == "__main__":
    remotemon()

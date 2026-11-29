import socket
import argparse

from server_helpers.client_soc import runclient


def remotemon():

    parser = argparse.ArgumentParser()
    parser.add_argument("server-ip", help="IP address of the server")
    args = parser.parse_args()


if __name__ == "__main__":
    remotemon()
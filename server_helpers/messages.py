import struct
import json

from server_helpers.recv_exact import recv_exact

# const
HEADER_FORMAT = "! 4s B I"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)
MAGIC = b"NMON"

def make_message(message_type, message_data):

    """ Create a message with the given type and data, and return the message as bytes. """

    body = json.dumps(message_data).encode("utf-8")

    header = struct.pack(HEADER_FORMAT, MAGIC, message_type, len(body))
    

    return header + body



def read_message(sock):
    """ Read a message from the socket and return the message type, data, and length. """
    
    delivery_message = recv_exact(sock, HEADER_SIZE)

    magic, msg_type, length = struct.unpack(HEADER_FORMAT, delivery_message)

    if magic != MAGIC:
        print("This is NOT NMON")
        return None

    bytes_payload = recv_exact(sock, length)

    data = json.loads(bytes_payload.decode("utf-8"))

    return msg_type, data, length 
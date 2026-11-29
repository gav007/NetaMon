import struct
import json

HEADER_FORMAT = "!4sBI"
HEADER_SIZE = struct.calcsize(HEADER_FORMAT)
MAGIC = b"NMON"

def make_message(msg_type, data):
    body = json.dumps(____).encode("utf-8")
    header = struct.pack(HEADER_FORMAT, ____, ____, len(____))
    return ____ + ____
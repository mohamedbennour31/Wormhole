import socket
import time
from wormhole_crypto import load_key, encrypt, encode_rs, hash_payload

SATELLITE_IP = "127.0.0.1"
SATELLITE_PORT = 5001

# Generate or load shared key
key = "q-yQMksID1FOSioaLvWNf5Fmjd0aq92FsHCUL1i7rRI=" 

# Create UDP socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Commands to send
commands = ["Activate thrusters", "Adjust trajectory", "Check life support"]

for cmd in commands:
    # Convert command to bytes and apply Reed-Solomon encoding
    encoded = encode_rs(cmd.encode())

    # Some reedsolo versions return tuple, extract bytes
    if isinstance(encoded, tuple):
        encoded = encoded[0]

    # Ensure type is bytes (Fernet requirement)
    if not isinstance(encoded, bytes):
        encoded = bytes(encoded)

    # Encrypt using Fernet
    encrypted = encrypt(encoded, key)

    # Compute hash and bundle
    hash_val = hash_payload(encrypted).encode()  # hash as bytes
    bundle = hash_val + b"||" + encrypted

    # Send via UDP
    sock.sendto(bundle, (SATELLITE_IP, SATELLITE_PORT))
    print(f"Earth sent: {cmd}")
    time.sleep(1)

sock.close()


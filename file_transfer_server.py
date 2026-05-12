import socket
import os

HOST = '127.0.0.1'
PORT = 65434
SAVE_DIR = 'received_files'
os.makedirs(SAVE_DIR, exist_ok=True)

with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
    s.bind((HOST, PORT))
    s.listen(1)
    print(f'File Transfer Server on {HOST}:{PORT}')
    conn, addr = s.accept()
    with conn:
        filename = conn.recv(256).decode().strip()
        print(f'Receiving file: {filename}')
        filepath = os.path.join(SAVE_DIR, os.path.basename(filename))
        with open(filepath, 'wb') as f:
            while True:
                chunk = conn.recv(4096)
                if not chunk: break
                f.write(chunk)
        print(f'File saved to {filepath}')

import socket

HOST = '127.0.0.1'
PORT = 65432

def main():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((HOST, PORT))
        print(f'Connected to server {HOST}:{PORT}')
        print('Type messages (or "quit" to exit):')
        while True:
            msg = input('You: ')
            if msg.lower() == 'quit': break
            s.sendall(msg.encode('utf-8'))
            data = s.recv(1024)
            print(f'{data.decode()}')

if __name__ == '__main__':
    main()

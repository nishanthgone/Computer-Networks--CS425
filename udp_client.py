import socket

c = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

msg = input("Enter message to send to server: ")
c.sendto(msg.encode(), ('127.0.0.1', 8888))

# wait for response
resp, addr = c.recvfrom(1024)
print("Server says:", resp.decode())

c.close()

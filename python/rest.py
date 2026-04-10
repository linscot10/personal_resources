import socket

server = input("Enter server to connect: ")
sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
sock.connect((server, 80))
sock.send(b"GET/HTTP/1.1\r\nHost: "+ bytes(server, "utf-8")+ b"\r\nConnection: close\r\n\r\n")
reply = sock.recv(1000)
sock.shutdown(socket.SHUT_RDWR)
sock.close()
print(repr(reply))
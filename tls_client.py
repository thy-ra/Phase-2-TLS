from socket import *
import ssl

serverName = "192.168.255.113"
serverPort = 12000

context = ssl.create_default_context()

context.check_hostname = False
context.verify_mode = ssl.CERT_NONE

clientSocket = socket(AF_INET, SOCK_STREAM)

tlsSocket = context.wrap_socket(
    clientSocket,
    server_hostname=serverName
)

tlsSocket.connect((serverName, serverPort))

sentence = input("Message: ")

tlsSocket.send(sentence.encode())

modifiedSentence = tlsSocket.recv(1024)

print("Server:", modifiedSentence.decode())

tlsSocket.close()

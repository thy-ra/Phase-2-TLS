from socket import *

serverName = "192.168.255.113"
serverPort = 12000

clientSocket = socket(AF_INET, SOCK_STREAM)

clientSocket.connect((serverName, serverPort))

sentence = input("Message: ")

clientSocket.send(sentence.encode())

modifiedSentence = clientSocket.recv(1024)

print("Server:", modifiedSentence.decode())

clientSocket.close()

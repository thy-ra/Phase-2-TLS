from socket import *
import ssl

serverPort = 12000

context = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)

context.load_cert_chain(
    "server.crt",
    "server.key"
)

serverSocket = socket(AF_INET, SOCK_STREAM)

serverSocket.bind(("", serverPort))

serverSocket.listen(1)

print("Server ready")

while True:

    connectionSocket, addr = serverSocket.accept()

    print("Connected by:", addr)

    tlsSocket = context.wrap_socket(
        connectionSocket,
        server_side=True
    )

    sentence = tlsSocket.recv(1024).decode()

    print("Received:", sentence)

    capitalizedSentence = sentence.upper()

    tlsSocket.send(capitalizedSentence.encode())

    print("Response sent")

    tlsSocket.close()

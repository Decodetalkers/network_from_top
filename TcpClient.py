from socket import *
from utils import serverName, serverPort


def main():
    clientSocket = socket(AF_INET, SOCK_STREAM)
    # NOTE: Difference: connect
    # UDP does not need to connect to a socket
    clientSocket.connect((serverName, serverPort))
    while True:
        sentence = input("Input lowercase sentence:")
        clientSocket.send(sentence.encode("UTF-8"))
        modifiedMessage = clientSocket.recv(2048)
        print(modifiedMessage)
    clientSocket.close()


if __name__ == "__main__":
    main()

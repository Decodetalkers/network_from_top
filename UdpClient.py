from socket import *
from utils import serverPort, serverName


def main():
    clientSocket = socket(AF_INET, SOCK_DGRAM)
    message = input("Input lowercase sentence:")
    clientSocket.sendto(message.encode("UTF-8"), (serverName, serverPort))
    modifiedMessage, serverAddress = clientSocket.recvfrom(2048)
    print(modifiedMessage)
    clientSocket.close()


if __name__ == "__main__":
    main()

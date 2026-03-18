from socket import *
from utils import serverName, serverPort
import threading
from typing import List

serverSocket = socket(AF_INET, SOCK_STREAM)
serverSocket.bind((serverName, serverPort))
threads: List[threading.Thread] = []


def main():
    serverSocket.listen(1)
    while True:
        connectionSocket, addr = serverSocket.accept()

        def new_tread():
            while True:
                sentence = connectionSocket.recv(1024)
                if not sentence:
                    break
                capitalizedSentence = sentence.upper()
                connectionSocket.send(capitalizedSentence)
            print("Stop addr: ", addr)
            connectionSocket.close()

        t = threading.Thread(target=new_tread)
        t.start()
        threads.append(t)


if __name__ == "__main__":
    main()
    for thread in threads:
        thread.join()

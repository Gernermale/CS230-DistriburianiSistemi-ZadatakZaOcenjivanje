import socket


def main2():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect(('localhost', 5050))



    client.send("Milan".encode())
    response = client.recv(1024).decode()
    print(f"Server says: {response}")

    client.close()


main2()
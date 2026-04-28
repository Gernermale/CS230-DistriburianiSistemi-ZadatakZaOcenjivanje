import socket

names = []





def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind(('localhost', 5050))
    server.listen(1)
    print("Server is listening...")

    with open("names.txt", "r") as file:
        content = file.read()
        names = content.split('\n')
        print(names)

    conn, addr = server.accept()
    print(f"Connected by {addr}")

    data = conn.recv(1024).decode()
    print(f"Received: {data}")

    for name in names:
        if name == data:
            conn.send(("Similar name = " + name).encode())

    conn.close()


main()

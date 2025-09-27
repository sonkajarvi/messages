#!/bin/python3

import socket
import sys
import threading

def handle_messages():
    global s
    while s is not None:
        try:
            data = s.recv(1024)
            if data:
                print(f"{data.decode("utf-8")}")
        except:
            continue

if len(sys.argv) < 2:
    print("Usage: client.py <name>")
    exit(1)

name = sys.argv[1]

s = None
while True:
    msg = input()
    if len(msg.split()) == 0:
        continue
    cmd, args = msg.split()[0], msg.split()[1:]

    print("\033[1F\033[2K", end="")

    match cmd:
        case "/exit":
            if s is not None:
                s.close()
                s = None
                print("Left the server")
            break

        case "/leave":
            if s is not None:
                s.close()
                s = None

                # Connection has already been closed, so have
                # the client send the message instead
                print(f"{name} left the server")
            else:
                print("Not connected to a server")

        case "/join":
            if s is not None:
                s.close()

            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(1)
            host, port = args[0], int(args[1])
            try:
                s.connect((host, port))
                threading.Thread(target=handle_messages).start()
                s.sendall(name.encode("utf-8"))
            except:
                print("Failed to connect to server")

        case _:
            if s is not None:
                s.sendall(msg.encode("utf-8"))
            else:
                print("Not connected to a server")

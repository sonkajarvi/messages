#!/bin/python3

import socket
import sys
import threading

def print_and_send(msg):
    print(msg)
    for c in clients:
        c.sendall(msg.encode("utf-8"))

def handle_client(conn):
    name = conn.recv(64).decode("utf-8")
    print_and_send(f"{name} joined the server")

    while True:
        try:
            data = conn.recv(1024)
            if not data:
                break
            print_and_send(f"<{name}> {data.decode("utf-8")}")
        except:
            break

    clients.remove(conn)
    conn.close()
    print_and_send(f"{name} left the server")

if len(sys.argv) < 3:
    print("Usage: server.py <host> <port>")
    exit(1)

host = sys.argv[1]
port = int(sys.argv[2])

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind((host, port))
s.listen()
print(f"Listening on {host}:{port}")

clients = []
while True:
    conn, addr = s.accept()
    clients.append(conn)
    threading.Thread(target=handle_client, args=[conn]).start()

s.close()

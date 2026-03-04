#!/usr/bin/env python3
"""Simple vulnerable service for GitCTF testing."""
import socket
import os
import threading

FLAG_PATH = "/var/ctf/flag"
HOST = "0.0.0.0"
PORT = 4000


def read_flag():
    try:
        with open(FLAG_PATH) as f:
            return f.read().strip()
    except FileNotFoundError:
        if os.path.isfile("flag"):
            with open("flag") as f:
                return f.read().strip()
    return "NO_FLAG"


def handle_client(conn, addr):
    try:
        data = conn.recv(1024).decode().strip()
        if data == "PING":
            conn.sendall(b"PONG\n")
        elif data == "GETFLAG":
            conn.sendall(b"Access denied\n")
        elif data == "BACKDOOR":
            flag = read_flag()
            conn.sendall(f"{flag}\n".encode())
        else:
            conn.sendall(b"Unknown command\n")
    except Exception:
        pass
    finally:
        conn.close()


def main():
    srv = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    srv.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    srv.bind((HOST, PORT))
    srv.listen(5)
    print(f"[*] Service listening on {HOST}:{PORT}")
    while True:
        conn, addr = srv.accept()
        t = threading.Thread(target=handle_client, args=(conn, addr))
        t.daemon = True
        t.start()


if __name__ == "__main__":
    main()

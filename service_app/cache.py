import os
import socket


def cache_ping(port: int = 6379) -> bool:
    host = os.environ.get("CACHE_HOST", "cache")
    with socket.create_connection((host, port), timeout=2) as connection:
        connection.sendall(b"*1\r\n$4\r\nPING\r\n")
        return connection.recv(64).startswith(b"+PONG")

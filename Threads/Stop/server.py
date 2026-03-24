import socket
import threading
from time import sleep

HOST = "0.0.0.0"
PORT = 9002

LETRA = ""

CEP = ["", ""]
NOME = ["", ""]

semaforo = threading.Semaphore(0)

semaforo_jogadas = [threading.Semaphore(0), threading.Semaphore(1)]

semaforo.acquire()
def rodar_stop(conn, addr, tid):
    global CEP
    global NOME
    
    with conn:

        conn.sendall(LETRA.encode())

        conn.sendall("CEP: ".encode())
        resposta = conn.recv(1024).decode("")
        CEP[tid] = resposta

        conn.sendall("Nome: ".encode())
        resposta = conn.recv(1024).decode("")
        NOME[tid] = resposta

        NOME[tid] = resposta

    
    pass

def iniciar_servidor():
    global LETRA
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server:
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) #para n dar problema caso a porta esteja sendo usada
        server.bind((HOST, PORT))
        server.listen()

        print("[sistema] Esperando Jogador 1...")

        conn_1, addr1 = server.accept()
        t1 = threading.Thread(target=rodar_stop, args=(conn_1, addr1), daemon=True)
        t1.start()

        conn_2, addr2 = server.accept()
        t2 = threading.Thread(target=rodar_stop, args=(conn_2, addr2), daemon=True)
        t2.start()

        LETRA = "T"

        semaforo.release()
        semaforo.release()

        for sem_i in semaforo_jogadas:
            sem_1.acquire()

        print(CEP)
        print(NOME)
        
        t1.join()
        t2.join()
    

if __name__ == "__main__":
    iniciar_servidor()
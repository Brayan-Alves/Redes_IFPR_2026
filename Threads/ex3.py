import threading
import time

WAITING_TIME = 0.1

# Semáforo
semaforo = threading.Semaphore(0) #impedir q duas threads diferentes acessem o mesmo dado simultaneamente

def thread_0():
    for i in range(1, 11): #roda o for do 1 ateh o 10
        semaforo.acquire() #diminui o contador caso seja 1, entra, caso tenha uma thread executando espera ateh ela terminar
    
        print(f"[Thread 0] {i}", flush=True)
    
        semaforo.release() #incrementa o valor do semaforo em 1
        time.sleep(WAITING_TIME)


def thread_1():
    for i in range(1, 11):
        semaforo.acquire()
        
        print(f"[Thread 1] {i}", flush=True)
    
        semaforo.release()
        time.sleep(WAITING_TIME)


#instânciamento de threads
t0 = threading.Thread(target=thread_0)
t1 = threading.Thread(target=thread_1)

#start de threads
t0.start()
t1.start()

#começa o semaforo, incrementa em 1

semaforo.release()
# Aguarda as threads finalizarem
print("[Main] Aguardando threads")
t0.join()
t1.join()

print("[Main] Finalizado")
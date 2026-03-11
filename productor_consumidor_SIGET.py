import threading
import time
import random

BUFFER_SIZE = 5
buffer = []

empty = threading.Semaphore(BUFFER_SIZE)
full = threading.Semaphore(0)
mutex = threading.Lock()

DATOS_POR_SENSOR = 5

def productor(id_sensor):
    for i in range(DATOS_POR_SENSOR):

        dato = random.randint(1, 100)

        empty.acquire()
        mutex.acquire()

        buffer.append(dato)
        print(f"[Sensor {id_sensor}] produjo dato: {dato} | Buffer: {buffer}")

        mutex.release()
        full.release()

        time.sleep(random.uniform(0.5, 1.5))


def consumidor(id_modulo):
    while True:

        full.acquire()
        mutex.acquire()

        if buffer:
            dato = buffer.pop(0)
            print(f"--> [Analizador {id_modulo}] procesó dato: {dato} | Buffer: {buffer}")

        mutex.release()
        empty.release()

        time.sleep(random.uniform(0.5, 1.5))


def main():

    print("\nSIMULACIÓN SIGET - PRODUCTOR CONSUMIDOR\n")

    sensores = [
        threading.Thread(target=productor, args=(1,)),
        threading.Thread(target=productor, args=(2,)),
        threading.Thread(target=productor, args=(3,))
    ]

    analizadores = [
        threading.Thread(target=consumidor, args=(1,), daemon=True),
        threading.Thread(target=consumidor, args=(2,), daemon=True)
    ]

    for a in analizadores:
        a.start()

    for s in sensores:
        s.start()

    for s in sensores:
        s.join()

    print("\nTodos los sensores terminaron de producir datos.\n")

    time.sleep(5)

    print("\nFin de la simulación.\n")


if __name__ == "__main__":
    main()
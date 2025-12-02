"""Deve rodar em loop infinito.
Cada vez deve chamar dequeue() para buscar a próxima tarefa.
Se não houver tarefas, deve esperar um pouco.
Se houver, deve simular processamento com um delay.
Deve imprimir logs:
quando começa a processar,
quando termina,
e se deu algum erro."""

from queue_store import taskDeque
import time

def worker():
    while True:
        if taskDeque:
            task = taskDeque.popleft()
            print(f"[EXECUTE] executando: {task}")
            time.sleep(5)
        else:
            print("[EXECUTE] fila vazia")
            time.sleep(6)

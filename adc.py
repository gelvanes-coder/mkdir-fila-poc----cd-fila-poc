#SETOR RESPONSÁVEL PELA ADIÇÃO DE NOVOS ITÉNS AO SISTEMA 
from queue_store import taskDeque

def add_task(task):
    taskDeque.append(task)
    print(f"[PRODUTOR] adicionou: {task}")

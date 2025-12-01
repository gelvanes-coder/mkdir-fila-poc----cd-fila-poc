#Deve gerar tarefas utilizando um contador incremental 
#cada tarefa deve ter um ID unico e conteudo 
#deve chamar a função enqueue() para enviar tarefas para a fila
#deve adicionar um pequeno atraso as tarefas 
#Deve imprimir logs informando quando cada tarefa for concluida 
from queue_store import taskDeque

def add_task(task):
    taskDeque.append(task)
    print(f"[PRODUTOR] adicionou: {task}")

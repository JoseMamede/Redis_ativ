import redis

# Conexão com redis
r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True 
)

USER_ID = 101
CHAVE_TAREFAS = f'user:{USER_ID}:tarefas'

r.delete(CHAVE_TAREFAS)
print(f"Chave '{CHAVE_TAREFAS}' limpa para novo teste.")


print("\n--- Adicionando Tarefas (rpush) ---")
r.rpush(CHAVE_TAREFAS, 'Comprar leite', 'Pagar contas', 'Estudar Redis')

print("\n--- Lista Completa (lrange 0, -1) ---")
print("Tarefas atuais:", r.lrange(CHAVE_TAREFAS, 0, -1))

print("\n--- Removendo o Primeiro Elemento (lpop) ---")
tarefa_concluida = r.lpop(CHAVE_TAREFAS)
print(f"Tarefa concluída e removida: {tarefa_concluida}")

print("\n--- Lista Restante ---")
print("Tarefas restantes:", r.lrange(CHAVE_TAREFAS, 0, -1))
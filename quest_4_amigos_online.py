import redis

r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

CHAVE_ONLINE = 'usuarios:online'


# limpa a chave antes de começar

r.delete(CHAVE_ONLINE)
print(f"Chave '{CHAVE_ONLINE}' limpa. Todos os usuários offline.")
print("\n--- Usuarios se Conectam (SADD) ---")

# Adiciona varios IDs de usuários ao conjunto de online
r.sadd(CHAVE_ONLINE, 'user:123', 'user:456', 'user:789', 'user:007')
r.sadd(CHAVE_ONLINE, 'user:456') # Tentativa de adicionar um usuário já online - vai ser ignorada
print("\n--- Verificacao de Status ---")
status_123 = r.sismember(CHAVE_ONLINE, 'user:123')
status_999 = r.sismember(CHAVE_ONLINE, 'user:999')
print(f"O usuario 'user:123' está online? {status_123}")
print(f"O usuario 'user:999' está online? {status_999}")

print("\n--- Lista de Todos Online (SMEMBERS) ---")
usuarios_online = r.smembers(CHAVE_ONLINE)
print(f"Total de usuários online: {r.scard(CHAVE_ONLINE)}")
print("IDs online:", usuarios_online)

print("\n--- Usuarios se Desconectam (SREM) ---")
r.srem(CHAVE_ONLINE, 'user:456', 'user:007')
print("Usuários 'user:456' e 'user:007' removidos.")

print("\n--- Resultado Final ---")
print(f"Total de usuários online restantes: {r.scard(CHAVE_ONLINE)}")
print("IDs online restantes:", r.smembers(CHAVE_ONLINE))
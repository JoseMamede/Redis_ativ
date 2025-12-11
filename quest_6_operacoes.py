import redis

r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

USER_ID = 'user:joao'
CHAVE_SEGUIDORES = f'{USER_ID}:seguidores' 
CHAVE_SEGUINDO = f'{USER_ID}:seguindo'   


r.delete(CHAVE_SEGUIDORES, CHAVE_SEGUINDO)
print("Chaves de seguidores e seguindo limpas.")


r.sadd(CHAVE_SEGUIDORES, 'user:ana', 'user:bruno', 'user:carla', 'user:davi')

r.sadd(CHAVE_SEGUINDO, 'user:bruno', 'user:davi', 'user:elaine', 'user:felipe')

print("\nDados iniciais adicionados:")
print(f"Seguidores (quem me segue): {r.smembers(CHAVE_SEGUIDORES)}")
print(f"Seguindo (quem eu sigo):    {r.smembers(CHAVE_SEGUINDO)}")

amigos_em_comum = r.sinter(CHAVE_SEGUIDORES, CHAVE_SEGUINDO)
print("\n--- Interseção (SINTER): Amigos em Comum ---")
print(f"Amigos em comum: {amigos_em_comum}")


todos_contatos = r.sunion(CHAVE_SEGUIDORES, CHAVE_SEGUINDO)
print("\n--- União (SUNION): Todos os Contatos Únicos ---")
print(f"Todos os contatos: {todos_contatos}")
nao_me_seguem = r.sdiff(CHAVE_SEGUINDO, CHAVE_SEGUIDORES)
print("\n--- Diferença (SDIFF): Quem eu Sigo que Não Me Segue ---")
print(f"Quem eu sigo, mas não me segue de volta: {nao_me_seguem}")
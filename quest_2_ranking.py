import redis

# mesma coisa que o anterior
r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

CHAVE_RANKING = 'ranking:global'
r.delete(CHAVE_RANKING)
print(f"Chave '{CHAVE_RANKING}' limpa para novo teste.")
print("\n--- Adicionando Jogadores ao Ranking (ZADD) ---")

r.zadd(CHAVE_RANKING, {
    'Ana': 100, 
    'Bruno': 150, 
    'Carlos': 90, 
    'Daniela': 120, 
    'Eduardo': 180, 
    'Fernanda': 110
})

print("Pontuações iniciais adicionadas.")
print("\n--- Atualizando Pontuação da Ana ---")

r.zadd(CHAVE_RANKING, {'Ana': 200}) 

print("Ana foi atualizada para 200 pontos.")
print("\n--- Listando o Top 5 (ZREVRANGE com scores) ---")
top_5 = r.zrevrange(CHAVE_RANKING, 0, 4, withscores=True)


print(f"Total de jogadores no ranking: {r.zcard(CHAVE_RANKING)}")
print("Top 5:")
for rank, (player, score) in enumerate(top_5, 1):
    print(f"  {rank}. {player} - Score: {int(score)}")

    
print("\n--- Removendo Carlos do Ranking (ZREM) ---")
r.zrem(CHAVE_RANKING, 'Carlos')
print("Carlos removido.")

# Verifica o novo Top 5
novo_top_5 = r.zrevrange(CHAVE_RANKING, 0, 4, withscores=True)
print("\nNovo Top 5 após remoção:")
for rank, (player, score) in enumerate(novo_top_5, 1):
    print(f"  {rank}. {player} - Score: {int(score)}")
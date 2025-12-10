import redis

# Chega, você ja entendeu no primeiro
r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)

CHAVE_PAGINA = 'acessos:pagina:sobre'
r.delete(CHAVE_PAGINA)
print(f"Chave '{CHAVE_PAGINA}' limpa, contador resetado.")



print("\n--- Simulando 5 acessos à página ---")
r.incr(CHAVE_PAGINA)
print(f"Acessos atuais: {r.get(CHAVE_PAGINA)}")

r.incr(CHAVE_PAGINA)
print(f"Acessos atuais: {r.get(CHAVE_PAGINA)}")

r.incr(CHAVE_PAGINA)
r.incr(CHAVE_PAGINA)
r.incr(CHAVE_PAGINA)

print("\n--- Resultado Final (GET) ---")
total_acessos = r.get(CHAVE_PAGINA)
print(f"A página '{CHAVE_PAGINA}' foi acessada {total_acessos} vezes.")

r.incrby(CHAVE_PAGINA, 10) 
total_acessos_novo = r.get(CHAVE_PAGINA)
print(f"\nApós incremento de 10 (incrby), total: {total_acessos_novo}")
import redis
import time

# isso aqu... sem comentarios
r = redis.Redis(
    host='localhost',
    port=6379,
    decode_responses=True
)


USER_ID = 'user:999'
CHAVE_LIMIT = f'rate_limit:{USER_ID}'
LIMITE_REQUISICOES = 5
TEMPO_EXPIRACAO_SEGUNDOS = 60 

def checar_limite_requisicoes(user_id):
    """
    Verifica e incrementa o contador de requisições para um usuário.
    Retorna True se permitido, False se bloqueado.
    """
    # 1. Incrementa o contador. Se a chave for nova, o valor vai ser um 
    count = r.incr(CHAVE_LIMIT)

    if count == 1:
        # garante que o contador será resetado após 60 segundos
        r.expire(CHAVE_LIMIT, TEMPO_EXPIRACAO_SEGUNDOS)
        print(f"[REQUISIÇÃO ACEITA] Novo ciclo iniciado. Contagem: {count}/{LIMITE_REQUISICOES}")
        return True

   
    if count > LIMITE_REQUISICOES:
        ttl = r.ttl(CHAVE_LIMIT) # Verifica quanto falta para expirar
        print(f"[BLOQUEADO] Limite excedido ({count}/{LIMITE_REQUISICOES}). Tente novamente em {ttl} segundos.")
        return False

    print(f"[REQUISIÇÃO ACEITA] Contagem: {count}/{LIMITE_REQUISICOES}")
    return True

print(f"--- Teste de Rate Limiting ({LIMITE_REQUISICOES} requisições/minuto) ---")

for i in range(1, 8):
    print(f"\nTentativa {i}:", end=" ")
    checar_limite_requisicoes(USER_ID)
    time.sleep(0.1) 

ttl_restante = r.ttl(CHAVE_LIMIT)
print(f"\nTempo de vida restante da chave (TTL): {ttl_restante} segundos.")
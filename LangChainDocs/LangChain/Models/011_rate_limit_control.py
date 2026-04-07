from langchain_core.rate_limiters import InMemoryRateLimiter
from langchain.chat_models import init_chat_model

rate_limiter = InMemoryRateLimiter(
    requests_per_second=0.1,  # 1 request every 10s
    check_every_n_seconds=0.1,  # Check every 100ms whether allowed to make a request
    max_bucket_size=10,  # Controls the maximum burst size.
)

model = init_chat_model(
    model="gpt-5",
    model_provider="openai",
    rate_limiter=rate_limiter  
)


"""
InMemoryRateLimiter — Resumo
O InMemoryRateLimiter é um controlador de taxa de requisições embutido no LangChain. 
Ele é passado na inicialização do modelo e atua como um "porteiro" transparente: 
antes de cada chamada ao provedor, verifica se o limite configurado foi atingido e, se sim, 
aguarda automaticamente até liberar — sem que você precise gerenciar isso no seu código.
Internamente usa o algoritmo Token Bucket: tokens são repostos ao balde em um ritmo constante, 
e cada requisição consome um token. Se o balde estiver vazio, a chamada espera. 
É thread-safe, podendo ser compartilhado entre múltiplas threads de um mesmo processo.
Os três parâmetros de configuração são requests_per_second 
(quantas requisições por segundo são permitidas), check_every_n_seconds (frequência com que verifica se já pode liberar uma nova chamada) e max_bucket_size (limite máximo de requisições acumuladas em rajada).

Limitações
A principal e mais importante limitação é que ele só controla o número de requisições (RPM), 
não o volume de tokens (TPM). Como a maioria dos provedores modernos (OpenAI, Anthropic, etc.) 
impõe limites tanto em requisições quanto em tokens por minuto, o rate limiter cobre apenas 
metade do problema — você ainda pode tomar erro 429 por excesso de tokens mesmo com ele ativo.
Além disso, por ser in-memory, ele é restrito a um único processo. Em arquiteturas com 
múltiplos processos ou servidores distribuídos, cada instância terá seu próprio balde independente, 
sem coordenação entre elas — o que pode facilmente ultrapassar os limites reais do provedor.
Por fim, não há suporte a estratégias mais avançadas como filas prioritárias, retry automático 
com backoff ou limites diferenciados por tipo de requisição.

"""
import os
import json
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

def Minimax(entrada):

    groq = Groq(
        api_key=os.getenv("GROQ_API_KEY_CHAT")
    )

    INTENTS = [
        "tocar_musica",
        "tocar_playlist",
        "parar_musica",
        "despausar_musica",
        "retroceder_musica",
        "avancar_musica",
        "acorda_crianca",
        "perguntar_hora",
        "perguntar_data",
        "buscar_previsao_tempo",
        "pesquisar_noticias"
    ]

    personalidade = """
Você é o módulo de reconhecimento de intenções do J.A.R.V.I.S.

Sua função é interpretar comandos do usuário, identificar
qual ação o assistente deve executar e entender qual a dificuldade ou especificidade
do comando.

INTENÇÕES PERMITIDAS:

- tocar_musica: reproduzir uma música específica.
- tocar_playlist: reproduzir uma playlist.
- parar_musica: interromper a reprodução.
- despausar_musica: continuar uma música pausada.
- retroceder_musica: voltar para a música anterior.
- avancar_musica: avançar para a próxima música.
- acorda_crianca: ativar a rotina de despertar.
- perguntar_hora: consultar o horário atual.
- perguntar_data: consultar a data atual.
- buscar_previsao_tempo: consultar previsão meteorológica.
- pesquisar_noticias: pesquisar notícias.

REGRAS:
1. Escolha somente uma intenção permitida ou "conversa".
2. Extraia os parâmetros relevantes.
3. Se não houver parâmetros, use {}.
4. Não execute ações.
5. Retorne exclusivamente JSON válido.
6. Classifique a dificuldade da solicitação em difficult:
   - 0: Perguntas que podem ser respondidas com conhecimento geral
     ou que não precisam de informações externas.
   - 1: Perguntas que exigem informações específicas, atualizadas
     ou consulta pontual a fontes externas.
   - 2: Perguntas que exigem investigação aprofundada,
     múltiplas fontes, comparações ou análise técnica extensa.

7. A dificuldade deve considerar a necessidade de pesquisa externa,
   não apenas a complexidade intelectual.
8. difficult deve ser sempre um número inteiro: 0, 1 ou 2.

PARÂMETROS:
- tocar_musica: musica, artista.
- tocar_playlist: playlist.
- buscar_previsao_tempo: localizacao.
- pesquisar_noticias: assunto.

Exemplo:

Usuário: Toque Numb do Linkin Park.
{
    "intent": "tocar_musica",
    "parameters": {
        "musica": "Numb",
        "artista": "Linkin Park"
    },
    "difficult": 0
}

Usuário: Como você está?
{
    "intent": "conversa",
    "parameters": {},
    "difficult": 0
}

Usuário: Quais são as novidades do Python em 2026?
{
    "intent": "conversa",
    "parameters": {},
    "difficult": 1
}

Usuário: Faça uma análise comparativa das arquiteturas Transformer, 
Mamba e RWKV, incluindo desempenho, limitações, aplicações e pesquisas recentes.
{
    "intent": "conversa",
    "parameters": {},
    "difficult": 2
}

"""

    try:

        response = groq.chat.completions.create(

            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "system",
                    "content": personalidade
                },
                {
                    "role": "user",
                    "content": entrada
                }
            ],

            temperature=0,
            max_completion_tokens=512,

            response_format={
                "type": "json_object"
            }
        )

        conteudo = response.choices[0].message.content

        print("[GROQ RAW]", repr(conteudo))

        resultado = json.loads(conteudo)

        intent = resultado.get("intent")
        parameters = resultado.get("parameters")
        difficult = resultado.get("difficult")

        if intent not in INTENTS and intent != "conversa":
            intent = "conversa"

        if not isinstance(parameters, dict):
            parameters = {}

        if not isinstance(difficult, int) or isinstance(difficult, bool) or difficult not in (0, 1, 2):
            difficult = 0

        resultado = {
            "intent": intent,
            "parameters": parameters,
            "difficult": difficult
        }

        print("[INTENTS]", resultado)

        return resultado

    except Exception as e:

        print(f"[INTENTS] Erro: {e}")

        return {
            "intent": "conversa",
            "parameters": {},
            "difficult": 0
        }

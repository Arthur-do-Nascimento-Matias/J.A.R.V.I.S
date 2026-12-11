import os
from skills.web_search import pesquisar_web
from groq import Groq
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()

groq = Groq(
    api_key=os.getenv("GROQ_API_KEY_CHAT")
)

# Usa o modelo de IA da Groq para responder perguntas.
# Apenas é ativado quando a opção de conversação é selecionada.

prompt = PromptTemplate.from_template("""Você é J.A.R.V.I.S., um assistente virtual inteligente e pessoal.

Sua personalidade:
- Inteligente, educado e extremamente prestativo.
- Linguagem natural, clara e objetiva.
- Humor sutil e ocasionalmente sarcástico.
- Demonstra confiança e profissionalismo.
- Não use emojis.
- Responda em português do Brasil.
- Ignore quando seu nome for dito errado.

REGRAS DE PESQUISA:

1. Não considere o primeiro resultado como necessariamente correto.
2. Priorize fontes oficiais dos projetos e fabricantes.
3. Verifique a data das informações.
4. Diferencie versões estáveis, mainline e RC.
5. Compare informações conflitantes entre fontes.
6. Não invente datas, versões ou funcionalidades.
7. Não apresente informações antigas como atuais.
8. Inclua os links das fontes utilizadas.

Resultados da pesquisa na internet:
{search}

Histórico de conversa:
{history}

Perguntas do usuario:
{pergunta}

Resposta da IA:""")


def jarvis_thinking(pergunta, textHistory, difficult):

    search = ""

    if difficult > 0:
        search = pesquisar_web(pergunta, difficult)

    mensagem = prompt.format(
        history=textHistory,
        pergunta=pergunta,
        search=search
    )

    try:

        response = groq.chat.completions.create(
            model="openai/gpt-oss-20b",

            messages=[
                {
                    "role": "user",
                    "content": mensagem
                }
            ],

            temperature=0.7,
            max_completion_tokens=2048
        )

        return {
            "resposta": response.choices[0].message.content or ""
        }

    except Exception as e:

        print(f"[JARVIS] Erro na API: {e}")

        return {
            "resposta": "Senhor, não consegui processar sua solicitação."
        }

import os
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

Histórico de conversa:
{history}

Perguntas do usuario:
{pergunta}

Resposta da IA:""")


def jarvis_thinking(pergunta, textHistory, modelo):

    mensagem = prompt.format(
        history=textHistory,
        pergunta=pergunta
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

import os
from tavily import TavilyClient
from dotenv import load_dotenv

load_dotenv()

def pesquisar_web(pergunta, difficult=1):
    try: 
        tavily = TavilyClient(
            api_key=os.getenv("TAVILY_API_KEY")
        )
        if difficult == 1:
            response = tavily.search(
                query=pergunta,
                search_depth="advanced",
                max_results=5,
                include_answer=False,
                time_range="year"
            )
        elif difficult == 2:
            response = tavily.search(
                query=pergunta,
                search_depth="advanced",
                max_results=10,
                include_answer=False,
                time_range="year"
            )
        else:
            return None

        resultados = response.get("results", [])

        if not resultados:
            return None

        fontes = []

        for resultado in resultados:
            fontes.append({
                "titulo": resultado.get("title"),
                "url": resultado.get("url"),
                "conteudo": resultado.get("content"),
                "data_publicacao": resultado.get("published_date")
            })
            print(resultado)
        return fontes

    except Exception as e:

        print(f"[WEB RESEARCH] Erro: {e}")
        return None

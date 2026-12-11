from skills.music_player import (
    tocar_playlist,
    tocar_musica,
    parar_musica,
    despausar_musica,
    retroceder_musica,
    avancar_musica,
    acorda_crianca
)
from skills.jarvis_thinking import (
    jarvis_thinking
)
from skills.time import (
    perguntar_hora,
    perguntar_data
)
from skills.weather import (
    buscar_previsao_tempo
)
from skills.news import (
    pesquisar_noticias
)
from skills.apresentacao import (
    apresentar_se
)

class Router:

    def __init__(self):
        self.funcoes= {
                "tocar_musica": tocar_musica,
                "tocar_playlist": tocar_playlist,
                "parar_musica": parar_musica,
                "despausar_musica": despausar_musica,
                "retroceder_musica": retroceder_musica,
                "avancar_musica": avancar_musica,
                "acorda_crianca": acorda_crianca,
                "perguntar_hora": perguntar_hora,
                "perguntar_data": perguntar_data,
                "buscar_previsao_tempo": buscar_previsao_tempo,
                "pesquisar_noticias": pesquisar_noticias,
                "apresentar-se": apresentar_se
        }

    def executar(self, comando, pergunta, modelo, textHistory):


        intent = comando["intent"]
        parameters = comando["parameters"]
        difficult = comando["difficult"]

        funcao = self.funcoes.get(intent)

        if not funcao:
            return jarvis_thinking(pergunta, textHistory, difficult)

        if intent == "buscar_previsao_tempo":
            return funcao(
                localizacao=parameters.get("localizacao", ""),
                dia=parameters.get("data", parameters.get("dia"))
            )

        return funcao(*parameters.values())
         
router = Router()

import requests
from models.moovie import Moovie

class MoovieService:
    def __init__(self):
        self.url_api = "https://api-content.ingresso.com/v0/carousel/5/partnership/home?carousels=em-cartaz"
        self.headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
            "Accept": "application/json"
        }

    def search_moovies(self):
        """
        Retorna uma lista de objetos Moovie com base na API do Ingresso.
        """
        response = requests.get(self.url_api, headers=self.headers)

        if response.status_code != 200:
            print("Erro ao acessar API:", response.status_code)
            return []

        dados = response.json()
        eventos = dados[0]["events"]  # pegar só os primeiros 'limite' filmes

        lista_filmes = []
        for f in eventos:
            titulo = f.get("title")
            genero = ", ".join(f.get("genres", ["Desconhecido"]))
            ano = f.get("premiereDate", {}).get("localDate", "Desconhecido")[:4]

            filme = Moovie(titulo, genero, ano)
            lista_filmes.append(filme)

        return lista_filmes

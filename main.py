import requests

url_api = "https://api-content.ingresso.com/v0/carousel/5/partnership/home?carousels=em-cartaz"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
    "Accept": "application/json"
}

response = requests.get(url_api, headers=headers)

if response.status_code == 200:
    dados = response.json()
    
    # A lista de filmes está em dados[0]["events"]
    filmes = dados[0]["events"]
    
    for f in filmes:
        print("Título:", f.get("title"))
        print("Classificação:", f.get("contentRating"))
        print("Sinopse:", f.get("synopsis"))
        print("URL do site:", f.get("siteURL"))
        
        # Pegando o poster horizontal (se existir)
        imagens = f.get("images", [])
        poster = next((img["url"] for img in imagens if img["type"] == "PosterHorizontal"), None)
        print("Poster:", poster)
        
        print("-" * 80)
else:
    print("Erro ao acessar API:", response.status_code)

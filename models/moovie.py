class Moovie:
    def __init__(self, titulo, genero, ano):
        self.titulo = titulo
        self.genero = genero
        self.ano = ano

    def __str__(self):
        return f"{self.titulo} ({self.genero}) ({self.ano})"
    
    def show_details(self):
        print(f"Título: {self.titulo}")
        print(f"Gênero: {self.genero}")
        print(f"Ano {self.ano}")
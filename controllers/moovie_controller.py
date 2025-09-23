from models.moovie import Moovie

class MoovieController:
    def __init__(self):
        self.moovies =  []

    def add_movies(self, titulo, genero, ano):
        moovie = Moovie(titulo, genero, ano)
        self.moovies.append(moovie)
        return moovie
    
    def listMoovies(self, limit=None):
        if limit:
            return self.moovies[:limit]
        return self.moovies
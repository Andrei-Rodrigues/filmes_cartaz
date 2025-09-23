from services.moovie_service import MoovieService

def main():
    service = MoovieService()
    filmes = service.search_moovies()

    for f in filmes:
        print(f)
        f.show_details()
        print("-" * 50)

if __name__ == "__main__":
    main()

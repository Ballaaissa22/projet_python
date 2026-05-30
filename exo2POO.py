class Commune:
    compteur = 0
    def __init__(self, nom:str, population:int, superficie:float):
        self.nom = nom
        self.population = population
        self.superficie = superficie
        Commune.compteur += 1

    def densite(self):
        return self.population / self.superficie
    
    @classmethod

    def nombre_commune(cls):
        print(f"le nombre de commune est : {Commune.compteur}\n")

commune1 = Commune("Dakar", 1200000, 26860)
commune2 = Commune("Thies", 1207820, 3060)
commune3 = Commune("Saint-louis", 138900, 19070)
commune4 = Commune("Ziguinchor", 890900, 268870)

Commune.nombre_commune()

for commune in [commune1,commune2,commune3,commune4]:
    print(f"La densité de {commune.nom} est {commune.densite():.2f}hab/km2")
    

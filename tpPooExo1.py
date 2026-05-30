class PointGps:
    
    def __init__(self, nom: str, latitude: float, longitude:float):
        self.nom = nom
        self.latitude = latitude
        self.longitude = longitude

    def afficher(self):
        print(f"le nom est {self.nom}, il est a {self.latitude} latitude et a {self.longitude}")



    def est_valide(self):
       
        self.latitude = float(input("Veuillez saisir la latitude : "))
        self.longitude = float(input("Veuillez saisir la longitude : "))

        if -90 <= self.latitude <= 90 and -180 <= self.longitude <= 180:
            print(f"true")
        else:
            print(f"false")



pointGps1 = PointGps("ISI dakar", 14.693, -17.447)
# pointGps2 = PointGps("ISI keur Mssar", 14.699, -12.447)
# pointGps1.afficher()
pointGps1.est_valide()
class ObjetGeographique:
    
    def __init__(self, nom: str, system_ref: str):
      self.nom = nom
      self.system_ref = system_ref

    def info(self):
       print(f"le nom est {self.nom} et le system geographique est {self.system_ref}")

    class PointRepere:
       
        def __init__(self, latitude: float, longitude: float):
          self.latitude = latitude
          self.longitude = longitude

        def info(self):
           super().info()
           print(f"les cordonnées sont la latitude:{self.latitude} et la longitude : {self.longitude}")
        
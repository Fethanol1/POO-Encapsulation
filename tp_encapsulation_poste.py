class salle():
    def __init__(self, nom, capacite_max):
        self._nom = nom
        self._capacite_max = capacite_max
        self._postes = []

    def nombre_postes(self):
        return(len(self._postes))
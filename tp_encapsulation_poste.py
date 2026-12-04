from tp_encapsulation import pc1

class salle():
    def __init__(self, nom, capacite_max):
        self._nom = nom
        self._capacite_max = capacite_max
        self._postes = []

    def nombre_postes(self):
        return(len(self._postes))

    def ajouter_postes(self, postes):
        for pc in self._postes:
            if len(self._postes) < self._capacite_max:
                self._postes.append(postes)
                return(True)
        return(False)

B204 = salle("B204", 3)       
print(len(B204._postes))
B204._postes.append(pc1)
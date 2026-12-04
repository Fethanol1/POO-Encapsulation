from tp_encapsulation_poste import salle

class Ordinateur:
    def __init__(self, nom, ram):
        self._nom = nom 
        self._ram = ram
        self._en_panne = False

    def __str__(self):
        texte = self.get_nom() + " (" + str(self.get_ram()) + " Go)"
        if self.is_en_panne() == True:
            texte = texte + " - EN PANNE"
        return (texte)

    def declarer_panne(self):
        self.set_en_panne(True)

    def reparer(self):
        self.set_en_panne(False)

    def est_puissant(self):
        return self.get_ram() >= 16
    
    def ajouter_ram(self, go):
        if go > 0:
            self.set_ram(self._ram + go) 
            return(True)
        else :
            return(False)

    def supprimer_pc(self, parc):
        parc.remove(self)

    def get_nom(self):
        return(self._nom)

    def get_ram(self):
        return(self._ram)

    def is_en_panne(self):
        return(self._en_panne)

    def set_en_panne(self, valeur):
        self.is_en_panne = valeur

    def set_ram(self, valeur):
        if valeur > 0:
            self._ram = valeur
            return(True)
        return(False)

pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)

print(pc1)
print(pc2)
print(pc3)

print(pc1.set_ram(16), pc1.get_ram())
print(pc1.set_ram(-4), pc1.get_ram())
print(pc1.set_ram(0), pc1.get_ram())


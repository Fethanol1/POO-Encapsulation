class Ordinateur:
    def __init__(self, nom, ram):
        self._nom = nom 
        self._ram = ram
        self._en_panne = False

    def __str__(self):
        texte = self.get_nom + " (" + str(self.get_ram) + " Go)"
        if self.is_en_panne == True:
            texte = texte + " - EN PANNE"
        return (texte)

    def declarer_panne(self):
        self.is_en_panne = True

    def reparer(self):
        self.is_en_panne = False

    def est_puissant(self):
        return self.get_ram >= 16
    
    def ajouter_ram(self, go):
        if go > 0:
            self.get_ram += go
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

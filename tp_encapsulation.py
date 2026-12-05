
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
        self._en_panne = valeur

    def set_ram(self, valeur):
        if valeur > 0:
            self._ram = valeur
            return(True)
        return(False)
class salle:
    def __init__(self, nom, capacite_max):
        self._nom = nom
        self._capacite_max = capacite_max
        self._postes = []

    def nombre_postes(self):
        return(len(self._postes))

    def ajouter_postes(self, postes):
        if len(self._postes) >= self._capacite_max:
                texte = postes._nom + " refuser"
                return(texte)
        for pc in self._postes:
            if postes._nom == pc._nom:
                return(False)
        self._postes.append(postes)
        return(True)

    def poste_en_panne(self):
        poste_panne = []
        for pc in self._postes:
            if pc._en_panne == True:
                poste_panne.append(pc._nom)
        return(poste_panne)

    def nb_poste_en_panne(self):
        compteur_panne = 0
        for pc in self._postes:
            if pc._en_panne == True:
                compteur_panne += 1
        return(compteur_panne)

    def ram_totale(self):
        ram_total = 0
        for pc in self._postes:
            if len(self._postes) == 0:
                print(None)
            ram_total += pc._ram
        return(ram_total)

    def plus_puissant(self):
        pc_plus_puissant = ""
        ram_max = 0
        for pc in self._postes:
            if len(self._postes) == 0:
                return(None)
            if pc._ram > ram_max:
                ram_max = pc._ram
                pc_plus_puissant = pc._nom
                return(pc_plus_puissant)

    def rapport(self):
        texte = "salle " + self._nom + " : " + str(self.nombre_postes()) + " postes sur "  
        texte = texte + str(self._capacite_max) + " places \n"
        for pc in self._postes:
            texte = texte + str(pc) + "\n"
        texte = texte + "En panne : " + str(self.nb_poste_en_panne())
        return(texte)

    def reparer_tout(self):
        for pc in self._postes:
            if pc._en_panne == True:
                pc._en_panne = False
                print(f"Le poste {pc._nom} est réparé")
        return(True)
        

pc1 = Ordinateur("PC01", 8)
pc2 = Ordinateur("PC02", 16)
pc3 = Ordinateur("PC03", 4)  
pc4 = Ordinateur("PC04", 8) 
pc5 = Ordinateur("PC05", 4) 
pc6 = Ordinateur("PC06", 16) 
B204 = salle("B204", 3)
B205 = salle("B205", 3)

print(pc1)
print(pc2)
print(pc3)

print(pc1.set_ram(16), pc1.get_ram())
print(pc1.set_ram(-4), pc1.get_ram())
print(pc1.set_ram(0), pc1.get_ram())
 
print(B204.ajouter_postes(pc1), B204._postes)
print(B204.ajouter_postes(pc2), B204._postes)
print(B204.ajouter_postes(pc2), B204._postes)
print(B204.ajouter_postes(pc3), B204._postes)

pc1.declarer_panne()
pc2.declarer_panne()
print(B204.poste_en_panne())

print(B204.ram_totale())
print(B204.plus_puissant())
print(B205.plus_puissant())
print(B205.ram_totale())

print(B204.rapport())
print(B204.reparer_tout()) #Pour effet de passer l'attribut en_panne à False

B206 = salle("B206", 5)
print(B206.ajouter_postes(pc1))
print(B206.ajouter_postes(pc2))
print(B206.ajouter_postes(pc3))
print(B206.ajouter_postes(pc4))
print(B206.ajouter_postes(pc5))
print(B206.ajouter_postes(pc6))
pc1.declarer_panne()
pc2.declarer_panne()
print(B206.rapport())
B206.reparer_tout()
print(B206.rapport())

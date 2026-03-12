
# PARTIE 1 : Classe abstraite Boisson

from abc import ABC, abstractmethod
from dataclasses import dataclass

class Boisson(ABC):
    # Toute boisson DOIT avoir un prix
    @abstractmethod
    def cout(self):
        pass

    # Toute boisson DOIT avoir une description
    @abstractmethod
    def description(self):
        pass

    # Partie 4
    def __add__(self, other):
        desc = self.description() + " + " + other.description()
        prix = self.cout() + other.cout()  

        class BoissonCombinee(Boisson):
            def cout(self): return prix
            def description(self): return desc

        return BoissonCombinee()



# PARTIE 2 : Boissons concrètes (Café et Thé)
class Cafe(Boisson):
    def cout(self):
        return 2.0

    def description(self):
        return "Café simple"


class The(Boisson):
    def cout(self):
        return 1.5

    def description(self):
        return "Thé"

# PARTIE 3 : Décorateurs d'ingrédients

# Classe de base pour tous les ingrédients
class DecorateurBoisson(Boisson):
    def __init__(self, boisson):
        self._boisson = boisson


# Ingrédient : Lait (+0.5€)
class Lait(DecorateurBoisson):
    def cout(self):
        return self._boisson.cout() + 0.5

    def description(self):
        return self._boisson.description() + ", Lait"


# Ingrédient : Sucre (+0.2€)
class Sucre(DecorateurBoisson):
    def cout(self):
        return self._boisson.cout() + 0.2

    def description(self):
        return self._boisson.description() + ", Sucre"


# Ingrédient : Caramel (+0.7€)  ← Partie 6, question 1
class Caramel(DecorateurBoisson):
    def cout(self):
        return self._boisson.cout() + 0.7

    def description(self):
        return self._boisson.description() + ", Caramel"


# PARTIE 5 : Représentation d'un client (dataclass)

@dataclass
class Client:
    nom: str
    numero: int
    points_fidelite: int = 0 


# PARTIE 7.1 : Classe Commande

class Commande:
    def __init__(self, client):
        self.client = client
        self.boissons = []

    # Ajouter une boisson à la commande
    def ajouter_boisson(self, boisson):
        self.boissons.append(boisson)

    def prix_total(self):
        return sum(b.cout() for b in self.boissons)

    def afficher(self):
        print(f"Client : {self.client.nom}")
        for b in self.boissons:
            print(f"  - {b.description()} : {b.cout():.1f}€")
        print(f"Total : {self.prix_total():.1f}€")

# PARTIE 7.2 : Types de commandes

class CommandeSurPlace(Commande):
    def afficher(self):
        print("=== Commande SUR PLACE ===")
        super().afficher()


class CommandeEmporter(Commande):
    def afficher(self):
        print("=== Commande À EMPORTER ===")
        super().afficher()

# PARTIE 7.3 : Programme de fidélité

class Fidelite:

    def ajouter_points(self, client, montant):
        points = int(montant) 
        client.points_fidelite += points
        print(f"  +{points} points de fidélité ajoutés à {client.nom}")

# PARTIE 7.4

class CommandeFidele(Commande, Fidelite):
    def valider(self):
        self.afficher()
        self.ajouter_points(self.client, self.prix_total())

# PARTIE 6 : Méthode affichage commande simple (question 3)

def afficher_commande(boisson):
    print(f"Commande : {boisson.description()}")
    print(f"Prix : {boisson.cout():.1f}€")



# TESTS — Partie 7.5

print("=" * 50)
print("  TEST 1 : Café avec Lait et Sucre")
print("=" * 50)

boisson = Cafe()
boisson = Lait(boisson)
boisson = Sucre(boisson)
afficher_commande(boisson)

print()
print("=" * 50)
print("  TEST 2 : Combinaison de boissons (Partie 4)")
print("=" * 50)

cafe = Cafe()
the = The()
menu = cafe + the
print(f"Commande : {menu.description()}")
print(f"Prix : {menu.cout():.1f}€")

print()
print("=" * 50)
print("  TEST 3 : Café avec Caramel (Partie 6)")
print("=" * 50)

boisson2 = Cafe()
boisson2 = Caramel(boisson2)
afficher_commande(boisson2)

print()
print("=" * 50)
print("  TEST 4 : Commande fidélité complète (Partie 7)")
print("=" * 50)

# Créer un client
client = Client(nom="Ahmed", numero=1, points_fidelite=0)

# Créer des boissons
b1 = Lait(Sucre(Cafe()))
b2 = The()

# Créer une commande fidèle
commande = CommandeFidele(client)
commande.ajouter_boisson(b1)
commande.ajouter_boisson(b2)

# Valider (affiche + ajoute les points)
commande.valider()
print(f"Points de fidélité de {client.nom} : {client.points_fidelite}")
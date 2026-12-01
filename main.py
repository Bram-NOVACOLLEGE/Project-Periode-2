import random


class Kaart:
    def __init__(self, waarde, kleur):
        self.waarde = waarde
        self.kleur = kleur

    def __str__(self):
        return f"{self.naam(self.waarde)} van {self.kleur}"

    def naam(self, waarde):
        namen = {11: "Boer", 12: "Vrouw", 13: "Heer", 14: "Aas"}
        return namen.get(waarde, str(waarde))


class Deck:
    def __init__(self):
        self.kaarten = []
        self.maak_deck()

    def maak_deck(self):
        kleuren = ["Harten", "Ruiten", "Klaveren", "Schoppen"]
        waarden = range(2, 15)
        for kleur in kleuren:
            for waarde in waarden:
                nieuwe_kaart = Kaart(waarde, kleur)
                self.kaarten.append(nieuwe_kaart)

    def schudden(self):
        random.shuffle(self.kaarten)


deck = Deck()
deck.schudden()

for kaart in deck.kaarten:
    print(kaart)
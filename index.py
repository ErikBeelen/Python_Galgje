import random

woorden = ["python", "computer", "programmeren", "robot", "database", "variabele", "functie", "module", "script", "algoritme", "interface", "compiler", "debuggen", "framework", "bibliotheek", "netwerk", "server", "client", "protocol", "encryptie", "authenticatie"]

GALG = [
    """
    
     
     
     
     
=========
""",
    """
    
     |
     |
     |
     |
=========
""",
    """
  +---+
     |
     |
     |
     |
=========
""",
    """
  +---+
  O  |
     |
     |
     |
=========
""",
    """
  +---+
  O  |
  |  |
     |
     |
=========
""",
    """
  +---+
  O  |
 /|  |
     |
     |
=========
""",
    """
  +---+
  O  |
 /|\\ |
 /   |
     |
=========
""",
    """
  +---+
  O  |
 /|\\ |
 / \\ |
     |
=========
"""
]

def kies_woord():
    return random.choice(woorden)

def speel_galgje():
    geheim = kies_woord()
    geraden = set()
    fouten = 0
    max_fouten = len(GALG) - 1

    print("Welkom bij Galgje.")

    while fouten < max_fouten:
        print(GALG[fouten])
        
        weergave = "".join([letter if letter in geraden else "_" for letter in geheim])
        print("Woord:", weergave)
        print("Fouten:", fouten, "/", max_fouten)
        print("Geraden:", ", ".join(sorted(geraden)))

        if "_" not in weergave:
            print("Je hebt gewonnen!")
            break
        
        gok = input("\nRaad een letter: ").lower()

        if len(gok) != 1 or not gok.isalpha():
            print("Voer één letter in.")
            continue
        
        if gok in geraden:
            print("Deze letter heb je al geprobeerd.")
            continue
        
        geraden.add(gok)

        if gok not in geheim:
            fouten += 1
            print("Fout!")

    if fouten == max_fouten:
        print(GALG[fouten])
        print(f"Je hebt verloren! Het woord was: {geheim}")

speel_galgje()
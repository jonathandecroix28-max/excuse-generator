from config import SUJETS, VERBES, OBJETS

def generer_excuse():
    import random
    
    sujet = random.choice(SUJETS)
    verbe = random.choice(VERBES)
    objet = random.choice(OBJETS)
    
    remarque = ""
    if sujet == "Le voisin":
        remarque = " (Il est vraiment bizarre...)"
   
    elif sujet == "Mon chat":
        remarque = " (Il est mal élevé)"
        
    elif sujet == "Cyprien":
        remarque = "Le GOAT !!!!"
        
    phrase = f"Je suis désolé car {sujet.lower()} {verbe} {objet}.{remarque}"
    return phrase
def prix_course (compteur , heure):
    if heure >= 20 or heure < 6  :
        compteur_m = compteur * 1.5 
        return compteur_m 
    else :
        return compteur

assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0

print("valide")
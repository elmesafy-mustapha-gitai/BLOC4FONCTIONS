def prix_course(prix, heure):
    if heure < 0 or heure > 23:
        return "ERREUR"

    elif heure >= 20 or heure < 6:
        prix = prix * 1.5
        return prix

    else:
        return prix
assert prix_course(10, 19) == 10
assert prix_course(10, 20) == 15.0
assert prix_course(10, 5) == 15.0
# assert prix_course(10, 7) == 15.0
print(prix_course(10, 19))
print(prix_course(10, 24))
print(prix_course(10, 5))
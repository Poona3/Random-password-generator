import random
import string

def generate_password():
    pituus = int(input("Salasanan Pituus?: ").strip())
    sisällä_isot = input("Haluatko että salasanasi sisältää isoja kirjaimia?: ").strip().lower()
    sisällä_erityiset = input("Haluatko että salasanasi sisältää erityis kirjaimia?: ").strip().lower()
    sisällä_numeroita = input("Haluatko että salasanasi sisältää numeroita?: ").strip().lower()

    if pituus < 4:
        print("Salasanan pitää olla vähintään 4 kirjainta.")
        return

    pienet = string.ascii_uppercase
    isot = string.ascii_uppercase if sisällä_isot == "yes" else""
    special = string.punctuation if sisällä_erityiset == "yes" else""
    numerot = string.digits if sisällä_numeroita == "yes" else ""
    salasana = pienet + isot + special + numerot

    tarvittavat_kirjaimet = []
    if sisällä_isot == "yes":
        tarvittavat_kirjaimet.append(random.choice(isot))
    if sisällä_erityiset == "yes":
        tarvittavat_kirjaimet.append(random.choice(special))
    if sisällä_numeroita == "yes":
        tarvittavat_kirjaimet.append(random.choice(numerot))

    jäljellä_olevat = pituus - len(tarvittavat_kirjaimet)
    salasana1 = tarvittavat_kirjaimet

    for _ in range(jäljellä_olevat):
        kirjain = random.choice(salasana)
        salasana1.append(kirjain)

    random.shuffle(salasana1)

    str_salasana1 = "".join(salasana1)
    return str_salasana1

salasana1 = generate_password()
print(salasana1)

generate_password()


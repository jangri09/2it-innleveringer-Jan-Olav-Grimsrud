import hashlib
import secrets
import time
from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError

ph = PasswordHasher(
    time_cost=3,        # antall iterasjoner
    memory_cost=65536,  # minne i KiB (her 64 MiB)
    parallelism=4       # antall tråder
)

def opprettet_bruker ():
    brukernavn = input("Brukernavn: ")
    if not brukernavn:
        print("Brukernavn kan ikke være tomt.")
        return opprettet_bruker()
    passord = input("Passord: ")
    if not passord:
        print("Passord kan ikke være tomt.")
        return opprettet_bruker()

    return brukernavn, passord

def logg_inn ():
    if input_brukernavn.upper() == brukernavn.upper() and input_hashverdi == hashverdi:
        print("Innlogging vellykket!")
    else:
        print("Feil brukernavn eller passord. Innlogging mislyktes.")


hashverdi = ph.hash(passord)

input_hashverdi = ph.hash(passord)

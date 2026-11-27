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

brukernavn = "admin"
passord = "Mars2026"

salt = secrets.token_bytes(16)  # Generer en tilfeldig saltverdi
print(salt)

pretime = time.perf_counter()  # Start tidtaking
hashverdi = ph.hash(passord)
aftertime = time.perf_counter()  # Stopp tidtaking

print(len(hashverdi))  # Skriv ut lengden på hashverdien
print(f"Hashing tok {aftertime - pretime:.6f} sekunder")  # Skriv ut hvor lang tid hashing tok
print(hashverdi)  # Skriv ut hashverdien for passordet

input_brukernavn = input("Brukernavn: ")
input_passord = input("Passord: ")

input_hashverdi = ph.hash(passord)

if input_brukernavn.upper() == brukernavn.upper() and input_hashverdi == hashverdi:
    print("Innlogging vellykket!")
else:
    print("Feil brukernavn eller passord. Innlogging mislyktes.")
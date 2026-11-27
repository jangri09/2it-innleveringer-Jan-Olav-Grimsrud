import hashlib
import secrets

brukernavn = "admin"
passord = "Mars2026"

salt = secrets.token_bytes(16)  # Generer en tilfeldig saltverdi
print(salt)

hashverdi = hashlib.sha256(salt + passord.encode()).hexdigest()

print(hashverdi)  # Skriv ut hashverdien for passordet

input_brukernavn = input("Brukernavn: ")
input_passord = input("Passord: ")

input_hashverdi = hashlib.sha256(salt + input_passord.encode()).hexdigest()

if input_brukernavn.upper() == brukernavn.upper() and input_hashverdi == hashverdi:
    print("Innlogging vellykket!")
else:
    print("Feil brukernavn eller passord. Innlogging mislyktes.")
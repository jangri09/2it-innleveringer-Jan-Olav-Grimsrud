import hashlib
import secrets
import time

brukernavn = "admin"
passord = "Mars2026"

salt = secrets.token_bytes(16)  # Generer en tilfeldig saltverdi
print(salt)

pretime = time.perf_counter()  # Start tidtaking
hashverdi = hashlib.scrypt(passord.encode()).hexdigest()  # Hash passordet med scrypt-algoritmen
aftertime = time.perf_counter()  # Stopp tidtaking

print(len(hashverdi))  # Skriv ut lengden på hashverdien
print(f"Hashing tok {aftertime - pretime:.6f} sekunder")  # Skriv ut hvor lang tid hashing tok
print(hashverdi)  # Skriv ut hashverdien for passordet

input_brukernavn = input("Brukernavn: ")
input_passord = input("Passord: ")

input_hashverdi = hashlib.scrypt(salt + input_passord.encode()).hexdigest()

if input_brukernavn.upper() == brukernavn.upper() and input_hashverdi == hashverdi:
    print("Innlogging vellykket!")
else:
    print("Feil brukernavn eller passord. Innlogging mislyktes.")
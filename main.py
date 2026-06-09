from hashing import generate_hashes
from strength_checker import check_password_strength
from cracker import crack_password

print("===== Password Security Project =====")

password = input("Enter a password: ")

# Generate Hashes
hashes = generate_hashes(password)

print("\nGenerated Hashes:")
for hash_type, hash_value in hashes.items():
    print(f"{hash_type}: {hash_value}")

# Check Password Strength
strength = check_password_strength(password)

print(f"\nPassword Strength: {strength}")

# Password Cracking Demo
print("\n===== Password Cracking Demo =====")

target_hash = hashes["MD5"]

result = crack_password(target_hash, "wordlist.txt")

print(f"Cracked Password Result: {result}")
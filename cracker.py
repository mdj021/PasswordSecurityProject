import hashlib

def crack_password(target_hash, wordlist_file):
    try:
        with open(wordlist_file, "r") as file:
            for word in file:
                word = word.strip()

                hashed_word = hashlib.md5(word.encode()).hexdigest()

                if hashed_word == target_hash:
                    return word

        return "Password Not Found"

    except FileNotFoundError:
        return "Wordlist file not found"
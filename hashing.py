import hashlib

def generate_hashes(password):
    md5_hash = hashlib.md5(password.encode()).hexdigest()
    sha1_hash = hashlib.sha1(password.encode()).hexdigest()
    sha256_hash = hashlib.sha256(password.encode()).hexdigest()

    return {
        "MD5": md5_hash,
        "SHA1": sha1_hash,
        "SHA256": sha256_hash
    }
def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    if n % 2 == 0:
        return False

    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def gcd(a, b):
    while b:
        a, b = b, a % b
    return a


def extended_gcd(a, b):
    if b == 0:
        return a, 1, 0

    g, x1, y1 = extended_gcd(b, a % b)
    return g, y1, x1 - (a // b) * y1


def mod_inverse(e, phi):
    g, x, _ = extended_gcd(e, phi)
    if g != 1:
        raise ValueError("e must be coprime with phi(n)")
    return x % phi


def mod_exp(base, exp, mod):
    result = 1
    base %= mod

    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        base = (base * base) % mod
        exp //= 2

    return result


def choose_public_exponent(phi):
    candidate = 3
    while candidate < phi:
        if gcd(candidate, phi) == 1:
            return candidate
        candidate += 2

    raise ValueError("Could not find a valid public exponent")


def generate_keys(p, q, e=None):
    if not is_prime(p) or not is_prime(q):
        raise ValueError("p and q must both be prime numbers")
    if p == q:
        raise ValueError("p and q must be different prime numbers")

    n = p * q
    phi = (p - 1) * (q - 1)

    if e in (None, 0):
        e = choose_public_exponent(phi)

    if e <= 1 or e >= phi:
        raise ValueError("e must satisfy 1 < e < phi(n)")
    if gcd(e, phi) != 1:
        raise ValueError("e must be coprime with phi(n)")

    d = mod_inverse(e, phi)
    return (e, n), (d, n), phi


def encrypt(message, public_key):
    e, n = public_key
    return mod_exp(message, e, n)


def decrypt(ciphertext, private_key):
    d, n = private_key
    return mod_exp(ciphertext, d, n)


def process(p_raw, q_raw, e_raw, message_raw):
    try:
        p = int(p_raw)
        q = int(q_raw)
        message = int(message_raw)
        e = 0 if e_raw in (None, "") else int(e_raw)
    except (TypeError, ValueError):
        raise ValueError("Enter valid integers for p, q, e, and message")

    public_key, private_key, phi = generate_keys(p, q, e)
    n = public_key[1]

    if message < 0:
        raise ValueError("message must be a non-negative integer")
    if message >= n:
        raise ValueError("message must be smaller than n")

    ciphertext = encrypt(message, public_key)
    decrypted = decrypt(ciphertext, private_key)

    key_generation_steps = [
        f"1. Validate inputs: p={p}, q={q}",
        f"2. Compute modulus: n = p x q = {p} x {q} = {n}",
        f"3. Compute Euler's totient: phi(n) = ({p} - 1) x ({q} - 1) = {phi}",
        f"4. Choose public exponent: e = {public_key[0]}",
        f"5. Compute private exponent: d = e^(-1) mod phi(n) = {private_key[0]}",
        f"6. Public key = ({public_key[0]}, {n}), Private key = ({private_key[0]}, {n})",
    ]

    encryption_steps = [
        f"1. Plain message: m = {message}",
        f"2. Apply RSA encryption: c = m^e mod n = {message}^{public_key[0]} mod {n}",
        f"3. Ciphertext: c = {ciphertext}",
    ]

    decryption_steps = [
        f"1. Ciphertext received: c = {ciphertext}",
        f"2. Apply RSA decryption: m = c^d mod n = {ciphertext}^{private_key[0]} mod {n}",
        f"3. Decrypted message: m = {decrypted}",
    ]

    return {
        "p": p,
        "q": q,
        "n": n,
        "phi": phi,
        "e": public_key[0],
        "d": private_key[0],
        "message": message,
        "cipher": ciphertext,
        "decrypted": decrypted,
        "public_key": {"e": public_key[0], "n": n},
        "private_key": {"d": private_key[0], "n": n},
        "key_generation_steps": key_generation_steps,
        "encryption_steps": encryption_steps,
        "decryption_steps": decryption_steps,
    }

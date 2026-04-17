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


def _prime_factors(n):
    factors = []

    while n % 2 == 0:
        factors.append(2)
        n //= 2

    f = 3
    while f * f <= n:
        while n % f == 0:
            factors.append(f)
            n //= f
        f += 2

    if n > 1:
        factors.append(n)

    return sorted(set(factors))


def mod_exp(base, exponent, modulus):
    result = 1
    base %= modulus

    while exponent > 0:
        if exponent % 2 == 1:
            result = (result * base) % modulus
        base = (base * base) % modulus
        exponent //= 2

    return result


def is_primitive_root(alpha, q):
    phi = q - 1
    factors = _prime_factors(phi)

    for p in factors:
        if mod_exp(alpha, phi // p, q) == 1:
            return False
    return True


def generate_public_keys(q, alpha, xa, xb):
    if not is_prime(q):
        raise ValueError("q must be prime")
    if not (1 < alpha < q):
        raise ValueError("alpha must satisfy 1 < alpha < q")
    if xa <= 0 or xb <= 0:
        raise ValueError("Private keys XA and XB must be positive integers")
    if not is_primitive_root(alpha, q):
        raise ValueError("alpha is not a primitive root modulo q")

    ya = mod_exp(alpha, xa, q)
    yb = mod_exp(alpha, xb, q)
    return ya, yb


def compute_shared_secret(q, xa, xb, ya, yb):
    ka = mod_exp(yb, xa, q)
    kb = mod_exp(ya, xb, q)

    if ka != kb:
        raise ValueError("Shared secret keys do not match")

    return ka, kb


def process(q_raw, alpha_raw, xa_raw, xb_raw):
    try:
        q = int(q_raw)
        alpha = int(alpha_raw)
        xa = int(xa_raw)
        xb = int(xb_raw)
    except (TypeError, ValueError):
        raise ValueError("Enter valid integers for q, alpha, XA, and XB")

    ya, yb = generate_public_keys(q, alpha, xa, xb)
    ka, kb = compute_shared_secret(q, xa, xb, ya, yb)
    phi = q - 1
    factors = _prime_factors(phi)

    validation_steps = [
        f"1. Check q is prime: q = {q}",
        f"2. Compute phi(q) = q - 1 = {phi}",
        f"3. Prime factors of phi(q): {', '.join(str(f) for f in factors)}",
        f"4. Validate primitive root alpha = {alpha}",
    ]

    primitive_root_checks = [
        f"alpha^({phi // factor}) mod q = {alpha}^({phi // factor}) mod {q} = {mod_exp(alpha, phi // factor, q)}"
        for factor in factors
    ]

    key_generation_steps = [
        f"1. Public values: q = {q}, alpha = {alpha}",
        f"2. Private key of A: XA = {xa}",
        f"3. Private key of B: XB = {xb}",
        f"4. Compute YA = alpha^XA mod q = {alpha}^{xa} mod {q} = {ya}",
        f"5. Compute YB = alpha^XB mod q = {alpha}^{xb} mod {q} = {yb}",
    ]

    shared_secret_steps = [
        f"1. A computes KA = YB^XA mod q = {yb}^{xa} mod {q} = {ka}",
        f"2. B computes KB = YA^XB mod q = {ya}^{xb} mod {q} = {kb}",
        f"3. Shared secret key = {ka}",
    ]

    return {
        "q": q,
        "alpha": alpha,
        "xa": xa,
        "xb": xb,
        "ya": ya,
        "yb": yb,
        "ka": ka,
        "kb": kb,
        "shared_secret": ka,
        "phi": phi,
        "factors": factors,
        "validation_steps": validation_steps,
        "primitive_root_checks": primitive_root_checks,
        "key_generation_steps": key_generation_steps,
        "shared_secret_steps": shared_secret_steps,
    }

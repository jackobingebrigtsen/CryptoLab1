# ================= Fermat's Little Theorem =================

# Check if a number is prime
def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


# Modular exponentiation with step tracking
def mod_pow_with_steps(base: int, exp: int, mod: int):
    steps = []
    result = 1
    b = base % mod
    e = exp
    step_num = 1

    steps.append({
        "step": step_num,
        "operation": f"Initialize: result = 1, base = {b}",
        "result": "result = 1"
    })
    step_num += 1

    while e > 0:
        if e % 2 == 1:
            old_result = result
            result = (result * b) % mod
            steps.append({
                "step": step_num,
                "operation": f"exp is odd: result = ({old_result} × {b}) mod {mod}",
                "result": f"result = {result}"
            })
            step_num += 1

        e //= 2

        if e > 0:
            old_base = b
            b = (b * b) % mod
            steps.append({
                "step": step_num,
                "operation": f"Square base: base = ({old_base} × {old_base}) mod {mod}",
                "result": f"base = {b}, exp = {e}"
            })
            step_num += 1

    steps.append({
        "step": step_num,
        "operation": "Final Result",
        "result": f"{base}^{exp} mod {mod} = {result}"
    })

    return result, steps


# Simple modular exponentiation (no steps)
def mod_pow(base: int, exp: int, mod: int) -> int:
    result = 1
    base %= mod
    while exp > 0:
        if exp % 2 == 1:
            result = (result * base) % mod
        exp //= 2
        base = (base * base) % mod
    return result


# ================= MAIN PROGRAM =================

def fermat_little_theorem(a=None, p=None):
    """
    Run Fermat's Little Theorem verification.
    Can be called with parameters (for API) or interactively (for console).
    """
    # If no parameters provided, run interactive mode
    if a is None or p is None:
        try:
            a = int(input("Enter base (a): "))
            p = int(input("Enter prime (p): "))
        except ValueError:
            print("❌ Please enter valid integers.")
            return

    # Validation
    if not is_prime(p):
        print(f"❌ {p} is not a prime number.")
        return

    if a % p == 0:
        print(f"❌ {a} is divisible by {p}. Base must not be divisible by prime.")
        return

    exponent = p - 1

    print("\n--- FORM 1: a^(p-1) ≡ 1 (mod p) ---")
    result, steps = mod_pow_with_steps(a, exponent, p)

    for s in steps:
        print(f"Step {s['step']}:")
        print(f"  Operation: {s['operation']}")
        print(f"  Result   : {s['result']}")
        print()

    if result == 1:
        print("✅ Theorem verified (Form 1)")
    else:
        print("❌ Theorem failed (Form 1)")

    print("\n--- FORM 2: a^p ≡ a (mod p) ---")
    direct_power = mod_pow(a, p, p)
    print(f"{a}^{p} mod {p} = {direct_power}")

    if direct_power == a % p:
        print("✅ Theorem verified (Form 2)")
    else:
        print("❌ Theorem failed (Form 2)")


# Run
if __name__ == "__main__":
    fermat_little_theorem()

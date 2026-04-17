import hmac
from Crypto.Cipher import AES

BLOCK_SIZE = 16
RB = 0x87


def xor_bytes(a, b):
    return bytes(x ^ y for x, y in zip(a, b))


def left_shift_one_bit(block):
    shifted = bytearray(BLOCK_SIZE)
    carry = 0

    for i in range(BLOCK_SIZE - 1, -1, -1):
        byte = block[i]
        shifted[i] = ((byte << 1) & 0xFF) | carry
        carry = 1 if byte & 0x80 else 0

    return bytes(shifted)


def generate_subkeys(key):
    cipher = AES.new(key, AES.MODE_ECB)
    l_block = cipher.encrypt(bytes(BLOCK_SIZE))

    k1 = left_shift_one_bit(l_block)
    if l_block[0] & 0x80:
        k1 = k1[:-1] + bytes([k1[-1] ^ RB])

    k2 = left_shift_one_bit(k1)
    if k1[0] & 0x80:
        k2 = k2[:-1] + bytes([k2[-1] ^ RB])

    return k1, k2


def pad_block(block):
    return block + b"\x80" + (b"\x00" * (BLOCK_SIZE - len(block) - 1))


def parse_key(key_input):
    if not isinstance(key_input, str):
        raise ValueError("Key must be a string")
    if len(key_input) in (16, 24, 32):
        return key_input.encode("utf-8")
    if len(key_input) in (32, 48, 64):
        try:
            return bytes.fromhex(key_input)
        except ValueError as err:
            raise ValueError("Hex key must contain only hexadecimal characters") from err
    raise ValueError("Key must be 16/24/32 text characters or 32/48/64 hex characters")


def compute_cmac(message, key_input):
    if message is None:
        raise ValueError("Message is required")

    key = parse_key(key_input)
    message_bytes = str(message).encode("utf-8")

    cipher = AES.new(key, AES.MODE_ECB)
    k1, k2 = generate_subkeys(key)

    if len(message_bytes) == 0:
        blocks = [b""]
    else:
        blocks = [
            message_bytes[i:i + BLOCK_SIZE]
            for i in range(0, len(message_bytes), BLOCK_SIZE)
        ]

    complete = len(message_bytes) != 0 and len(message_bytes) % BLOCK_SIZE == 0
    last_block = blocks[-1]

    if complete:
        last_block = xor_bytes(last_block, k1)
    else:
        last_block = xor_bytes(pad_block(last_block), k2)

    x_value = bytes(BLOCK_SIZE)
    intermediate = []

    for index, block in enumerate(blocks[:-1], start=1):
        x_value = cipher.encrypt(xor_bytes(x_value, block))
        intermediate.append(f"Block {index}: {x_value.hex().upper()}")

    tag = cipher.encrypt(xor_bytes(x_value, last_block))

    return {
        "message": str(message),
        "message_hex": message_bytes.hex().upper(),
        "key_hex": key.hex().upper(),
        "k1": k1.hex().upper(),
        "k2": k2.hex().upper(),
        "blocks": [block.hex().upper() for block in blocks],
        "complete_block": complete,
        "intermediate": intermediate,
        "tag": tag.hex().upper(),
    }


def verify_cmac(message, key_input, tag_hex):
    if not isinstance(tag_hex, str) or not tag_hex.strip():
        raise ValueError("Tag is required for verification")

    result = compute_cmac(message, key_input)
    try:
        provided = bytes.fromhex(tag_hex.strip())
    except ValueError as err:
        raise ValueError("Tag must be a valid hexadecimal string") from err

    result["provided_tag"] = tag_hex.strip().upper()
    result["verified"] = hmac.compare_digest(bytes.fromhex(result["tag"]), provided)
    return result

import math


_S = [
    7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22, 7, 12, 17, 22,
    5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20, 5, 9, 14, 20,
    4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23, 4, 11, 16, 23,
    6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21, 6, 10, 15, 21
]

_K = [
    int(abs(math.sin(i + 1)) * (2 ** 32)) & 0xFFFFFFFF
    for i in range(64)
]


def _left_rotate(value, shift):
    return ((value << shift) | (value >> (32 - shift))) & 0xFFFFFFFF


def _pad_message(message_bytes):
    original_bit_length = len(message_bytes) * 8

    padded = bytearray(message_bytes)
    padded.append(0x80)

    while (len(padded) * 8) % 512 != 448:
        padded.append(0x00)

    padded += original_bit_length.to_bytes(8, byteorder="little")
    return bytes(padded)


def _chunk_words(chunk):
    return [
        int.from_bytes(chunk[i:i + 4], byteorder="little")
        for i in range(0, 64, 4)
    ]


def md5(message):
    message_bytes = message.encode("utf-8")
    padded = _pad_message(message_bytes)

    a0 = 0x67452301
    b0 = 0xEFCDAB89
    c0 = 0x98BADCFE
    d0 = 0x10325476

    chunk_summaries = []

    for chunk_index in range(0, len(padded), 64):
        chunk = padded[chunk_index:chunk_index + 64]
        words = _chunk_words(chunk)

        a, b, c, d = a0, b0, c0, d0

        for round_index in range(64):
            if round_index <= 15:
                f = (b & c) | (~b & d)
                g = round_index
            elif round_index <= 31:
                f = (d & b) | (~d & c)
                g = (5 * round_index + 1) % 16
            elif round_index <= 47:
                f = b ^ c ^ d
                g = (3 * round_index + 5) % 16
            else:
                f = c ^ (b | ~d)
                g = (7 * round_index) % 16

            f &= 0xFFFFFFFF

            temp = d
            d = c
            c = b

            temp_sum = (a + f + _K[round_index] + words[g]) & 0xFFFFFFFF
            b = (b + _left_rotate(temp_sum, _S[round_index])) & 0xFFFFFFFF
            a = temp

        a0 = (a0 + a) & 0xFFFFFFFF
        b0 = (b0 + b) & 0xFFFFFFFF
        c0 = (c0 + c) & 0xFFFFFFFF
        d0 = (d0 + d) & 0xFFFFFFFF

        chunk_summaries.append(
            f"Chunk {chunk_index // 64 + 1}: "
            f"A={a0:08x}, B={b0:08x}, C={c0:08x}, D={d0:08x}"
        )

    digest = (
        a0.to_bytes(4, "little") +
        b0.to_bytes(4, "little") +
        c0.to_bytes(4, "little") +
        d0.to_bytes(4, "little")
    )

    return digest.hex(), padded, chunk_summaries


def process(message):
    if message is None:
        raise ValueError("Message is required")

    message = str(message)
    digest, padded, chunk_summaries = md5(message)
    message_bytes = message.encode("utf-8")

    steps = [
        f"1. Convert message to UTF-8 bytes: {message_bytes.hex().upper() or '(empty)'}",
        f"2. Original length in bits: {len(message_bytes) * 8}",
        f"3. Padded message length in bits: {len(padded) * 8}",
        f"4. Number of 512-bit chunks: {len(padded) // 64}",
        f"5. Final MD5 digest: {digest}",
    ]

    return {
        "message": message,
        "message_hex": message_bytes.hex().upper(),
        "padded_hex": padded.hex().upper(),
        "digest": digest,
        "chunk_summaries": chunk_summaries,
        "steps": steps,
    }

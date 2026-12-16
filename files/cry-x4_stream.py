# Cipher aliran "gred tentera" Gempita
M = 2**31 - 1          # awam; a, c dan benih (seed) adalah rahsia

def keystream(seed, a, c, n):
    out, s = [], seed
    while len(out) < n:
        s = (a * s + c) % M
        out += list(s.to_bytes(4, "big"))
    return bytes(out[:n])

# ciphertext = teks asal XOR keystream. Setiap penghantaran bermula dengan header "TOP SECRET: "
CIPHERTEXT = bytes.fromhex("43f97bd641ccd80558e98d9823843306351b16b4018aad667c2ede654e75a00274e8925b549a8f2e65b5db8079d0178634fe7c4804fe84f76171ad19")

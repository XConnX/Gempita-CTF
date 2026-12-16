# VM mudah: setiap aksara input diproses, dibandingkan dengan TARGET.
TARGET = [255,6,111,125,21,118,10,229,217,252,91,4,119,118,122,103,110,57,75,189,124,144,119,185,114,55,110,184,6,22,185,97,181,58,140,181,6,145,96]
def transform(ch, i):
    acc = ord(ch)
    acc = (acc * 3) & 0xff      # MUL 3
    acc = acc ^ 0x2A           # XOR 0x2A
    acc = (acc + (i % 5)) & 0xff  # ADD (i mod 5)
    return acc
def check(g):
    if len(g)!=len(TARGET): return False
    return all(transform(c,i)==TARGET[i] for i,c in enumerate(g))
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

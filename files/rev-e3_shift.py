SECRET = 'HfnqjubDUG|n2ov6`1o4`45di`cz84`::d2~'
def check(g): return ''.join(chr(ord(c)+1) for c in g) == SECRET
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

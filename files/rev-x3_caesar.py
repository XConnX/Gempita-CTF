S='Nltwp{hJ[M\x82j;:<;yfpuzpklfw\x80>o7uf>>>?\x84'
def check(g): return "".join(chr((ord(c)+7)%256) for c in g)==S
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

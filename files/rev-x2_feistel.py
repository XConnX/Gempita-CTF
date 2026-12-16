TARGET=[246, 180, 166, 158, 162, 138, 182, 236, 192, 230, 115, 252, 127, 2, 162, 123, 248, 117, 121, 150, 158, 142, 234, 232, 226, 216, 226, 119, 142, 107, 230, 109, 222, 121, 113, 212, 200, 111, 63]
def enc(x,i):
 v=(x+i)&0xff; v^=0x3C; v=((v<<1)|(v>>7))&0xff; return v
def check(g): return [enc(ord(c),i) for i,c in enumerate(g)]==TARGET
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

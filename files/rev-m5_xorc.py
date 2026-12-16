KEY="GEMPITA"
TARGET=[0, 32, 32, 32, 32, 32, 32, 4, 17, 11, 43, 49, 100, 51, 24, 50, 124, 103, 33, 11, 42, 116, 60, 18, 101, 126, 38, 112, 41, 34, 18, 51, 22, 103, 35, 34, 39, 48]
def check(g): return [ord(c)^ord(KEY[i%len(KEY)]) for i,c in enumerate(g)]==TARGET
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

TARGET=[142, 202, 218, 224, 210, 232, 194, 134, 168, 140, 246, 218, 234, 216, 232, 210, 224, 216, 242, 190, 196, 242, 190, 110, 238, 96, 190, 198, 98, 224, 208, 102, 228, 190, 194, 100, 104, 196, 250]
def check(g): return [ord(c)*2 for c in g]==TARGET
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

parts = [None]*10
    parts[0] = 'Gemp'
    parts[1] = 'itaC'
    parts[2] = 'TF{4'
    parts[3] = '553m'
    parts[4] = 'bl3d'
    parts[5] = '_fr0'
    parts[6] = 'm_ch'
    parts[7] = 'unk5'
    parts[8] = '_720'
    parts[9] = '9}'
# dibina dalam urutan songsang kemudian disusun semula
flag = ''.join(parts[i] for i in [0, 1, 2, 3, 4, 5, 6, 7, 8, 9])
def check(g): return g == flag
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

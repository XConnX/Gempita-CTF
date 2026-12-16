#!/usr/bin/env python3
SECRET = "}edef_rekcehc_gn1r75_3h7_35r3v3r{FTCatipmeG"
def check(g): return g[::-1] == SECRET
print("ACCESS GRANTED" if check(input("Flag: ").strip()) else "ACCESS DENIED")

n = 0
for a in range(1, 51):
    for b in range(a + 1, 51):
        for c in range(b + 1, 51):
            if a * a + b * b == c * c:
                print("%2d" % a, "%2d" % b, "%2d" % c, sep=",", end="\t")
                n += 1
                if n % 6 == 0:
                    print()

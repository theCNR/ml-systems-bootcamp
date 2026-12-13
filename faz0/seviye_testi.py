from collections import Counter
from itertools import islice

# 1) Sıralama: nota göre azalan, eşitlikte isme göre artan
ogrenciler = [("Ali", 85), ("Ayşe", 92), ("Can", 85), ("Deniz", 70)]
print(sorted(ogrenciler, key=lambda x: (-x[1], x[0])))

# 2) En sık geçen 3 kelime
metin = "python java python c java python c++ java"
print(Counter(metin.split()).most_common(3))

# 3) Sonsuz Fibonacci generator
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b

print(list(islice(fibonacci(), 10)))

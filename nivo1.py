# Napisati funkciju calculate_sum(n) koja računa sumu od 0 do broja n (uključujući i n).
# Zatim, napraviti wrapper funkciju koja proširuje funkcionalnost originalne funkcije tako što štampa
# koliko je bilo potrebno da se originalna funkcija izvrši.

import time

def calculate_sum(n):
    return sum(range(n + 1))

def timer_wrapper(func):
    def wrapper(n):
        start = time.time()
        result = func(n)
        end = time.time()
        print(f"Vreme izvršavanja: {end - start:.6f} sekundi")
        return result
    return wrapper

@timer_wrapper
def calculate_sum_timed(n):
    return calculate_sum(n)
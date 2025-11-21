# Q2(b) - Python optimized version (memory friendly)

quantity = [10, 5, 3, 20]
price = [50, 200, 100, 20]

total = [q * p for q, p in zip(quantity, price)]

filtered = [t for t in total if t > 500]

print(filtered)

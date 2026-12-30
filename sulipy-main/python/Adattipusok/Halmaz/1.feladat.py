halmaz_a = set()
halmaz_b = set()

for x in range(11):
    halmaz_a.add(2 * x + 3)
    halmaz_b.add(3 * x + 1)

print("Első halmaz (y = 2x + 3):", sorted(halmaz_a))
print("Második halmaz (y = 3x + 1):", sorted(halmaz_b))
print("Metszet:", sorted(halmaz_a & halmaz_b))
print("Unió:", sorted(halmaz_a | halmaz_b))
print("Különbség (első - második):", sorted(halmaz_a - halmaz_b))
print("Különbség (második - első):", sorted(halmaz_b - halmaz_a))

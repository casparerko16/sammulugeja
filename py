file = open("sammud.txt", "r")
sammud = []
for line in file:
    line = line.strip()
    if line != "":  
        sammud.append(int(line))
file.close()

kokku = 0
for samm in sammud:
    kokku += samm
print("Kogu nädala sammude arv:", kokku)

keskmine = kokku / len(sammud)
print("Päeva keskmine sammude arv:", round(keskmine, 2))

max_sammud = sammud[0]
min_sammud = sammud[0]
max_paev = 1
min_paev = 1

for i in range(len(sammud)):
    if sammud[i] > max_sammud:
        max_sammud = sammud[i]
        max_paev = i + 1
    if sammud[i] < min_sammud:
        min_sammud = sammud[i]
        min_paev = i + 1

print("Kõige rohkem samme oli päeval", max_paev, ":", max_sammud)
print("Kõige vähem samme oli päeval", min_paev, ":", min_sammud)

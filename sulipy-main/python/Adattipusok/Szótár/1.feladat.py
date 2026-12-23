nev = input("Mi a kutya neve? ")
eletkor = int(input("Hány éves a kutya? "))
fajta = input("Milyen fajtájú? ")
valasz = input("Van érvényes veszettség elleni oltása? (igen/nem) ")

kutya = {"név": nev, "életkor": eletkor, "fajta": fajta,
         "oltott": valasz.strip().lower() == "igen"}

print(kutya)

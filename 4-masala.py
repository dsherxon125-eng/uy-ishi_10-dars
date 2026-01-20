import os
os.system("cls")


def bank_depozit(depozit, foiz, yil):
    yakuniy_summa = depozit * (1 + (foiz / 100) * yil)
    return int(yakuniy_summa)

natija = bank_depozit(10000, 24, 3)

print(natija)

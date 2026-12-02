import math
# Wykonał Konrad Greszta 75040
# 1
def kwadrat(x):
    return x * x

liczba = float(input("Podaj liczbę do podniesienia do kwadratu: "))
print("Kwadrat liczby:", kwadrat(liczba))


# 2
def odwroc(napis):
    return napis[::-1]

print("\nOdwrócony napis:", odwroc("Python"))


# 3
def powitanie(imie="Użytkowniku", jezyk="polski"):
    if jezyk == "polski":
        print(f"Cześć, {imie}.")
    elif jezyk == "angielski":
        print(f"Hello, {imie}.")
    elif jezyk == "niemiecki":
        print(f"Guten Morgen, {imie}.")
    else:
        print(f"Witaj, {imie}.")

print()
powitanie()
powitanie("Anna")
powitanie("John", "angielski")
powitanie("Hans", "niemiecki")
powitanie("Carlos", "hiszpański")


# 4
def srednia(lista):
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)

liczby = [4, 5, 3, 4, 5]
print("\nŚrednia:", srednia(liczby))


# 5
def oblicz_bmi(waga, wzrost):
    bmi = waga / (wzrost ** 2)

    if bmi < 18.5:
        opis = "niedowaga"
    elif bmi < 25:
        opis = "pożądana masa ciała"
    elif bmi < 30:
        opis = "nadwaga"
    elif bmi < 35:
        opis = "otyłość I stopnia"
    elif bmi < 40:
        opis = "otyłość II stopnia"
    else:
        opis = "otyłość III stopnia"

    print(f"\nTwoje BMI: {round(bmi, 2)} ({opis})")
    return bmi

oblicz_bmi(75, 1.80)


# 6
def pole_trojkata():
    print("\n--- Pole trójkąta ---")
    try:
        a = float(input("Podaj bok a: "))
        b = float(input("Podaj bok b: "))
        c = float(input("Podaj bok c: "))

        if a <= 0 or b <= 0 or c <= 0:
            print("Boki muszą być dodatnie!")
            return
        if a + b <= c or a + c <= b or b + c <= a:
            print("Z tych boków nie da się zbudować trójkąta!")
            return

        s = (a + b + c) / 2
        pole = math.sqrt(s * (s - a) * (s - b) * (s - c))
        print("Pole trójkąta wynosi:", round(pole, 2))
    except ValueError:
        print("Błąd: podano niepoprawną liczbę!")

pole_trojkata()


# 7
def potega(a, n):
    if n == 0:
        return 1
    return a * potega(a, n - 1)

print("\n--- Potęgowanie ---")
a = int(input("Podaj podstawę a: "))
n = int(input("Podaj wykładnik n (nieujemny): "))
print("Wynik:", potega(a, n))


# 8
#  A
def wyswietl(*args):
    for element in args:
        print(element)

print("\nArgumenty z *args:")
wyswietl(10, 20, 30, "test")

#  B
def maksimum(*args):
    if len(args) == 0:
        return None
    return max(args)

print("Maksimum:", maksimum(3, 15, 7, 2, 9))


# 9
def fib(n):
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib(n - 1) + fib(n - 2)

print("\n6. wyraz ciągu Fibonacciego:", fib(6))




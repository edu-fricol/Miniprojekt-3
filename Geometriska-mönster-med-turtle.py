"""
Projekt 3: Geometriska mönster med Turtle
Ett menybaserat program som ritar geometriska figurer med Turtle-grafik.
Funktioner som ska implementeras:
- rita_kvadrat(t, sida, farg)
- rita_triangel(t, sida, farg)
- rita_cirkel(t, radie, farg)
- rita_blomma(t, kronblad, sida, farg)
- huvudprogram() med meny
"""

import turtle

# === FIGURER ===

def rita_kvadrat(t, sida, farg):
    t.pencolor(farg)
    for _ in range(4):
        t.forward(sida)
        t.left(90)



def rita_triangel(t, sida, farg):
    t.pencolor(farg)
    for _ in range(3):
        t.forward(sida)
        t.left(120)



def rita_cirkel(t, radie, farg):
    t.pencolor(farg)
    t.circle(radie)


def rita_blomma(t, kronblad, sida, farg):
    vinkel = 360 / kronblad
    for _ in range(kronblad):
        rita_kvadrat(t, sida, farg)
        t.left(vinkel)

def rita_stjarna(t, sida, farg):
    t.pencolor(farg)
    for _ in range(5):
        t.forward(sida)
        t.right(144)



# === HUVUDPROGRAM ===

def huvudprogram():  
    t = turtle.Turtle()
    t.speed(5)
    t.shape("turtle")

    while True:
        print("\n--- TURTLE MÖNSTER ---")
        print("1. Rita kvadrat")
        print("2. Rita triangel")
        print("3. Rita cirkel")
        print("4. Rita blomma")
        print("5. Rita stjärna")
        print("6. Avsluta")

        val = input("Välj: ")

        if val == "1":
            sida = int(input("Sida: "))
            farg = input("Färg: ").strip()
            rita_kvadrat(t, sida, farg)

        elif val == "2":
            sida = int(input("Sida: "))
            farg = input("Färg: ").strip()
            rita_triangel(t, sida, farg)

        elif val == "3":
            radie = int(input("Radie: "))
            farg = input("Färg: ").strip()
            rita_cirkel(t, radie, farg)

        elif val == "4":
            kronblad = int(input("Antal kronblad: "))
            sida = int(input("Sida: "))
            farg = input("Färg: ").strip()
            rita_blomma(t, kronblad, sida, farg)

        elif val == "5":
           sida = int(input("Sida: "))
           farg = input("Färg: ").strip()
           rita_stjarna(t, sida, farg)
           break

        elif val == "6":
            print("Avslutar...")
            turtle.done()
            break

        else:
            print("Ogiltigt val, försök igen.")



# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()
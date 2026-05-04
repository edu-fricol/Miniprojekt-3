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
import random
import time
farger = ["red", "blue", "green", "yellow", "purple", "orange", "pink"]

# === FIGURER ===

def rita_kvadrat(t, sida, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    if fyllnad:
        t.begin_fill()

    for _ in range(4):
        t.forward(sida)
        t.left(90)

    if fyllnad:
        t.end_fill()


def rita_triangel(t, sida, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    if fyllnad:
        t.begin_fill()

    for _ in range(3):
        t.forward(sida)
        t.left(120)

    if fyllnad:
        t.end_fill()


def rita_cirkel(t, radie, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    if fyllnad:
        t.begin_fill()

    t.circle(radie)

    if fyllnad:
        t.end_fill()


def rita_blomma(t, kronblad, sida, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    vinkel = 360 / kronblad
    for _ in range(kronblad):
        rita_kvadrat(t, sida, farg, fyllnad)
        t.left(vinkel)


def rita_stjarna(t, sida, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    if fyllnad:
        t.begin_fill()

    for _ in range(5):
        t.forward(sida)
        t.right(144)

    if fyllnad:
        t.end_fill()


def rita_polygon(t, sidor, langd, farg, fyllnad):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    vinkel = 360 / sidor

    if fyllnad:
        t.begin_fill()

    for _ in range(sidor):
        t.forward(langd)
        t.left(vinkel)

    if fyllnad:
        t.end_fill()


def rita_animerad_blomma(t, kronblad, sida, farg):
    if farg == "slump":
        farg = random.choice(farger)

    t.pencolor(farg)
    t.fillcolor(farg)

    vinkel = 360 / kronblad

    for _ in range(kronblad):
        # Rita ett kronblad (kvadrat)
        t.begin_fill()
        for _ in range(4):
            t.forward(sida)
            t.left(90)

        t.end_fill()

        t.penup()
        t.forward(sida)
        t.pendown()

        t.left(vinkel)

        t.penup()
        t.backward(sida)
        t.pendown()

        time.sleep(0.1)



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
        print("6. Rita polygon")
        print("7. Animerad blomma")
        print("8. Rensa skärmen")
        print("9. Avsluta")

        val = input("Välj: ")

        if val in ["1", "2", "3", "4", "5", "6"]:
            fyll = input("Fylld figur? (ja/nej): ").lower() == "ja"

        if val == "1":
            sida = int(input("Sida: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_kvadrat(t, sida, farg, fyll)

        elif val == "2":
            sida = int(input("Sida: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_triangel(t, sida, farg, fyll)

        elif val == "3":
            radie = int(input("Radie: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_cirkel(t, radie, farg, fyll)

        elif val == "4":
            kronblad = int(input("Antal kronblad: "))
            sida = int(input("Sida: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_blomma(t, kronblad, sida, farg, fyll)

        elif val == "5":
            sida = int(input("Sida: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_stjarna(t, sida, farg, fyll)

        elif val == "6":
            sidor = int(input("Antal sidor: "))
            langd = int(input("Längd: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_polygon(t, sidor, langd, farg, fyll)

        elif val == "7":
            kronblad = int(input("Antal kronblad: "))
            sida = int(input("Sida: "))
            farg = input("Färg (eller 'slump'): ").strip()
            rita_animerad_blomma(t, kronblad, sida, farg)

        elif val == "8":
            print("Rensar skärmen...")
            t.clear()
            t.home()

        elif val == "9":
            print("Avslutar...")
            turtle.done()
            break

        else:
            print("Ogiltigt val, försök igen.")


# Starta programmet om filen körs direkt
if __name__ == "__main__":
    huvudprogram()
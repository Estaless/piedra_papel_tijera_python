
nombre1 = input("Cual es tu nombre jugador1?: ")
nombre2 = input("Cual es tu nombre jugador2?: ")


victorias1 = 0
victorias2 = 0


while victorias1 < 2 and victorias2 <2:
    print(f"Marcador: {nombre1} {victorias1} - Marcador: {nombre2} {victorias2}")

    Jugador1 = input(f"Hola {nombre1}, ¿elijes piedra, papel o tijera?: ").strip().lower()
    Jugador2 = input(f"Hola {nombre2}, ¿elijes piedra, papel o tijera?: ").strip().lower()

    condicion1 = Jugador1 == "piedra" and Jugador2 == "tijera"
    condicion2 = Jugador1 == "papel" and Jugador2 == "piedra"
    condicion3 = Jugador1 == "tijera" and Jugador2 == "papel"



    if Jugador1 == Jugador2:
        print("Esto fue un empate!!!")
    elif condicion1 or condicion2 or condicion3:
        print("Ha ganado.....", nombre1)
        victorias1 += 1
    else:
        print("Ha ganado.....", nombre2)
        victorias2 += 1


if victorias1 == 2:
    print(f"\n¡{nombre1} HA GANADO EL JUEGO!")
else:
    print(f"\n¡{nombre2} HA GANADO EL JUEGO!")
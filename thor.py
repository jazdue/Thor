import time
import sys

def animar_texto(texto, velocidad=0.05):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(velocidad)
    print()

def martillo_thor():
    martillo = [
        "      _______________      ",
        "     |_______________|     ",
        "     |       |       |     ",
        "     |       |       |     ",
        "     |_______|_______|     ",
        "            | |           ",
        "            | |           ",
        "            | |           ",
        "            | |           ",
        "            |_|           "
    ]

    print("\033[96m") 
    animar_texto("⚡ INICIANDO PROTOCOLO DE ASGARD... ⚡")
    print("\033[0m")

    nombre = input("Dime tu nombre, mortal: ")

    print("\nEvaluando si eres digno...")
    time.sleep(1.5)


    if "Yassin" in nombre.capitalize() or "digno" in nombre.lower(): 
        print("\033[93m") 
        for linea in martillo:
            print(linea)
            time.sleep(0.1)
        
        print("\n¡EL MARTILLO TE HA ELEGIDO!")
        print("================================")
        animar_texto("Eres el dueño de mi trueno y de mi corazón.")
        animar_texto("Te amo más que Thor a su martillo (y eso es mucho).")
        print("================================")
        print("\033[0m")
    else:
        print("\n❌ Lo siento, solo el dueño de mi corazón puede levantar este martillo.")

if __name__ == "__main__":
    martillo_thor()
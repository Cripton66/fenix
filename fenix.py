import random
import string
import time 
from colorama import Fore, Back, Style
import os

amarillo = Fore.YELLOW
azul = Fore.BLUE
celeste = Fore.CYAN
rojo = Fore.RED
verde = Fore.GREEN
blanco = Fore.WHITE
rosado = Fore.MAGENTA
fin = Fore.RESET
os.system("clear")
time.sleep(1.5)
print("\n")
def menu():

    print(amarillo+"\t░██████████                      ░██",fin)           
    print(amarillo+"\t░██                                            ",fin)
    print(amarillo+"\t░██         ░███████  ░████████  ░██░██    ░██ ",fin)
    print(amarillo+"\t░█████████ ░██    ░██ ░██    ░██ ░██ ░██  ░██  ",fin)
    print(amarillo+"\t░██        ░█████████ ░██    ░██ ░██  ░█████   ",fin)
    print(amarillo+"\t░██        ░██        ░██    ░██ ░██ ░██  ░██  ",fin)
    print(amarillo+"\t░██         ░███████  ░██    ░██ ░██░██    ░██ \n",fin)
    print(rojo+"Programador :"+fin,blanco+"Cripton666"+fin)
    print(rojo+"Tipo de programa :"+fin,blanco+"Generador de contraseñas"+fin)                                           
                                               
menu()                                               

def pedir_datos_usuario():
    print("\n")
    nombre1 = input(rosado+"Ingresa tu primer nombre: "+fin).strip()
    nombre2 = input(rosado+"Ingresa tu segundo nombre: "+fin).strip()
    nombre3 = input(rosado+"Ingresa tu tercer nombre: "+fin).strip()
    nombre4 = input(rosado+"Ingresa tu cuarto nombre: "+fin).strip()
    numero = input(rosado+"Ingresa un número (ej: año de nacimiento 1990 o edad 19): "+fin).strip()
    mascota1 = input(rosado+"Ingresa el nombre de tu primera mascota: "+fin).strip()
    mascota2 = input(rosado+"Ingresa el nombre de tu segunda mascota: "+fin).strip()
    return [nombre1, nombre2, nombre3, nombre4, numero, mascota1, mascota2]
def pedir_configuracion():
    archivo = input("Ingresa el nombre del archivo para guardar las contraseñas (ej: contrasenas.txt): ").strip()
    if not archivo.endswith((".txt", ".list")):
        archivo += ".txt"
    
    # --- pedir mínimo ---
    while True:
        try:
            longitud_min = int(input("Ingresa la longitud mínima de la contraseña: "))
            if longitud_min < 4:
                print("Debe ser al menos 4 caracteres.")
                continue
            break
        except ValueError:
            print("Ingresa un número válido.")
    
    # --- pedir máximo ---
    while True:
        try:
            longitud_max = int(input("Ingresa la longitud máxima de la contraseña: "))
            if longitud_max < longitud_min:
                print(f"Debe ser mayor o igual al mínimo ({longitud_min}).")
                continue
            break
        except ValueError:
            print("Ingresa un número válido.")
    
    # --- cantidad ---
    while True:
        try:
            cantidad = int(input("¿Cuántas contraseñas quieres generar? (mínimo 1000): "))
            if cantidad < 1000:
                print("Debe ser al menos 1000 contraseñas.")
                continue
            break
        except ValueError:
            print("Ingresa un número válido.")
    
    simbolos = input("¿Quieres agregar símbolos al final de la contraseña? (s/n): ").strip().lower() == 's'
    
    return archivo, longitud_min, longitud_max, cantidad, simbolos

def generar_contrasena(nombre, numero, longitud, agregar_simbolos):
    # Decide si la primera letra es mayúscula o minúscula
    if random.choice([True, False]):
        nombre_final = nombre.capitalize()
    else:
        nombre_final = nombre.lower()
    
    # Generar base de contraseña
    base = nombre_final + numero
    
    # Ajustar longitud
    if len(base) < longitud:
        faltan = longitud - len(base)
        base += ''.join(random.choices(string.digits, k=faltan))
    else:
        base = base[:longitud]
    
    # Agregar símbolo opcional
    if agregar_simbolos:
        base += random.choice(string.punctuation)
    
    return base

def generar_contrasenas(datos, longitud_min, longitud_max, cantidad, agregar_simbolos):
    contrasenas = []
    nombres = datos[:4]       # nombre1 a nombre4
    numeros = [datos[4]]      # número principal
    mascotas = datos[5:7]     # mascota1 y mascota2
    
    for _ in range(cantidad):
        nombre_elegido = random.choice(nombres + mascotas)
        numero_elegido = random.choice(numeros)
        longitud = random.randint(longitud_min, longitud_max)  # longitud aleatoria en el rango
        contrasena = generar_contrasena(nombre_elegido, numero_elegido, longitud, agregar_simbolos)
        contrasenas.append(contrasena)
    
    return contrasenas

def guardar_contrasenas(contrasenas, archivo):
    with open(archivo, "w") as f:
        for c in contrasenas:
            f.write(c + "\n")
    print(f"{len(contrasenas)} contraseñas guardadas en '{archivo}'.")

# --- Programa principal ---
if __name__ == "__main__":
    datos_usuario = pedir_datos_usuario()
    archivo, longitud_min, longitud_max, cantidad, agregar_simbolos = pedir_configuracion()
    contrasenas = generar_contrasenas(datos_usuario, longitud_min, longitud_max, cantidad, agregar_simbolos)
    
    # Mostrar un preview
    print("\nEjemplo de 10 contraseñas generadas:")
    for c in contrasenas[:10]:
        print(c)
    
    guardar_contrasenas(contrasenas, archivo)

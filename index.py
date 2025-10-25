#Crear una ruleta para ofrecer recompensas aleatorias y que por acumulación se ofrezca una recompensa mayor
import random
import os
#Registro de puntos
archivo_puntos='puntos.txt'
#Recompensas pequeñas
recompensas_pequeñas=['escuchar una canción','responder el mensaje de algun amigo','comer un snack','salir a caminar un rato']
#Recompensas Grandes
super_recompensas=['ver un capitulo de alguna serie favorita', 'ver una pelicula','jugar 10 minutos futból','Hecer Dorilocos']

#Lee puntos guardados
def cargar_puntos():
    if os.path.exists(archivo_puntos):
        with open(archivo_puntos, 'r') as archivo:
            return int (archivo.read())
    else:
        return 0
#Funcion para guardar puntos
def guardar_puntos(puntos):
    with open (archivo_puntos, 'w') as archivo:
        archivo.write(str(puntos))
#Funcion principal
def agregar_puntos():
    puntos=cargar_puntos()
    puntos+=10
    print(f"Has ganado +10 PUNTOS 🎯\nTotal: {puntos}")
    
    # ✅ Mensaje motivador aparte
    print("Tú tienes!! \nFelicidades, sigue así")
    print(f"Has ganado +10 PUNTOS 🎯\n Total: {puntos} ")

    if puntos>=100:
        recompensa=random.choice(super_recompensas)
        print(f"\n🏆 ¡Felicidades! Alcanzaste 100 puntos.")
        print(f"🎁 Tu recompensa grande es: {recompensa}")
        puntos = 0  # se reinicia el contador
    else:
        recompensa=random.choice(recompensas_pequeñas)
        print(f"🎉 Recompensa pequeña: {recompensa}")
    guardar_puntos(puntos)
if __name__ == "__main__":
    agregar_puntos()
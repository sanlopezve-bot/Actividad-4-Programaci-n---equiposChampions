import numpy as np
import matplotlib.pyplot as plt

#equipos = np.loadtxt("equiposChampions.csv")
nombre_equipos= np.loadtxt( "equiposChampions.csv", dtype=str, delimiter=",", skiprows=1, usecols=(0))
pais_equipos=np.loadtxt( "equiposChampions.csv", dtype=str, delimiter=",", skiprows=1, usecols=(1))
partidos_ganados = np.loadtxt( "equiposChampions.csv", dtype=int, delimiter=",", skiprows=1, usecols=(2))
partidos_empatados = np.loadtxt( "equiposChampions.csv", dtype=int, delimiter=",", skiprows=1, usecols=(3))
partidos_perdidos = np.loadtxt( "equiposChampions.csv", dtype=int, delimiter=",", skiprows=1, usecols=(4))
goles_a_favor = np.loadtxt( "equiposChampions.csv", dtype=int, delimiter=",", skiprows=1, usecols=(5))
goles_en_contra = np.loadtxt( "equiposChampions.csv", dtype=int, delimiter=",", skiprows=1, usecols=(6))

#Almacenamiento en nuevos vectores .np con valores modificados
puntos_partidos_ganados = partidos_ganados*3
puntos_partidos_empatados = partidos_empatados*1
puntos_partidos_perdidos = partidos_perdidos*0

total_puntos=puntos_partidos_ganados+puntos_partidos_empatados+puntos_partidos_perdidos #Sumatoria puntos por equipo
diferencia_goles=goles_a_favor-goles_en_contra #Diferencia entre los goles a favor y los goles en contra

#cabecera escribiendo cada titulo y luego unirlo con ','
columnas = ["Equipos","Pais", "Partidos ganados","Partidos empatados","Partidos perdidos", 
            "Total puntos", "Goles a favor", "Goles en contra", "Diferencia goles"]
encabezado=",".join(columnas)
#Guardar (generar) un archivo .csv
np.savetxt(
    "tabla_posiciones.csv",
    np.column_stack((nombre_equipos,pais_equipos,
                     partidos_ganados,partidos_empatados,partidos_perdidos,
                     total_puntos,goles_a_favor,goles_en_contra,diferencia_goles)),
    header=encabezado, #llama a la cabecera generada anteriormente
    comments="", #elimina el comentario generado de forma predeterminada '#'
    delimiter=",",
    fmt="%s" #convierte a string todos los valores
)

#Obtención de datos (x,y) desde la nueva tabla generada para realizar la gráfica
equipos=np.loadtxt("tabla_posiciones.csv", dtype=str, delimiter=",", skiprows=1, usecols=(0))
puntos_obtenidos=np.loadtxt("tabla_posiciones.csv", dtype=int, delimiter=",", skiprows=1, usecols=(5))

#Generación de la gráfica
plt.bar(equipos,puntos_obtenidos, width=0.5, color="red") #datos en 'x' y 'y', además, se agrega un espaciado entre barras
plt.xticks(rotation=90, ha="right") #rotación de las etiquetas del eje x 45 a la derecha
plt.title("Puntos por equipo") #titulo de la gráfica
plt.xlabel("EQUIPOS") #Titulo en eje x
plt.ylabel("PUNTOS") #Titulo en eje y


#Guardar la gráfica en formato .png
plt.savefig("gráfica.png", dpi=300, bbox_inches="tight")
plt.show() #visualización de la gráfica
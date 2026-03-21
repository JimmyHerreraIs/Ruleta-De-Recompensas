# 🎯 Sistema de Recompensas por Puntos

Aplicación en Python que permite acumular puntos y obtener recompensas aleatorias según el progreso del usuario, basado en un Refuerzo Intermitente

---

## 🚀 Descripción

Este programa simula un sistema de motivación personal donde el usuario gana puntos al ejecutar el programa.
Dependiendo de la cantidad acumulada, se otorgan recompensas pequeñas o una recompensa mayor al alcanzar un objetivo.

---

## ⚙️ Funcionamiento

* Cada ejecución del programa suma **+10 puntos**
* Los puntos se guardan en un archivo (`puntos.txt`)
* Si el usuario tiene menos de 100 puntos:

  * Recibe una **recompensa pequeña aleatoria**
* Si alcanza o supera los 100 puntos:

  * Recibe una **recompensa grande aleatoria**
  * El contador se reinicia a 0

---

## 🛠️ Tecnologías

* Python 3
* Módulos estándar:

  * `random` → selección aleatoria de recompensas
  * `os` → verificación de existencia de archivo

---

## 📌 Ejemplo de salida

```
Has ganado +10 PUNTOS
Total: 90

Tú tienes!!
Felicidades, sigue así

🎉 Recompensa pequeña: escuchar una canción
```

## 🧠 Conceptos aplicados

* Lectura y escritura de archivos
* Persistencia de datos simple
* Lógica condicional
* Uso de listas y selección aleatoria
* Modularización básica

---

## ⚠️ Consideraciones

* Si el archivo `puntos.txt` no existe, se crea automáticamente
* Los puntos se almacenan como texto plano
* El sistema reinicia los puntos al alcanzar la meta

---

## 🚀 Futuras mejoras

* Interfaz gráfica (GUI)
* Configuración de puntos personalizados
* Historial de recompensas
* Sistema de niveles
* Integración con base de datos

---

## 👨‍💻 Autor
Jimmy Herrera

Jimmy Herrera

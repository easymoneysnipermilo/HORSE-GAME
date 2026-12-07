# HORSE-GAME

Juego de un caballo que corre y salta cactus, parecido al dinosaurio de Chrome.
Hecho en Python con pygame.

## Cómo jugar

1. Instala pygame:

   ```
   pip install pygame
   ```

2. Ejecuta el juego:

   ```
   python main.py
   ```

## Controles

Menú:
- Flechas arriba/abajo (o W/S) y Enter para elegir, o usar el mouse
- EMPEZAR inicia el juego y SALIR cierra el programa

Juego:
- W, espacio o flecha arriba: saltar
- Flecha abajo: agacharse
- Esc: volver al menú

Cada cierto número de puntos se hace de noche y salen estrellas.

## Introducción

La primera vez que abres el juego se ve una pequeña introducción (una frase y un
caballo corriendo). Después ya no sale, porque se guarda en un archivo
`intro_vista.txt`. Cualquier tecla la salta.

Para verla otra vez:

```
python main.py --intro
```

(o borra el archivo `intro_vista.txt`)

La puntuación más alta se guarda en un archivo `record.txt` que se crea solo.

## Archivos

- `main.py`: el código del juego
- `sprites/`: las imágenes del caballo

##DIVIERTETEEE

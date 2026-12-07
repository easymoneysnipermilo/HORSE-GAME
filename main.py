import math
import os
import random
import sys

import pygame

ANCHO, ALTO = 640, 180      # tamaño del juego
SUELO = 150                 # altura del suelo
FPS = 60
ZOOM = 1.5                  # tamaño de la ventana
ESCALA = 2                  # los sprites del caballo se agrandan x2
PX = 3                      # tamaño de cada cuadrito del cactus

GRAVEDAD = 0.6
FUERZA_SALTO = -11.5
VELOCIDAD_INICIAL = 6.0
VELOCIDAD_MAXIMA = 13.0

FONDO_DIA = (247, 247, 247)
FONDO_NOCHE = (24, 24, 28)
TRAZO_DIA = (83, 83, 83)
TRAZO_NOCHE = (200, 200, 200)
VERDE = (74, 120, 74)
BLANCO = (255, 255, 255)
NEGRO = (0, 0, 0)

PUNTOS_POR_CICLO = 400      # cada tanto cambia de día a noche

CARPETA = os.path.dirname(os.path.abspath(__file__))
ARCHIVO_RECORD = os.path.join(CARPETA, "record.txt")
ARCHIVO_INTRO = os.path.join(CARPETA, "intro_vista.txt")

CACTUS_GRANDE = [
    "....###....",
    "....###....",
    "..#.###.#..",
    "..#.###.#..",
    "..#.###.#..",
    "..#.###.#..",
    "..#######..",
    "....###....",
    "....###....",
    "....###....",
    "....###....",
    "....###....",
]
CACTUS_CHICO = CACTUS_GRANDE[3:]

# Estrellas del fondo (de noche)
ESTRELLA_PUNTO = ["#"]
ESTRELLA_CHICA = [".#.", "###", ".#."]
ESTRELLA_GRANDE = ["..#..", "..#..", "#####", "..#..", "..#.."]
ESTRELLA_BRILLO = [
    "...#...",
    ".......",
    "...#...",
    "#.###.#",
    "...#...",
    ".......",
    "...#...",
]

# Letras de 5x7 pixeles para los textos (cada letra son 7 filas)
LETRAS = {
    "A": ".###. #...# #...# ##### #...# #...# #...#",
    "B": "####. #...# #...# ####. #...# #...# ####.",
    "C": ".###. #...# #.... #.... #.... #...# .###.",
    "D": "####. #...# #...# #...# #...# #...# ####.",
    "E": "##### #.... #.... ####. #.... #.... #####",
    "F": "##### #.... #.... ####. #.... #.... #....",
    "G": ".###. #...# #.... #.### #...# #...# .###.",
    "H": "#...# #...# #...# ##### #...# #...# #...#",
    "I": ".###. ..#.. ..#.. ..#.. ..#.. ..#.. .###.",
    "J": "..### ...#. ...#. ...#. ...#. #..#. .##..",
    "K": "#...# #..#. #.#.. ##... #.#.. #..#. #...#",
    "L": "#.... #.... #.... #.... #.... #.... #####",
    "M": "#...# ##.## #.#.# #.#.# #...# #...# #...#",
    "N": "#...# ##..# #.#.# #..## #...# #...# #...#",
    "O": ".###. #...# #...# #...# #...# #...# .###.",
    "P": "####. #...# #...# ####. #.... #.... #....",
    "Q": ".###. #...# #...# #...# #.#.# #..#. .##.#",
    "R": "####. #...# #...# ####. #.#.. #..#. #...#",
    "S": ".#### #.... #.... .###. ....# ....# ####.",
    "T": "##### ..#.. ..#.. ..#.. ..#.. ..#.. ..#..",
    "U": "#...# #...# #...# #...# #...# #...# .###.",
    "V": "#...# #...# #...# #...# #...# .#.#. ..#..",
    "W": "#...# #...# #...# #.#.# #.#.# ##.## #...#",
    "X": "#...# #...# .#.#. ..#.. .#.#. #...# #...#",
    "Y": "#...# #...# .#.#. ..#.. ..#.. ..#.. ..#..",
    "Z": "##### ....# ...#. ..#.. .#... #.... #####",
    "0": ".###. #...# #..## #.#.# ##..# #...# .###.",
    "1": "..#.. .##.. ..#.. ..#.. ..#.. ..#.. .###.",
    "2": ".###. #...# ....# ...#. ..#.. .#... #####",
    "3": ".###. #...# ....# ..##. ....# #...# .###.",
    "4": "...#. ..##. .#.#. #..#. ##### ...#. ...#.",
    "5": "##### #.... ####. ....# ....# #...# .###.",
    "6": ".###. #.... #.... ####. #...# #...# .###.",
    "7": "##### ....# ...#. ..#.. .#... .#... .#...",
    "8": ".###. #...# #...# .###. #...# #...# .###.",
    "9": ".###. #...# #...# .#### ....# ....# .###.",
    ":": "..... ..#.. ..#.. ..... ..#.. ..#.. .....",
    "-": "..... ..... ..... ##### ..... ..... .....",
    ",": "..... ..... ..... ..... .##.. ..#.. .#...",
    ".": "..... ..... ..... ..... ..... .##.. .##..",
}
ACENTOS = {"Á": "A", "É": "E", "Í": "I", "Ó": "O", "Ú": "U"}


def ancho_texto(texto, tam):
    return len(texto) * 6 * tam - tam


def dibujar_texto(pantalla, texto, x, y, tam, color):
    """Escribe un texto con las letras de pixeles."""
    for letra in texto.upper():
        base = ACENTOS.get(letra, letra)
        if base in LETRAS:
            for j, fila in enumerate(LETRAS[base].split()):
                for i, punto in enumerate(fila):
                    if punto == "#":
                        pantalla.fill(color, (x + i * tam, y + j * tam, tam, tam))
        if letra in ACENTOS:
            pantalla.fill(color, (x + 2 * tam, y - tam, tam, tam))
            pantalla.fill(color, (x + 3 * tam, y - 2 * tam, tam, tam))
        x += 6 * tam


def cargar_imagen(nombre):
    ruta = os.path.join(CARPETA, "sprites", nombre)
    imagen = pygame.image.load(ruta).convert_alpha()
    ancho, alto = imagen.get_size()
    return pygame.transform.scale(imagen, (ancho * ESCALA, alto * ESCALA))


def dibujar_pixeles(filas, color, tam=PX):
    """Convierte un dibujo hecho con texto (# = pixel) en una imagen."""
    imagen = pygame.Surface((len(filas[0]) * tam, len(filas) * tam), pygame.SRCALPHA)
    for y, fila in enumerate(filas):
        for x, letra in enumerate(fila):
            if letra == "#":
                imagen.fill(color, (x * tam, y * tam, tam, tam))
    return imagen


def mezclar(color1, color2, t):
    """Color intermedio entre dos colores (t va de 0 a 1)."""
    return tuple(int(a + (b - a) * t) for a, b in zip(color1, color2))


def leer_record():
    try:
        with open(ARCHIVO_RECORD) as archivo:
            return int(archivo.read())
    except (OSError, ValueError):
        return 0


def guardar_record(puntos):
    try:
        with open(ARCHIVO_RECORD, "w") as archivo:
            archivo.write(str(puntos))
    except OSError:
        pass


def intro_ya_vista():
    return os.path.exists(ARCHIVO_INTRO)


def marcar_intro_vista():
    try:
        with open(ARCHIVO_INTRO, "w") as archivo:
            archivo.write("1")
    except OSError:
        pass


def suavizar(t, inicio, fin):
    """Va de 0 a 1 entre dos momentos, con arranque y final suaves."""
    x = min(1, max(0, (t - inicio) / (fin - inicio)))
    return x * x * (3 - 2 * x)


class Estela:
    """Estrella fugaz (estela de luz) de la pantalla de inicio."""

    def __init__(self):
        self.x = random.randint(ANCHO // 3, ANCHO + 80)
        self.y = random.randint(-30, ALTO // 2)
        self.vx = -random.uniform(4, 7)
        self.vy = -self.vx * random.uniform(0.3, 0.55)    # baja hacia la izquierda
        self.largo = random.randint(35, 70)               # largo de la cola en pixeles

    def actualizar(self, dt):
        self.x += self.vx * dt
        self.y += self.vy * dt

    def salio(self):
        return self.x < -80 or self.y > ALTO + 20

    def dibujar(self, pantalla):
        # la cola va hacia atrás del movimiento y se va apagando
        largo_total = math.hypot(self.vx, self.vy)
        for i in range(self.largo):
            v = int(255 * (1 - i / self.largo) ** 1.5)
            tam = 2 if i < 8 else 1
            px = int(self.x - self.vx / largo_total * i)
            py = int(self.y - self.vy / largo_total * i)
            pantalla.fill((v, v, v), (px, py, tam, tam))


class Intro:
    """Introducción de la primera vez: una frase y un caballo corriendo."""

    FRASE = "Los caballos nunca se detienen, se mueven."
    # los tiempos están en cuadros (60 cuadros = 1 segundo)
    INICIO_FRASE = 30
    FIN_FRASE = 120
    INICIO_CABALLO = 130
    VELOCIDAD = 3.0
    DURACION = 420

    def __init__(self, imagenes):
        self.imagenes = imagenes        # las poses de galope del caballo
        self.tiempo = 0
        self.terminada = False

    def actualizar(self, dt):
        self.tiempo += dt
        if self.tiempo >= self.DURACION:
            self.terminada = True

    def dibujar(self, pantalla):
        t = self.tiempo
        pantalla.fill(NEGRO)

        # la frase aparece poco a poco y se apaga al final
        brillo = int(255 * suavizar(t, self.INICIO_FRASE, self.FIN_FRASE)
                     * (1 - suavizar(t, self.DURACION - 45, self.DURACION)))
        x = (ANCHO - ancho_texto(self.FRASE, 2)) // 2
        dibujar_texto(pantalla, self.FRASE, x, 76, 2, (brillo, brillo, brillo))
        tenue = brillo // 6
        pantalla.fill((tenue, tenue, tenue), (0, SUELO, ANCHO, 1))

        # el caballo cruza la pantalla moviendo las patas
        if t >= self.INICIO_CABALLO:
            imagen = self.imagenes[int(t // 6) % len(self.imagenes)]
            x = -imagen.get_width() + (t - self.INICIO_CABALLO) * self.VELOCIDAD
            pantalla.blit(imagen, (int(x), SUELO - imagen.get_height()))


class Boton:
    def __init__(self, texto, accion, y):
        self.texto = texto
        self.accion = accion
        self.rect = pygame.Rect((ANCHO - 150) // 2, y, 150, 26)

    def dibujar(self, pantalla, seleccionado):
        relleno, color = (BLANCO, NEGRO) if seleccionado else (NEGRO, BLANCO)
        pygame.draw.rect(pantalla, BLANCO, self.rect)
        pygame.draw.rect(pantalla, relleno, self.rect.inflate(-4, -4))
        x = self.rect.centerx - ancho_texto(self.texto, 2) // 2
        dibujar_texto(pantalla, self.texto, x, self.rect.centery - 7, 2, color)


class Menu:
    """Pantalla de inicio: nombre del juego, récord y dos botones."""

    def __init__(self):
        self.botones = [Boton("EMPEZAR", "jugar", 82), Boton("SALIR", "salir", 116)]
        self.seleccion = 0
        self.estelas = []
        self.espera = 40            # cuadros hasta la siguiente estela
        self.estrellas = [
            (random.randrange(ANCHO), random.randrange(ALTO),
             random.choice((1, 1, 1, 2)), random.random() * 6.28, random.randint(110, 255))
            for _ in range(70)
        ]

    def actualizar(self, dt):
        self.espera -= dt
        if self.espera <= 0 and len(self.estelas) < 3:
            self.estelas.append(Estela())
            self.espera = random.randint(50, 150)
        for estela in self.estelas:
            estela.actualizar(dt)
        self.estelas = [e for e in self.estelas if not e.salio()]

    def mover(self, cambio):
        self.seleccion = (self.seleccion + cambio) % len(self.botones)

    def accion_actual(self):
        return self.botones[self.seleccion].accion

    def mouse(self, posicion, click):
        """Selecciona el botón bajo el mouse. Devuelve la acción si hubo click."""
        for i, boton in enumerate(self.botones):
            if boton.rect.collidepoint(posicion):
                self.seleccion = i
                if click:
                    return boton.accion
        return None

    def dibujar(self, pantalla, record, tiempo):
        pantalla.fill(NEGRO)
        for x, y, tam, fase, brillo in self.estrellas:
            v = int(brillo * (0.65 + 0.35 * math.sin(tiempo * 0.03 + fase)))
            pantalla.fill((v, v, v), (x, y, tam, tam))
        for estela in self.estelas:
            estela.dibujar(pantalla)

        titulo = "HORSE-GAME"
        dibujar_texto(pantalla, titulo, (ANCHO - ancho_texto(titulo, 5)) // 2, 14, 5, BLANCO)
        mejor = "Puntuación más alta: %d" % record
        dibujar_texto(pantalla, mejor, (ANCHO - ancho_texto(mejor, 2)) // 2, 60, 2, BLANCO)
        for i, boton in enumerate(self.botones):
            boton.dibujar(pantalla, i == self.seleccion)

        pista = "PRESIONA ESPACIO PARA COMENZAR"
        brillo = int(150 + 105 * (0.5 + 0.5 * math.sin(tiempo * 0.06)))
        x = (ANCHO - ancho_texto(pista, 2)) // 2
        dibujar_texto(pantalla, pista, x, 158, 2, (brillo, brillo, brillo))


class Estrella:
    def __init__(self, imagen):
        self.imagen = imagen
        self.x = random.random() * ANCHO
        self.y = 14 + random.random() * 80
        self.fase = random.random() * 6.28
        self.brillo = random.choice((50, 80, 110))     # que tan visible es (0 a 255)

    def actualizar(self, dt):
        self.x -= 0.05 * dt                             # se mueven muy despacio
        if self.x < -20:
            self.x = ANCHO + 10
            self.y = 14 + random.random() * 80

    def dibujar(self, pantalla, noche, tiempo):
        parpadeo = 0.5 + 0.5 * math.sin(tiempo * 0.05 + self.fase)
        alfa = int(self.brillo * noche * (0.4 + 0.6 * parpadeo))
        if alfa > 0:
            self.imagen.set_alpha(alfa)
            pantalla.blit(self.imagen, (int(self.x), int(self.y)))


class Caballo:
    X = 50

    def __init__(self):
        self.correr = [cargar_imagen("correr_%d.png" % i) for i in range(4)]
        self.agachado = [cargar_imagen("agachado_%d.png" % i) for i in range(2)]
        self.salto = cargar_imagen("salto.png")
        self.reiniciar()

    def reiniciar(self):
        self.pies = SUELO
        self.vy = 0
        self.bajando = False
        self.tiempo = 0

    def en_suelo(self):
        return self.pies >= SUELO

    def saltar(self):
        if self.en_suelo():
            self.vy = FUERZA_SALTO

    def actualizar(self, dt):
        self.tiempo += dt
        self.vy += GRAVEDAD * dt
        if self.bajando:
            self.vy += 0.5 * dt     # agacharse en el aire baja más rápido
        self.pies += self.vy * dt
        if self.pies >= SUELO:
            self.pies = SUELO
            self.vy = 0

    def imagen(self):
        if not self.en_suelo():
            return self.salto
        if self.bajando:
            return self.agachado[int(self.tiempo // 6) % 2]
        return self.correr[int(self.tiempo // 5) % 4]

    def rect(self):
        return self.imagen().get_rect(bottomleft=(self.X, int(self.pies)))

    def hitbox(self):
        # un poco más chica que el dibujo para que no sea tan difícil
        caja = self.rect()
        return caja.inflate(-int(caja.width * 0.35), -int(caja.height * 0.30))

    def dibujar(self, pantalla):
        pantalla.blit(self.imagen(), self.rect())


class Cactus:
    def __init__(self, imagenes):
        self.imagen = random.choice(imagenes)
        self.cantidad = random.randint(1, 3)
        self.separacion = self.imagen.get_width() + 6
        self.x = ANCHO + 10
        self.ancho = self.separacion * self.cantidad - 6
        self.alto = self.imagen.get_height()
        self.y = SUELO - self.alto

    def actualizar(self, dt, velocidad):
        self.x -= velocidad * dt

    def salio(self):
        return self.x + self.ancho < 0

    def hitbox(self):
        return pygame.Rect(int(self.x), self.y, self.ancho, self.alto).inflate(-8, -8)

    def dibujar(self, pantalla):
        for i in range(self.cantidad):
            pantalla.blit(self.imagen, (int(self.x) + i * self.separacion, self.y))


class Juego:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("HORSE-GAME")
        self.ventana = pygame.display.set_mode((int(ANCHO * ZOOM), int(ALTO * ZOOM)))
        self.pantalla = pygame.Surface((ANCHO, ALTO))
        self.reloj = pygame.time.Clock()

        self.caballo = Caballo()
        self.cactus_imagenes = [
            dibujar_pixeles(CACTUS_GRANDE, VERDE),
            dibujar_pixeles(CACTUS_CHICO, VERDE),
        ]
        self.record = leer_record()
        self.menu = Menu()

        formas = [ESTRELLA_PUNTO, ESTRELLA_PUNTO, ESTRELLA_CHICA, ESTRELLA_CHICA,
                  ESTRELLA_GRANDE, ESTRELLA_BRILLO]
        imagenes = [dibujar_pixeles(forma, BLANCO, 2) for forma in formas]
        self.estrellas = [Estrella(random.choice(imagenes)) for _ in range(28)]
        self.noche = 0              # 0 = día, 1 = noche
        self.trazo = TRAZO_DIA
        self.tiempo = 0

        self.estado = "menu"        # intro, menu, jugando o fin
        self.momento_fin = 0
        self.velo = pygame.Surface((ANCHO, ALTO))   # negro, para los fundidos
        self.fundido = 0
        self.nueva_partida()

        # la introducción solo se ve la primera vez (o con: python main.py --intro)
        if "--intro" in sys.argv or not intro_ya_vista():
            marcar_intro_vista()
            self.intro = Intro(self.caballo.correr)
            self.estado = "intro"

    def nueva_partida(self):
        self.cactus = []
        self.velocidad = VELOCIDAD_INICIAL
        self.distancia = 0
        self.puntos = 0
        self.espacio = 300          # distancia hasta el siguiente cactus
        self.caballo.reiniciar()

    def jugar(self):
        self.nueva_partida()
        self.noche = 0
        self.estado = "jugando"

    def salir(self):
        pygame.quit()
        sys.exit()

    def hacer(self, accion):
        if accion == "jugar":
            self.jugar()
        elif accion == "salir":
            self.salir()

    def terminar_intro(self):
        self.estado = "menu"
        self.menu.seleccion = 0
        self.fundido = 1            # el menú aparece poco a poco

    def saltar(self):
        if self.estado == "fin":
            if pygame.time.get_ticks() - self.momento_fin >= 500:
                self.jugar()
        elif self.estado == "jugando":
            self.caballo.saltar()

    def terminar(self):
        self.estado = "fin"
        self.momento_fin = pygame.time.get_ticks()
        if self.puntos > self.record:
            self.record = self.puntos
            guardar_record(self.record)

    def tecla(self, tecla):
        if self.estado == "intro":
            self.terminar_intro()       # cualquier tecla salta la introducción
        elif self.estado == "menu":
            if tecla in (pygame.K_UP, pygame.K_w):
                self.menu.mover(-1)
            elif tecla in (pygame.K_DOWN, pygame.K_s):
                self.menu.mover(1)
            elif tecla in (pygame.K_RETURN, pygame.K_SPACE):
                self.hacer(self.menu.accion_actual())
            elif tecla == pygame.K_ESCAPE:
                self.salir()
        else:
            if tecla == pygame.K_ESCAPE:
                self.estado = "menu"
                self.menu.seleccion = 0
            elif tecla in (pygame.K_SPACE, pygame.K_UP, pygame.K_w):
                self.saltar()

    def actualizar(self, dt):
        self.tiempo += dt
        if self.estado == "intro":
            self.intro.actualizar(dt)
            if self.intro.terminada:
                self.terminar_intro()
            return
        if self.estado == "menu":
            self.menu.actualizar(dt)
            self.fundido = max(0, self.fundido - dt / 60)

        for estrella in self.estrellas:
            estrella.actualizar(dt)

        # cambia poco a poco entre día y noche según los puntos
        objetivo = 1 if (self.puntos // PUNTOS_POR_CICLO) % 2 == 1 else 0
        if self.noche < objetivo:
            self.noche = min(objetivo, self.noche + 0.005 * dt)
        else:
            self.noche = max(objetivo, self.noche - 0.005 * dt)

        if self.estado != "jugando":
            return

        teclas = pygame.key.get_pressed()
        self.caballo.bajando = teclas[pygame.K_DOWN]
        self.caballo.actualizar(dt)

        self.distancia += self.velocidad * dt
        self.puntos = int(self.distancia // 30)
        self.velocidad = min(VELOCIDAD_MAXIMA, VELOCIDAD_INICIAL + self.distancia / 6000)

        if not self.cactus or self.cactus[-1].x < ANCHO - self.espacio:
            self.cactus.append(Cactus(self.cactus_imagenes))
            self.espacio = 260 + random.random() * 260 + self.velocidad * 12

        for c in self.cactus:
            c.actualizar(dt, self.velocidad)
        self.cactus = [c for c in self.cactus if not c.salio()]

        caja = self.caballo.hitbox()
        for c in self.cactus:
            if caja.colliderect(c.hitbox()):
                self.terminar()
                break

    def texto_centrado(self, texto, y, tam):
        x = (ANCHO - ancho_texto(texto, tam)) // 2
        dibujar_texto(self.pantalla, texto, x, y, tam, self.trazo)

    def dibujar_juego(self):
        fondo = mezclar(FONDO_DIA, FONDO_NOCHE, self.noche)
        self.trazo = mezclar(TRAZO_DIA, TRAZO_NOCHE, self.noche)
        self.pantalla.fill(fondo)
        for estrella in self.estrellas:
            estrella.dibujar(self.pantalla, self.noche, self.tiempo)
        self.pantalla.fill(self.trazo, (0, SUELO, ANCHO, 2))

        for c in self.cactus:
            c.dibujar(self.pantalla)
        self.caballo.dibujar(self.pantalla)

        marcador = "Récord: %d  Puntos: %d" % (self.record, self.puntos)
        dibujar_texto(self.pantalla, marcador, ANCHO - ancho_texto(marcador, 2) - 10, 12, 2, self.trazo)

        if self.estado == "fin":
            self.texto_centrado("Fin del juego", 36, 4)
            self.texto_centrado("Presiona espacio para volver a jugar", 86, 2)
            self.texto_centrado("Esc: menú", 108, 2)

    def dibujar(self):
        if self.estado == "intro":
            self.intro.dibujar(self.pantalla)
        elif self.estado == "menu":
            self.menu.dibujar(self.pantalla, self.record, self.tiempo)
            if self.fundido > 0:
                self.velo.set_alpha(int(255 * self.fundido))
                self.pantalla.blit(self.velo, (0, 0))
        else:
            self.dibujar_juego()
        pygame.transform.scale(self.pantalla, self.ventana.get_size(), self.ventana)
        pygame.display.flip()

    def ejecutar(self):
        while True:
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.salir()
                elif evento.type == pygame.KEYDOWN:
                    self.tecla(evento.key)
                elif evento.type == pygame.MOUSEBUTTONDOWN and self.estado == "intro":
                    self.terminar_intro()
                elif evento.type == pygame.MOUSEMOTION and self.estado == "menu":
                    self.menu.mouse((evento.pos[0] / ZOOM, evento.pos[1] / ZOOM), False)
                elif evento.type == pygame.MOUSEBUTTONDOWN and self.estado == "menu" and evento.button == 1:
                    self.hacer(self.menu.mouse((evento.pos[0] / ZOOM, evento.pos[1] / ZOOM), True))

            dt = min(3, self.reloj.tick(FPS) / (1000 / 60))
            self.actualizar(dt)
            self.dibujar()


if __name__ == "__main__":
    Juego().ejecutar()

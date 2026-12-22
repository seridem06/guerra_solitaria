"""
Flor cósmica 3D de partículas
Instalar:  python -m pip install pygame-ce numpy
Ejecutar:  python flor_cosmica.py

Controles: arrastrar = girar | rueda = zoom | ESPACIO = pausa
           R = reiniciar | S = guardar captura | ESC = salir
"""
import math
import time

import numpy as np
import pygame

# ---------------- Configuración ----------------
ANCHO, ALTO = 720, 860
FPS = 60
DISTANCIA = 3.2            # distancia de la cámara (menor = más perspectiva)
T_ROJA = 5.0               # segundos que tarda en nacer la flor roja
T_BLANCA = 7.0             # segundos que tarda en nacer el encaje blanco
T_GIRO = 14.0              # segundos girando en 3D
T_CIERRE = 3.0             # segundos que tarda en deshacerse
CICLO = T_ROJA + T_BLANCA + T_GIRO + T_CIERRE

rng = np.random.default_rng(7)


# ---------------- Construcción de la flor ----------------
class Nube:
    """Acumula partículas: posición 3D, color, brillo, nacimiento y tamaño."""

    def __init__(self):
        self.partes = []

    def agregar(self, x, y, z, color, brillo, nace, grande=False):
        n = len(x)
        self.partes.append((
            np.column_stack([x, y, np.broadcast_to(z, n)]),
            np.broadcast_to(np.asarray(color, float), (n, 3))
            * np.broadcast_to(brillo, n)[:, None],
            np.broadcast_to(nace, n).astype(float),
            np.full(n, grande),
        ))

    def unir(self):
        pos, col, nace, grande = (np.concatenate(p) for p in zip(*self.partes))
        return (pos.astype(np.float32), col.astype(np.float32),
                nace.astype(np.float32), grande)


def repetir(radio, lateral, n, giro):
    """Repite una curva (radio, desplazamiento lateral) n veces en círculo."""
    ang = giro + np.arange(n)[:, None] * 2 * math.pi / n
    x = radio * np.cos(ang) - lateral * np.sin(ang)
    y = radio * np.sin(ang) + lateral * np.cos(ang)
    return x.ravel(), y.ravel()


def capa(nube, n, r0, r1, ancho, giro, z0, z1, color, t0, t1,
         venas=(1, .8, .6, .4, .2, 0), puntos=60, forma=0.8, brillo=1.0,
         perlas=9):
    """Una corona de n pétalos dibujados con líneas de puntos."""
    u = np.linspace(0, 1, puntos)

    def curva(u, v):
        radio = r0 + (r1 - r0) * u * (1 - 0.10 * abs(v) * u)
        lateral = v * ancho * np.sin(math.pi * u ** forma)
        altura = z0 + (z1 - z0) * u ** 1.6 + 0.05 * v * v * np.sin(math.pi * u)
        return radio, lateral, altura

    for v in sorted({s * k for k in venas for s in (1, -1)}):
        borde = abs(v) == max(venas)
        radio, lateral, altura = curva(u, v)
        x, y = repetir(radio, lateral, n, giro)
        ruido = rng.normal(0, 0.0018, (2, x.size))
        nace = t0 + (t1 - t0) * (0.75 * u + 0.25 * (1 - abs(v)))
        nube.agregar(x + ruido[0], y + ruido[1], np.tile(altura, n), color,
                     brillo * (1.0 if borde else 0.42)
                     * rng.uniform(0.5, 1.2, x.size), np.tile(nace, n))
        if borde and perlas:                      # puntos luminosos del borde
            up = np.linspace(0.25, 1, perlas)
            radio, lateral, altura = curva(up, v)
            x, y = repetir(radio, lateral, n, giro)
            nube.agregar(x, y, np.tile(altura, n), color, brillo * 0.9,
                         np.tile(t0 + (t1 - t0) * up, n), True)


def rizos(nube, n, radio, tam, giro, z, color, t0, t1):
    """Espirales decorativas, en pares simétricos."""
    s = np.linspace(0, 1, 70)
    a = s * 3.4 * math.pi
    r = tam * (1 - s) ** 0.8
    for lado in (1, -1):
        rad = radio + r * np.sin(a)
        lat = lado * (tam * 1.15 - r * np.cos(a))
        x, y = repetir(rad, lat, n, giro)
        nace = np.tile(t0 + (t1 - t0) * s, n)
        nube.agregar(x, y, z, color, 0.75, nace)
        nube.agregar(x[::14], y[::14], z, color, 0.8, nace[::14], True)


def crear_flor():
    nube = Nube()
    rojo, coral, rosa = (1.0, .10, .09), (1.0, .20, .15), (1.0, .42, .32)
    plata, hielo, menta = (.72, .84, .86), (.55, .75, .90), (.62, .88, .78)
    pi, a, b = math.pi, T_ROJA, T_ROJA + T_BLANCA

    # Flor roja: de adentro hacia afuera
    capa(nube, 8,  .00, .10, .026, 0,       .20, .24, rosa,  0.0, 0.9, puntos=26, perlas=4, brillo=.35)
    capa(nube, 10, .03, .17, .036, pi / 10, .16, .22, rosa,  0.5, 1.7, puntos=34, perlas=5, brillo=.4)
    capa(nube, 12, .06, .26, .046, 0,       .11, .19, coral, 1.1, 2.7, puntos=46, perlas=6, brillo=.55)
    capa(nube, 12, .12, .37, .066, pi / 12, .05, .14, coral, 1.9, 3.8, puntos=60, brillo=.75)
    capa(nube, 12, .18, .48, .086, 0,       .00, .09, rojo,  2.8, a,   puntos=74, forma=1.05)

    # Encaje blanco
    encaje = (1, .86, .55)
    capa(nube, 12, .36, .70, .085, pi / 12, -.03, .02, plata, a, a + 3.0, encaje, 90)
    capa(nube, 12, .42, .86, .115, 0, -.07, -.02, hielo, a + 1.0, a + 4.4, encaje, 110, perlas=13)
    capa(nube, 12, .56, 1.0, .125, pi / 12, -.11, -.07, plata, a + 2.2, a + 5.8, encaje, 120, perlas=15)
    capa(nube, 24, .60, .80, .030, pi / 24, -.05, -.05, menta, a + 2.6, a + 4.6, (1, .5), 46, perlas=5)
    capa(nube, 12, .80, 1.12, .060, 0, -.13, -.16, menta, a + 3.8, b - .6, (1, .6), 70, perlas=9)
    rizos(nube, 12, 1.05, .050, pi / 12, -.13, plata, a + 4.6, b)
    rizos(nube, 12, .60, .026, 0, -.02, hielo, a + 2.0, a + 4.0)

    # Polvo de estrellas alrededor
    n = 1500
    ang, rad = rng.uniform(0, 2 * pi, n), np.sqrt(rng.uniform(.02, 1.5, n))
    nube.agregar(rad * np.cos(ang), rad * np.sin(ang), rng.uniform(-.35, .35, n),
                 hielo, rng.uniform(.05, .35, n), a + rad / 1.23 * T_BLANCA)
    return nube.unir()


# ---------------- Render ----------------
class Render:
    # Cada perla ocupa una cruz de píxeles; las demás partículas, uno solo.
    HALO = ((0, 0, 1.0), (1, 0, .6), (-1, 0, .6), (0, 1, .6), (0, -1, .6),
            (1, 1, .3), (-1, 1, .3), (1, -1, .3), (-1, -1, .3))

    def __init__(self):
        self.pos, self.col, self.nace, self.grande = crear_flor()
        self.fase = rng.uniform(0, 2 * math.pi, len(self.pos)).astype(np.float32)

    def cuadro(self, t, giro_x=0.0, giro_y=0.0, zoom=1.0):
        """Devuelve una superficie con el instante t (en segundos) del ciclo."""
        t = t % CICLO
        inicio_giro = T_ROJA + T_BLANCA
        inicio_cierre = inicio_giro + T_GIRO

        # Nacimiento: destello al aparecer y llegada en remolino
        edad = t - self.nace
        p = np.clip(edad / 0.9, 0, 1)
        p = 1 - (1 - p) ** 3
        luz = p * (1 + 2.2 * np.exp(-np.clip(edad, 0, None) * 2.5))
        luz *= 0.85 + 0.15 * np.sin(t * 3 + self.fase)
        escala = 0.72 + 0.28 * p
        ang = (1 - p) * 0.55 + t * 0.10

        # Cierre: la flor se dispersa en espiral
        if t > inicio_cierre:
            c = (t - inicio_cierre) / T_CIERRE
            escala = escala * (1 + c * c * (0.6 + 0.5 * np.sin(self.fase)))
            ang = ang + c * c * 1.5
            luz = luz * (1 - c) ** 1.5

        vivos = luz > 0.004
        x, y, z = self.pos[vivos].T
        ang, escala, luz = ang[vivos], escala[vivos], luz[vivos]
        cs, sn = np.cos(ang), np.sin(ang)
        x, y = (x * cs - y * sn) * escala, (x * sn + y * cs) * escala

        # Rotación 3D automática (con entrada y salida suaves) + la del mouse
        if inicio_giro < t < inicio_cierre:
            k = (t - inicio_giro) / T_GIRO
            suave = math.sin(math.pi * k) ** 0.8
            giro_x += 0.95 * suave * math.cos(2 * math.pi * k)
            giro_y += 0.85 * suave * math.sin(4 * math.pi * k)
        cx, sx, cy, sy = (math.cos(giro_x), math.sin(giro_x),
                          math.cos(giro_y), math.sin(giro_y))
        y, z = y * cx - z * sx, y * sx + z * cx
        x, z = x * cy + z * sy, -x * sy + z * cy

        # Proyección en perspectiva (z positivo = más cerca)
        f = DISTANCIA / np.maximum(DISTANCIA - z, 0.3)
        px = (ANCHO / 2 + x * f * zoom * ANCHO * 0.43).astype(np.int32)
        py = (ALTO / 2 - y * f * zoom * ANCHO * 0.43).astype(np.int32)
        color = self.col[vivos] * (luz * f ** 2)[:, None] * 235

        idx, val = [px * ALTO + py], [color]
        ok = [(px >= 0) & (px < ANCHO) & (py >= 0) & (py < ALTO)]
        g = self.grande[vivos]
        gx, gy, gc = px[g], py[g], color[g]
        for dx, dy, peso in self.HALO:
            qx, qy = gx + dx, gy + dy
            idx.append(qx * ALTO + qy)
            val.append(gc * peso)
            ok.append((qx >= 0) & (qx < ANCHO) & (qy >= 0) & (qy < ALTO))
        ok = np.concatenate(ok)
        idx, val = np.concatenate(idx)[ok], np.concatenate(val)[ok]

        # Suma aditiva de luz por píxel
        img = np.empty((ANCHO * ALTO, 3), np.uint8)
        for c in range(3):
            canal = np.bincount(idx, val[:, c], ANCHO * ALTO)
            img[:, c] = np.minimum(canal, 255)
        sup = pygame.surfarray.make_surface(img.reshape(ANCHO, ALTO, 3))

        # Resplandor: copias reducidas y ampliadas sumadas encima
        for div in (4, 12):
            mini = pygame.transform.smoothscale(sup, (ANCHO // div, ALTO // div))
            brillo = pygame.transform.smoothscale(mini, (ANCHO, ALTO))
            sup.blit(brillo, (0, 0), special_flags=pygame.BLEND_RGB_ADD)
        return sup


# ---------------- Programa principal ----------------
def main():
    pygame.init()
    pantalla = pygame.display.set_mode((ANCHO, ALTO))
    pygame.display.set_caption("Flor cósmica 3D")
    reloj, render = pygame.time.Clock(), Render()
    t, giro_x, giro_y, zoom, pausa = 0.0, 0.0, 0.0, 1.0, False

    while True:
        dt = min(reloj.tick(FPS) / 1000, 0.1)
        for e in pygame.event.get():
            if e.type == pygame.QUIT:
                pygame.quit()
                return
            if e.type == pygame.KEYDOWN:
                if e.key == pygame.K_ESCAPE:
                    pygame.quit()
                    return
                if e.key == pygame.K_SPACE:
                    pausa = not pausa
                elif e.key == pygame.K_r:
                    t, giro_x, giro_y, zoom = 0.0, 0.0, 0.0, 1.0
                elif e.key == pygame.K_s:
                    nombre = time.strftime("flor_%Y%m%d_%H%M%S.png")
                    pygame.image.save(pantalla, nombre)
                    print("Captura guardada:", nombre)
            elif e.type == pygame.MOUSEMOTION and e.buttons[0]:
                giro_y += e.rel[0] * 0.006
                giro_x += e.rel[1] * 0.006
            elif e.type == pygame.MOUSEWHEEL:
                zoom = min(3.0, max(0.4, zoom * 1.1 ** e.y))
        if not pausa:
            t += dt
        pantalla.blit(render.cuadro(t, giro_x, giro_y, zoom), (0, 0))
        pygame.display.flip()


if __name__ == "__main__":
    main()
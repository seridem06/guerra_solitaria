"""
Estructuras de algoritmos en Python, con ejemplos ejecutables.
Requiere Python 3.10 o superior. No hay que instalar nada.

    python estructuras_python.py        -> muestra todo
    python estructuras_python.py 1      -> solo control
    python estructuras_python.py 2      -> solo datos
    python estructuras_python.py 3      -> solo algoritmos
"""
import asyncio
import heapq
import sys
from array import array
from collections import ChainMap, Counter, OrderedDict, defaultdict, deque, namedtuple
from contextlib import contextmanager
from dataclasses import dataclass
from functools import lru_cache
from queue import LifoQueue, PriorityQueue, Queue


def titulo(texto):
    print(f"\n{'=' * 60}\n{texto}\n{'=' * 60}")


def ver(nombre, resultado):
    print(f"{nombre:<30} {resultado}")


# ============================================================
# 1. ESTRUCTURAS DE CONTROL
# ============================================================
def nota_a_texto(nota):                       # if / elif / else
    if nota >= 17:
        return "Excelente"
    elif nota >= 13:
        return "Aprobado"
    else:
        return "Desaprobado"


def semaforo(color):                          # match / case
    match color:
        case "rojo":
            return "Detente"
        case "ambar" | "amarillo":
            return "Precaución"
        case "verde":
            return "Avanza"
        case _:
            return "Color desconocido"


def buscar_primer_par(numeros):               # for con break y else
    for n in numeros:
        if n % 2 == 0:
            encontrado = n
            break
    else:                                     # solo si NO hubo break
        encontrado = None
    return encontrado


def cuenta_regresiva(n):                      # while
    pasos = []
    while n > 0:
        pasos.append(n)
        n -= 1
    return pasos


def do_while(entradas):                       # imitación de do while
    entradas = iter(entradas)
    intentos = 0
    while True:
        dato = next(entradas)                 # se ejecuta al menos una vez
        intentos += 1
        if dato == "salir":
            break
    return intentos


def solo_impares(limite):                     # continue
    salida = []
    for n in range(limite):
        if n % 2 == 0:
            continue
        salida.append(n)
    return salida


def dividir(a, b):                            # try / except / else / finally
    pasos = []
    try:
        r = a / b
    except ZeroDivisionError:
        pasos.append("error: división entre cero")
    else:
        pasos.append(f"resultado {r}")
    finally:
        pasos.append("fin")
    return pasos


def validar_edad(edad):                       # raise
    if edad < 0:
        raise ValueError("la edad no puede ser negativa")
    return edad


@contextmanager
def recurso(registro):                        # with
    registro.append("abrir")
    try:
        yield registro
    finally:
        registro.append("cerrar")


def factorial(n):                             # recursividad
    return 1 if n <= 1 else n * factorial(n - 1)


def fibonacci():                              # generador con yield
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


async def tarea(nombre, espera):              # async / await
    await asyncio.sleep(espera)
    return nombre


async def tareas_juntas():
    return await asyncio.gather(tarea("A", 0.02), tarea("B", 0.01))


def parte_control():
    titulo("1. ESTRUCTURAS DE CONTROL")
    ver("if / elif / else", nota_a_texto(15))
    edad = 20
    ver("ternario", "mayor" if edad >= 18 else "menor")
    ver("match / case", semaforo("ambar"))
    ver("for + break + else", buscar_primer_par([3, 7, 8, 10]))
    ver("while", cuenta_regresiva(5))
    ver("do while (imitado)", f"{do_while(['hola', 'otra', 'salir'])} intentos")
    ver("continue", solo_impares(10))
    ver("try / else / finally", dividir(10, 4))
    ver("try / except / finally", dividir(10, 0))
    try:
        validar_edad(-1)
    except ValueError as e:
        ver("raise", f"ValueError: {e}")
    registro = []
    with recurso(registro) as r:
        r.append("usar")
    ver("with", registro)
    doble = lambda x: x * 2
    ver("lambda", doble(21))
    ver("recursividad", f"5! = {factorial(5)}")
    gen = fibonacci()
    ver("yield (generador)", [next(gen) for _ in range(10)])
    ver("comprensión de lista", [x ** 2 for x in range(6) if x % 2])
    ver("async / await", asyncio.run(tareas_juntas()))


# ============================================================
# 2. ESTRUCTURAS DE DATOS
# ============================================================
class Pila:
    """Último en entrar, primero en salir (LIFO)."""

    def __init__(self):
        self._datos = []

    def apilar(self, x):
        self._datos.append(x)

    def desapilar(self):
        return self._datos.pop()


class Cola:
    """Primero en entrar, primero en salir (FIFO)."""

    def __init__(self):
        self._datos = deque()

    def encolar(self, x):
        self._datos.append(x)

    def desencolar(self):
        return self._datos.popleft()


class ListaEnlazada:
    """Cada nodo guarda un valor y la referencia al siguiente."""

    @dataclass
    class Nodo:
        valor: object
        sig: object = None

    def __init__(self, valores=()):
        self.cabeza = None
        for v in reversed(list(valores)):
            self.insertar_inicio(v)

    def insertar_inicio(self, valor):
        self.cabeza = self.Nodo(valor, self.cabeza)

    def invertir(self):
        previo, actual = None, self.cabeza
        while actual:
            actual.sig, previo, actual = previo, actual, actual.sig
        self.cabeza = previo

    def __iter__(self):
        n = self.cabeza
        while n:
            yield n.valor
            n = n.sig


class ArbolBST:
    """Menores a la izquierda, mayores a la derecha."""

    def __init__(self, valores=()):
        self.raiz = None                      # nodo = [valor, izq, der]
        for v in valores:
            self.insertar(v)

    def insertar(self, valor):
        if self.raiz is None:
            self.raiz = [valor, None, None]
            return
        n = self.raiz
        while valor != n[0]:
            lado = 1 if valor < n[0] else 2
            if n[lado] is None:
                n[lado] = [valor, None, None]
                return
            n = n[lado]

    def contiene(self, valor):
        n = self.raiz
        while n and n[0] != valor:
            n = n[1] if valor < n[0] else n[2]
        return n is not None

    def en_orden(self):
        def recorrer(n):
            if n:
                yield from recorrer(n[1])
                yield n[0]
                yield from recorrer(n[2])
        return list(recorrer(self.raiz))


class Trie:
    """Árbol de prefijos: útil para autocompletar."""

    def __init__(self, palabras=()):
        self.raiz = {}
        for p in palabras:
            n = self.raiz
            for letra in p:
                n = n.setdefault(letra, {})
            n["*"] = True                     # marca de fin de palabra

    def con_prefijo(self, prefijo):
        n = self.raiz
        for letra in prefijo:
            if letra not in n:
                return []
            n = n[letra]

        def recoger(n, acumulado):
            for k, hijo in n.items():
                if k == "*":
                    yield acumulado
                else:
                    yield from recoger(hijo, acumulado + k)
        return sorted(recoger(n, prefijo))


class TablaHash:
    """Versión simple de lo que hace dict por dentro."""

    def __init__(self, tam=8):
        self.casillas = [[] for _ in range(tam)]

    def _casilla(self, clave):
        return self.casillas[hash(clave) % len(self.casillas)]

    def guardar(self, clave, valor):
        c = self._casilla(clave)
        for par in c:
            if par[0] == clave:
                par[1] = valor
                return
        c.append([clave, valor])

    def leer(self, clave):
        for k, v in self._casilla(clave):
            if k == clave:
                return v
        raise KeyError(clave)


class UnionFind:
    """Indica si dos elementos pertenecen al mismo grupo."""

    def __init__(self, elementos):
        self.padre = {e: e for e in elementos}

    def buscar(self, x):
        while self.padre[x] != x:
            self.padre[x] = self.padre[self.padre[x]]
            x = self.padre[x]
        return x

    def unir(self, a, b):
        a, b = self.buscar(a), self.buscar(b)
        self.padre[a] = b
        return a != b                         # False si ya estaban unidos


def parte_datos():
    titulo("2A. DATOS INCORPORADOS")
    lista = [3, 1, 2]
    lista.append(4)
    ver("list (ordenada, mutable)", lista)
    ver("tuple (inmutable)", (10, 20))
    ver("dict (clave: valor)", {"nombre": "Ana", "nota": 18})
    ver("set (sin repetidos)", sorted({1, 2, 2, 3}))
    ver("frozenset (set inmutable)", sorted(frozenset("aab")))
    ver("str", "python"[::-1])
    ver("bytes / bytearray", (b"AB"[0], bytearray(b"AB")))
    ver("range", list(range(0, 10, 3)))

    titulo("2B. BIBLIOTECA ESTÁNDAR")
    d = deque([1, 2, 3])
    d.appendleft(0)
    ver("deque", list(d))
    ver("Counter", Counter("banana").most_common(2))
    grupos = defaultdict(list)
    for palabra in ("ana", "beto", "alex"):
        grupos[palabra[0]].append(palabra)
    ver("defaultdict", dict(grupos))
    od = OrderedDict(a=1, b=2)
    od.move_to_end("a")
    ver("OrderedDict", list(od.items()))
    Punto = namedtuple("Punto", "x y")
    ver("namedtuple", Punto(3, 4))
    ver("ChainMap", ChainMap({"tema": "oscuro"}, {"tema": "claro", "idioma": "es"})["idioma"])
    monticulo = [5, 1, 4]
    heapq.heapify(monticulo)
    ver("heapq (sale el menor)", heapq.heappop(monticulo))
    for clase in (Queue, LifoQueue, PriorityQueue):
        q = clase()
        for x in (2, 1, 3):
            q.put(x)
        ver(f"queue.{clase.__name__}", [q.get() for _ in range(3)])
    ver("array (un solo tipo)", array("i", [1, 2, 3]))

    @dataclass
    class Producto:
        nombre: str
        precio: float
    ver("@dataclass", Producto("Café", 5.5))

    titulo("2C. CONSTRUIDAS A MANO")
    p, c = Pila(), Cola()
    for x in "ABC":
        p.apilar(x)
        c.encolar(x)
    ver("Pila", [p.desapilar() for _ in range(3)])
    ver("Cola", [c.desencolar() for _ in range(3)])
    le = ListaEnlazada([1, 2, 3])
    le.invertir()
    ver("Lista enlazada (invertida)", list(le))
    bst = ArbolBST([50, 30, 70, 20, 40])
    ver("Árbol BST en orden", bst.en_orden())
    ver("Árbol BST ¿tiene 40?", bst.contiene(40))
    ver("Trie: prefijo 'ca'", Trie(["casa", "carro", "perro"]).con_prefijo("ca"))
    t = TablaHash()
    t.guardar("sol", 1)
    t.guardar("sol", 2)
    ver("Tabla hash", t.leer("sol"))
    uf = UnionFind("ABC")
    uf.unir("A", "B")
    ver("Union-find ¿A con B? ¿A con C?",
        (uf.buscar("A") == uf.buscar("B"), uf.buscar("A") == uf.buscar("C")))


# ============================================================
# 3. ALGORITMOS
# ============================================================
# ---------- Búsqueda ----------
def busqueda_lineal(datos, objetivo):                    # O(n)
    for i, x in enumerate(datos):
        if x == objetivo:
            return i
    return -1


def busqueda_binaria(datos, objetivo):                   # O(log n), lista ordenada
    izq, der = 0, len(datos) - 1
    while izq <= der:
        medio = (izq + der) // 2
        if datos[medio] == objetivo:
            return medio
        if datos[medio] < objetivo:
            izq = medio + 1
        else:
            der = medio - 1
    return -1


# ---------- Ordenamiento ----------
def burbuja(datos):                                      # O(n²)
    a = list(datos)
    for fin in range(len(a) - 1, 0, -1):
        cambio = False
        for i in range(fin):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                cambio = True
        if not cambio:
            break
    return a


def seleccion(datos):                                    # O(n²)
    a = list(datos)
    for i in range(len(a)):
        menor = min(range(i, len(a)), key=a.__getitem__)
        a[i], a[menor] = a[menor], a[i]
    return a


def insercion(datos):                                    # O(n²), rápido si casi está ordenado
    a = list(datos)
    for i in range(1, len(a)):
        x, j = a[i], i - 1
        while j >= 0 and a[j] > x:
            a[j + 1] = a[j]
            j -= 1
        a[j + 1] = x
    return a


def merge_sort(a):                                       # O(n log n)
    if len(a) <= 1:
        return list(a)
    m = len(a) // 2
    izq, der, r = merge_sort(a[:m]), merge_sort(a[m:]), []
    i = j = 0
    while i < len(izq) and j < len(der):
        if izq[i] <= der[j]:
            r.append(izq[i])
            i += 1
        else:
            r.append(der[j])
            j += 1
    return r + izq[i:] + der[j:]


def quick_sort(a):                                       # O(n log n) en promedio
    if len(a) <= 1:
        return list(a)
    p = a[len(a) // 2]
    return (quick_sort([x for x in a if x < p]) + [x for x in a if x == p]
            + quick_sort([x for x in a if x > p]))


def heap_sort(datos):                                    # O(n log n)
    a = list(datos)
    heapq.heapify(a)
    return [heapq.heappop(a) for _ in range(len(a))]


def counting_sort(datos):                                # O(n + k), enteros >= 0
    if not datos:
        return []
    cuenta = [0] * (max(datos) + 1)
    for x in datos:
        cuenta[x] += 1
    return [x for x, veces in enumerate(cuenta) for _ in range(veces)]


def radix_sort(datos):                                   # O(d·n), enteros >= 0
    a, exp = list(datos), 1
    while a and max(a) // exp > 0:
        cubetas = [[] for _ in range(10)]
        for x in a:
            cubetas[x // exp % 10].append(x)
        a = [x for cubeta in cubetas for x in cubeta]
        exp *= 10
    return a


# ---------- Grafos ----------
GRAFO = {                                                # grafo[nodo][vecino] = distancia
    "A": {"B": 4, "C": 1},
    "B": {"A": 4, "C": 2, "D": 5},
    "C": {"A": 1, "B": 2, "D": 8},
    "D": {"B": 5, "C": 8},
}


def bfs(grafo, inicio):                                  # por niveles, usa cola
    vistos, cola, orden = {inicio}, deque([inicio]), []
    while cola:
        n = cola.popleft()
        orden.append(n)
        for v in grafo[n]:
            if v not in vistos:
                vistos.add(v)
                cola.append(v)
    return orden


def dfs(grafo, n, vistos=None):                          # en profundidad, usa recursión
    vistos = [] if vistos is None else vistos
    vistos.append(n)
    for v in grafo[n]:
        if v not in vistos:
            dfs(grafo, v, vistos)
    return vistos


def dijkstra(grafo, inicio):                             # rutas mínimas, pesos >= 0
    dist, cola = {inicio: 0}, [(0, inicio)]
    while cola:
        d, n = heapq.heappop(cola)
        if d > dist[n]:
            continue
        for v, peso in grafo[n].items():
            if d + peso < dist.get(v, float("inf")):
                dist[v] = d + peso
                heapq.heappush(cola, (dist[v], v))
    return dist


def bellman_ford(grafo, inicio):                         # admite pesos negativos
    dist = {n: float("inf") for n in grafo}
    dist[inicio] = 0
    aristas = [(a, b, p) for a in grafo for b, p in grafo[a].items()]
    for _ in range(len(grafo) - 1):
        for a, b, p in aristas:
            dist[b] = min(dist[b], dist[a] + p)
    if any(dist[a] + p < dist[b] for a, b, p in aristas):
        raise ValueError("hay un ciclo negativo")
    return dist


def floyd_warshall(grafo):                               # todas contra todas, O(n³)
    d = {a: {b: 0 if a == b else grafo[a].get(b, float("inf")) for b in grafo} for a in grafo}
    for k in grafo:
        for i in grafo:
            for j in grafo:
                d[i][j] = min(d[i][j], d[i][k] + d[k][j])
    return d


def a_estrella(mapa, inicio, meta):                      # ruta en un mapa; '#' es pared
    def estimado(p):
        return abs(p[0] - meta[0]) + abs(p[1] - meta[1])
    cola, costo = [(estimado(inicio), inicio)], {inicio: 0}
    while cola:
        _, (f, c) = heapq.heappop(cola)
        if (f, c) == meta:
            return costo[meta]
        for v in ((f + 1, c), (f - 1, c), (f, c + 1), (f, c - 1)):
            if not (0 <= v[0] < len(mapa) and 0 <= v[1] < len(mapa[0])) or mapa[v[0]][v[1]] == "#":
                continue
            nuevo = costo[f, c] + 1
            if nuevo < costo.get(v, float("inf")):
                costo[v] = nuevo
                heapq.heappush(cola, (nuevo + estimado(v), v))
    return None


def kruskal(grafo):                                      # árbol de expansión mínima
    uf = UnionFind(grafo)
    aristas = sorted((p, a, b) for a in grafo for b, p in grafo[a].items() if a < b)
    return [(a, b, p) for p, a, b in aristas if uf.unir(a, b)]


def prim(grafo, inicio):                                 # peso del árbol mínimo
    vistos, total, cola = set(), 0, [(0, inicio)]
    while cola:
        peso, n = heapq.heappop(cola)
        if n in vistos:
            continue
        vistos.add(n)
        total += peso
        for v, p in grafo[n].items():
            heapq.heappush(cola, (p, v))
    return total


def orden_topologico(requisitos):                        # {curso: [cursos previos]}
    faltan = {c: len(previos) for c, previos in requisitos.items()}
    cola, orden = deque(c for c, n in faltan.items() if n == 0), []
    while cola:
        hecho = cola.popleft()
        orden.append(hecho)
        for c, previos in requisitos.items():
            if hecho in previos:
                faltan[c] -= 1
                if faltan[c] == 0:
                    cola.append(c)
    if len(orden) != len(requisitos):
        raise ValueError("hay una dependencia circular")
    return orden


# ---------- Técnicas de diseño ----------
def par_fuerza_bruta(a, suma):                           # prueba todo: O(n²)
    for i in range(len(a)):
        for j in range(i + 1, len(a)):
            if a[i] + a[j] == suma:
                return a[i], a[j]
    return None


def par_dos_punteros(a, suma):                           # lista ordenada: O(n)
    i, j = 0, len(a) - 1
    while i < j:
        s = a[i] + a[j]
        if s == suma:
            return a[i], a[j]
        if s < suma:
            i += 1
        else:
            j -= 1
    return None


def potencia(base, n):                                   # divide y vencerás: O(log n)
    if n == 0:
        return 1
    mitad = potencia(base, n // 2)
    return mitad * mitad * (base if n % 2 else 1)


def vuelto_voraz(monto, monedas):                        # greedy: siempre la mayor posible
    salida = []
    for m in sorted(monedas, reverse=True):
        while monto >= m:
            salida.append(m)
            monto -= m
    return salida if monto == 0 else None


def vuelto_dinamico(monto, monedas):                     # programación dinámica: el óptimo
    mejor = [[]] + [None] * monto
    for x in range(1, monto + 1):
        opciones = [mejor[x - m] + [m] for m in monedas if m <= x and mejor[x - m] is not None]
        mejor[x] = min(opciones, key=len, default=None)
    return mejor[monto]


@lru_cache(maxsize=None)
def fib_memo(n):                                         # memorización
    return n if n < 2 else fib_memo(n - 1) + fib_memo(n - 2)


def reinas(n):                                           # backtracking: probar y retroceder
    def colocar(cols):
        fila = len(cols)
        if fila == n:
            return cols
        for c in range(n):
            if all(c != k and abs(c - k) != fila - f for f, k in enumerate(cols)):
                solucion = colocar(cols + [c])
                if solucion:
                    return solucion
        return None
    return colocar([])


def mayor_suma_ventana(a, k):                            # ventana deslizante: O(n)
    suma = mejor = sum(a[:k])
    for i in range(k, len(a)):
        suma += a[i] - a[i - k]
        mejor = max(mejor, suma)
    return mejor


def parte_algoritmos():
    datos = [29, 3, 170, 45, 3, 90, 8]
    ordenados = sorted(datos)

    titulo("3A. BÚSQUEDA")
    ver("Datos ordenados", ordenados)
    ver("Lineal: posición de 45", busqueda_lineal(ordenados, 45))
    ver("Binaria: posición de 45", busqueda_binaria(ordenados, 45))

    titulo("3B. ORDENAMIENTO")
    ver("Original", datos)
    for f in (burbuja, seleccion, insercion, merge_sort, quick_sort,
              heap_sort, counting_sort, radix_sort):
        ver(f.__name__, f(datos))

    titulo("3C. GRAFOS")
    arbol = {"A": "BC", "B": "DE", "C": "F", "D": "", "E": "", "F": ""}
    ver("BFS (nivel por nivel)", bfs(arbol, "A"))
    ver("DFS (rama por rama)", dfs(arbol, "A"))
    ver("Dijkstra desde A", dijkstra(GRAFO, "A"))
    ver("Bellman-Ford desde A", bellman_ford(GRAFO, "A"))
    ver("Floyd-Warshall, D a A", floyd_warshall(GRAFO)["D"]["A"])
    ver("A*: pasos en el mapa", a_estrella(["..#.", "..#.", "...."], (0, 0), (0, 3)))
    ver("Kruskal", kruskal(GRAFO))
    ver("Prim: peso total", prim(GRAFO, "A"))
    ver("Orden topológico", orden_topologico(
        {"Web": ["HTML", "JS"], "JS": ["HTML"], "HTML": []}))

    titulo("3D. TÉCNICAS DE DISEÑO")
    ver("Fuerza bruta (suman 53)", par_fuerza_bruta(ordenados, 53))
    ver("Dos punteros (suman 53)", par_dos_punteros(ordenados, 53))
    ver("Divide y vencerás: 2^30", potencia(2, 30))
    ver("Voraz: 6 con 1, 3 y 4", f"{vuelto_voraz(6, [1, 3, 4])}  <- no es el mejor")
    ver("Dinámica: 6 con 1, 3 y 4", f"{vuelto_dinamico(6, [1, 3, 4])}  <- el mejor")
    ver("Memorización: fib(80)", fib_memo(80))
    ver("Backtracking: 8 reinas", reinas(8))
    ver("Ventana deslizante (k=3)", mayor_suma_ventana([2, 1, 5, 1, 3, 2], 3))


if __name__ == "__main__":
    partes = {"1": parte_control, "2": parte_datos, "3": parte_algoritmos}
    elegida = sys.argv[1] if len(sys.argv) > 1 else None
    if elegida in partes:
        partes[elegida]()
    elif elegida is None:
        for parte in partes.values():
            parte()
    else:
        print("Usa 1 (control), 2 (datos) o 3 (algoritmos), o nada para ver todo.")

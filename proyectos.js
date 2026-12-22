/*
  LISTA DE PROYECTOS DE LA PORTADA

  Para agregar uno nuevo:
    1. Guarda tu página en la carpeta "proyectos", por ejemplo proyectos/galaxia.html
    2. Copia un bloque { ... }, de aquí abajo, pégalo y cambia sus datos
    3. git add -A && git commit -m "Agrega galaxia" && git push

  id       Nombre corto para el enlace, sin espacios ni tildes: tusitio/#galaxia
  nombre   Lo que se lee en la portada
  detalle  Una frase que lo explique
  hecho    Con qué está hecho
  archivo  Ruta de la página .html
  codigo   (opcional) archivo del repositorio que abre el enlace "Ver código"
*/
const REPOSITORIO = "https://github.com/seridem06/guerra_solitaria/blob/master/";

const PROYECTOS = [
  {
    id: "dragon",
    nombre: "Dragón",
    detalle: "Un dragón de luz que persigue tu cursor. Mantén pulsado para lanzar su aliento.",
    hecho: "JavaScript y Canvas",
    archivo: "proyectos/dragon.html",
    codigo: "proyectos/dragon.html",
  },
  {
    id: "flor",
    nombre: "Flor cósmica",
    detalle: "Miles de partículas forman una flor en 3D. Arrástrala para girarla.",
    hecho: "Python, y WebGL para la web",
    archivo: "proyectos/flor.html",
    codigo: "flor_001.py",
  },
  {
    id: "algoritmos",
    nombre: "Algoritmos",
    detalle: "21 algoritmos de Python animados paso a paso, con la línea de código que se ejecuta.",
    hecho: "Python explicado con JavaScript",
    archivo: "proyectos/algoritmos.html",
    codigo: "estructuras_python.py",
  },
];

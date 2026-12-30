<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-es-dark.svg">
  <img src="assets/banner-es-light.svg" width="840" alt="Un procesador 8086 con la tapa levantada, visto desde arriba. Adentro hay cinco salas con gente trabajando: un laboratorio de visión, un pórtico de acero, una pared de lockers, un registro hecho con lámparas y una silla al lado de tres copas">
</picture>

Soy Mateo Beneyto. Estoy terminando Ingeniería en Sistemas de Información en la UTN Resistencia y soy becario de investigación en visión artificial en el CInApTIC, el centro de investigación aplicada en TIC de la facultad. Escribo software que calcula estructuras, y desarmo computadoras para ver cómo calculan.

El edificio de arriba es un 8086 sin la tapa. Cada sala es algo en lo que trabajo, y esta página las recorre.

[mateobeneyto@gmail.com](mailto:mateobeneyto@gmail.com) · [LinkedIn](https://www.linkedin.com/in/mateo-beneyto/) · [Read in English](README.md)

<table>
<tr><td><b>Premios</b></td><td>Second Prize en la final global de la Huawei ICT Competition, después del primer puesto en Argentina y en Latinoamérica y el Caribe</td></tr>
<tr><td><b>Investigación</b></td><td>Tres becas desde 2024 y tres papers sobre medición de granos de arroz</td></tr>
<tr><td><b>Docencia</b></td><td>Ayudante de segunda en la cátedra de Arquitectura de Computadoras de la UTN Resistencia</td></tr>
<tr><td><b>Ahora</b></td><td>Semillas de algodón en el CInApTIC, LockIT! como proyecto final de carrera, y Nodux</td></tr>
<tr><td><b>Lenguajes</b></td><td>Sobre todo Python y TypeScript, desde el núcleo numérico hasta la interfaz</td></tr>
</table>

## Investigación

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/vision-es-dark.svg">
  <img src="assets/vision-es-light.svg" width="840" alt="Una línea de producción en tres partes. En 2024, sensores en un paciente y en plantas. En 2025, una cámara mide granos de arroz sobre una cinta. En 2026, un celular fotografía semillas de algodón">
</picture>

| Año | Mi beca en el CInApTIC |
|---|---|
| 2026 | Caracterización morfológica y clasificación de semillas de algodón |
| 2025 | Modelado morfológico, reconocimiento y clasificación de granos de arroz postcosecha |
| 2024 | Diseño de modelos inteligentes de IoT aplicados a salud y ambiente |

Las dos últimas son de visión artificial con software libre y hardware de bajo costo. Del trabajo con arroz salieron tres papers en 2025:

- [Desafíos técnicos en el proceso de medición de granos de arroz](https://doi.org/10.33414/ajea.1999.2026), JCSA. Primer autor.
- [Implementación multiplataforma](https://doi.org/10.33414/ajea.2085.2026), CoNaIISI. Coautor.
- [Reconocimiento morfológico de granos de arroz](https://hdl.handle.net/20.500.12272/14655), Simposio Latinoamericano de Educación, Tecnología y Ciencia. Coautor. Mide con un error de 0,3 % contra un calibre.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/talk-es-dark.svg">
  <img src="assets/talk-es-light.svg" width="840" alt="Una charla con la sala llena. Las diapositivas encuentran los granos de arroz, miden uno con un calibre, y el público se para al final">
</picture>

Ese último trabajo ganó además la **mejor exposición de Resistencia** en el simposio.

## Premios

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/awards-es-dark.svg">
  <img src="assets/awards-es-light.svg" width="840" alt="Un equipo de tres sube una escalera con tres copas que giran: primero en Argentina, primero en Latinoamérica y el Caribe, y Second Prize en la final global de Shenzhen, donde levantan la copa. Alrededor hay servidores, reflectores, fotógrafos y los otros equipos agitando banderas">
</picture>

Competí en la categoría Computing de la Huawei ICT Competition 2024–2025 con el equipo de la UTN Resistencia. La categoría trata sobre los servidores de Huawei: el sistema operativo openEuler, la base de datos openGauss y los procesadores Kunpeng.

| Etapa | Resultado |
|---|---|
| Argentina | 1.er puesto |
| Latinoamérica y el Caribe | 1.er puesto |
| Final global, Shenzhen, mayo de 2025 | **Second Prize** ([resultados oficiales](https://www.huawei.com/minisite/ict-competition-2024-2025-global/en/award.html)) |

La final global reunió a [179 equipos de 48 países](https://www.huawei.com/en/news/2025/5/talent-ict), en una temporada con más de 210.000 participantes.

## Proyectos

### Nodux

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nodux-es-dark.svg">
  <img src="assets/nodux-es-light.svg" width="840" alt="Un pórtico de acero de tres pisos empujado por gatos. Primero se deforma, con una diferencia máxima de 0,030 % entre Nodux y SAP2000. Después las barras se pintan según cuánta resistencia usan, y 11 de 39 no verifican. Con los perfiles que elige Nodux verifican las 39, con 578 kg menos de acero">
</picture>

Análisis de estructuras en 3D, en el navegador y en el escritorio, hecho por un equipo de dos. Modelás una estructura, la cargás y obtenés la deformada. Después Nodux verifica los esfuerzos de cada barra según la norma y te ayuda a dimensionarla.

El pórtico de arriba pasa por los tres pasos. Se deforma como lo calcula Nodux, y SAP2000 da lo mismo con una diferencia de hasta 0,03 %. En la verificación fallan 11 de sus 39 barras. Entonces Nodux elige perfiles nuevos, y verifican las 39 con 578 kg menos de acero.

<table>
<tr><td><b>Análisis</b></td><td>Lineal, P-Delta y método de análisis directo, además de losas</td></tr>
<tr><td><b>Viento</b></td><td>CIRSOC 102, más un túnel de viento numérico (lattice Boltzmann)</td></tr>
<tr><td><b>Verificación</b></td><td>Cada barra según CIRSOC 301 y 303: tracción, pandeo, flexión, corte y todo combinado</td></tr>
<tr><td><b>Dimensionado</b></td><td>Busca en los catálogos los perfiles más livianos que verifican, por barra o por grupo, y calcula columnas armadas</td></tr>
<tr><td><b>Intercambio</b></td><td>IFC, DXF, DWG y SketchUp, e informes en PDF</td></tr>
<tr><td><b>Escritorio</b></td><td>Python, NumPy, SciPy, PySide6, PyVista</td></tr>
<tr><td><b>Web</b></td><td>FastAPI, Next.js, React Three Fiber, Supabase</td></tr>
<tr><td><b>Tests</b></td><td>Casi 800</td></tr>
</table>

### Arquitectura de Computadoras

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/course-es-dark.svg">
  <img src="assets/course-es-light.svg" width="840" alt="Una computadora como un edificio de cinco pisos con gente trabajando. El bit tiene 14 temas, la compuerta 13, el procesador 42, el programa 7 y el mundo de afuera 13. Una señal sube desde el primer piso hasta el último, y las lámparas de la planta baja escriben MATEO en ASCII">
</picture>

Soy ayudante de segunda en la cátedra de Arquitectura de Computadoras de la UTN Resistencia, y por eso hice [**arquitectura-utnfrre.vercel.app**](https://arquitectura-utnfrre.vercel.app). Es un proyecto personal, sin afiliación con la universidad.

Lleva los apuntes de la materia a un sitio donde cada tema se puede probar. Leés cómo se simplifica una función y, en la misma página, tocás el mapa de Karnaugh y ves cambiar la expresión.

Va del bit a los periféricos, con 89 temas y 77 simuladores. Es gratis y no hay que instalar nada. Por acá conviene empezar:

<table>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/emu8086">Emulador del 8086</a></b></td><td>Ensambla y ejecuta tu código, con registros, memoria, pantalla y teclado</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/playground">Constructor de circuitos</a></b></td><td>Compuertas, flip-flops y buses, y un procesador que funciona y se puede abrir hasta ver sus compuertas</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/abacus">Abacus</a></b></td><td>La máquina con la que se enseña la materia, de a una microorden por vez</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/maquina">Lenguaje de máquina</a></b></td><td>Un diagrama de flujo que se traduce a binario y se ejecuta</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/sim/mealy">Diagramas de estados</a></b></td><td>Dibujás un autómata, le pasás una cinta y salen las ecuaciones del circuito</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/sim/karnaugh">Mapas de Karnaugh</a></b></td><td>Tocás las celdas y los grupos se arman solos</td></tr>
</table>

Un simulador que se equivoca enseña mal, así que pruebo los resultados contra algo independiente: 94.325 conversiones de base contra aritmética exacta, 57.306 códigos de Hamming con un error en cada posición, 14.632 mapas de Karnaugh contra su tabla de verdad y 596 mediciones de circuitos contra Logisim. El sitio está hecho con Astro, React, TypeScript, MDX y Tailwind.

### LockIT!

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lockit-es-dark.svg">
  <img src="assets/lockit-es-light.svg" width="840" alt="Un repartidor baja un paquete de una camioneta y lo deja en un locker inteligente. Más tarde el comprador abre la misma puerta con un código y se lo lleva">
</picture>

Una red de lockers inteligentes para que el repartidor y el comprador nunca tengan que esperarse. Es mi proyecto final de carrera, hecho por un equipo de cinco y todavía en desarrollo. Soy coautor y diseñé la app desde cero.

<table>
<tr><td><b>App</b></td><td>React Native y Expo, con un rol para compradores, otro para repartidores y otro para comercios</td></tr>
<tr><td><b>Plataforma</b></td><td>NestJS, Prisma, PostgreSQL</td></tr>
<tr><td><b>Lockers</b></td><td>Firmware propio, comunicado con la plataforma por MQTT y simulado en Wokwi</td></tr>
</table>

### Pandu

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pandu-es-dark.svg">
  <img src="assets/pandu-es-light.svg" width="840" alt="Una línea de producción. Alguien pide una silla de madera, un robot chico pasa el pedido, y la silla se modela, se pinta de roble y se fotografía al atardecer, mientras un plotter dibuja los planos">
</picture>

Un estudio adentro de SketchUp con el que se puede hablar. Pedís algo con tus palabras y aparece en el modelo que tenés abierto, a escala. De ahí salen sus materiales, un render fotorrealista y un juego de planos.

<table>
<tr><td><b>Asistente</b></td><td>Un chat que arma puertas, ventanas, paredes y escaleras con medidas reales, busca en el 3D Warehouse y calcula superficies y volúmenes. Cada pedido se deshace con un solo paso</td></tr>
<tr><td><b>Servidor MCP</b></td><td>80 herramientas, para que Claude o cualquier otro cliente MCP modele en el archivo abierto. Con ellas, Claude ya armó un dormitorio a partir de una foto</td></tr>
<tr><td><b>Generación 3D</b></td><td>Una frase o una imagen se vuelve un modelo de unas 150.000 caras en 2,3 minutos, con una RTX 3060 Ti de 8 GB</td></tr>
<tr><td><b>Renders</b></td><td>La vista se vuelve una foto. Después podés cambiarle la luz, repintar una zona, sumar un mueble desde una imagen o copiar el clima de otra foto</td></tr>
<tr><td><b>Materiales</b></td><td>Una frase o una foto se vuelve un material PBR sin uniones, con todos sus mapas</td></tr>
<tr><td><b>Planos CAD</b></td><td>Juegos numerados de plantas, cortes y planillas, con cotas y rótulo según normas IRAM, en DXF, DWG y PDF</td></tr>
<tr><td><b>Hecho con</b></td><td>Ruby dentro de SketchUp, Python, TRELLIS.2, Qwen-Image y ComfyUI, con más de 600 tests</td></tr>
</table>

### CrowdWisdom

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/crowd-es-dark.svg">
  <img src="assets/crowd-es-light.svg" width="840" alt="Un grupo discute sobre acciones, sus mensajes entran en una máquina que los puntúa, y al lado una ruleta elige acciones al azar. Una pantalla grande dibuja cuánto gana cada cartera de julio a diciembre de 2024: Reddit termina en 83 %, arriba del 47 % que promedian 200 carteras al azar y abajo del 106 % que necesitaba">
</picture>

¿Reddit puede predecir la bolsa? Un modelo de lenguaje que corre en nuestra computadora leyó unos 70.000 mensajes y noticias, y le puso un puntaje a lo que cada uno opinaba de una acción. Después, una cartera simulada compró cada día las tres mejor puntuadas entre las diez más nombradas. En el segundo semestre de 2024 ganó 83 %, y parecía que sí.

Entonces dejamos jugar al azar con las mismas reglas: 200 carteras que elegían a la suerte entre esas mismas diez acciones. Ganaron 47 % en promedio, y la más afortunada, 180 %. Con solo cuatro o cinco acciones a la vez, alcanza con que te toquen las que volaron, y ese semestre Rocket Lab subió 431 %, Palantir 199 % y Tesla 104 %.

Reddit superó al 91 % de las carteras al azar. La vara habitual es 95 %, así que no alcanza para decir que sí. La pantalla de arriba dibuja la carrera real.

<table>
<tr><td><b>Datos</b></td><td>Unas 70.000 menciones, 5.600 tickers y 3,4 millones de velas de precios</td></tr>
<tr><td><b>Hecho con</b></td><td>Un modelo de lenguaje local, TimescaleDB y cinco servicios en Docker</td></tr>
<tr><td><b>Presentado</b></td><td>Póster estudiantil en el CoNaIISI 2026</td></tr>
</table>

### Con compañeros

| Proyecto | Qué es | Mi parte |
|---|---|---|
| [DevOps_Practica](https://github.com/MaxDCoc/DevOps_Practica) | Subastas en vivo con NestJS, React y Redis | Integración continua y análisis de seguridad |
| [NetParking](https://github.com/MauricioCastro16/netparking-gestion-estacionamientos) | Gestión de estacionamientos en .NET 9, de un equipo de ocho | De principio a fin: casos de uso, diagramas de tablas, diseño de la base, el tablero y los informes PDF |
| [Tienda compartida](https://github.com/FRRe-DS/2026-03-TPI) | Una sola tienda en línea, con un servicio a cargo de cada equipo | Métricas, trazas y logs con OpenTelemetry, Grafana y Loki |
| [Bienal del Chaco](https://github.com/FRRe-DS/2024-06-TPI) | El sitio del evento de esculturas, donde el público vota escaneando códigos QR. SvelteKit y Express | La gestión de artistas, eventos y esculturas |
| [Trabajo de GIS](https://github.com/cazm0/gis_TPI) | Un mapa web con OpenLayers, GeoServer y PostGIS | Componentes del mapa, herramientas de medición y leyenda |
| DataLeak (privado) | Un pronóstico de demanda y un asistente que responde preguntas en SQL, de un equipo de seis | El pipeline de datos, con DuckDB y pandas |

## Herramientas

<table>
<tr><td><b>Lenguajes</b></td><td>Python, TypeScript, C#, Ruby, SQL, ensamblador 8086</td></tr>
<tr><td><b>Cálculo y visión</b></td><td>NumPy, SciPy, OpenCV, pandas, DuckDB</td></tr>
<tr><td><b>Servicios</b></td><td>FastAPI, NestJS, .NET 9, Express, MQTT</td></tr>
<tr><td><b>Datos</b></td><td>PostgreSQL, PostGIS, TimescaleDB, Redis, Supabase, Prisma</td></tr>
<tr><td><b>Web y móvil</b></td><td>React, Next.js, Astro, SvelteKit, React Native, Three.js</td></tr>
<tr><td><b>Escritorio y 3D</b></td><td>PySide6, PyVista, SketchUp</td></tr>
<tr><td><b>Operación</b></td><td>Docker, GitHub Actions, OpenTelemetry, Grafana, Loki, openEuler</td></tr>
</table>


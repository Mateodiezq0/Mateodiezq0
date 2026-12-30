<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-en-dark.svg">
  <img src="assets/banner-en-light.svg" width="840" alt="An 8086 processor with its lid lifted, seen from above. Inside there are five rooms with people at work: a vision lab, a steel frame, a wall of lockers, a register made of lamps, and a chair beside three trophies">
</picture>

I'm Mateo Beneyto. I'm finishing Information Systems Engineering at UTN Resistencia, in Argentina, and I'm a computer vision research fellow at CInApTIC, the faculty's applied ICT research centre. I write software that calculates structures, and I take computers apart to see how they calculate.

The building above is an 8086 with its lid off. Each room is something I work on, and this page walks through them.

[mateobeneyto@gmail.com](mailto:mateobeneyto@gmail.com) · [LinkedIn](https://www.linkedin.com/in/mateo-beneyto/) · [Leer en español](README.es.md)

<table>
<tr><td><b>Awards</b></td><td>Second Prize at the Huawei ICT Competition Global Final, after first place in Argentina and in Latin America and the Caribbean</td></tr>
<tr><td><b>Research</b></td><td>Three grants since 2024 and three papers on measuring rice grains</td></tr>
<tr><td><b>Teaching</b></td><td>Student teaching assistant (ayudante de segunda) in Computer Architecture at UTN Resistencia</td></tr>
<tr><td><b>Now</b></td><td>Cotton seeds at CInApTIC, LockIT! as my final degree project, and Nodux</td></tr>
<tr><td><b>Languages</b></td><td>Mostly Python and TypeScript, from the numerical core to the interface</td></tr>
</table>

## Research

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/vision-en-dark.svg">
  <img src="assets/vision-en-light.svg" width="840" alt="A production line in three parts. In 2024, sensors on a patient and on plants. In 2025, a camera measures rice grains on a belt. In 2026, a phone photographs cotton seeds">
</picture>

| Year | My grant at CInApTIC |
|---|---|
| 2026 | Describing and classifying cotton seeds by their shape |
| 2025 | Modelling, recognising and classifying rice grains after harvest |
| 2024 | Intelligent IoT models for health and the environment |

The last two are computer vision with open source software and low-cost hardware. The rice work led to three papers in 2025:

- [Technical challenges in measuring rice grains](https://doi.org/10.33414/ajea.1999.2026), JCSA. First author.
- [A multiplatform implementation](https://doi.org/10.33414/ajea.2085.2026), CoNaIISI. Co-author.
- [Morphological recognition of rice grains](https://hdl.handle.net/20.500.12272/14655), Latin American Symposium on Education, Technology and Science. Co-author. It measures within 0.3 % of a caliper.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/talk-en-dark.svg">
  <img src="assets/talk-en-light.svg" width="840" alt="A talk in front of a full room. The slides find the rice grains, measure one with a caliper, and the audience stands up at the end">
</picture>

The last one also won **best presentation in Resistencia** at the symposium.

## Awards

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/awards-en-dark.svg">
  <img src="assets/awards-en-light.svg" width="840" alt="A team of three climbs a staircase with three turning trophies: first in Argentina, first in Latin America and the Caribbean, and Second Prize at the Global Final in Shenzhen, where they lift the cup. Around them there are servers, spotlights, photographers and the other teams waving their flags">
</picture>

I competed in the Computing Track of the Huawei ICT Competition 2024–2025 with the UTN Resistencia team. The track is about Huawei's server stack: the openEuler operating system, the openGauss database and Kunpeng processors.

| Stage | Result |
|---|---|
| Argentina | 1st place |
| Latin America and the Caribbean | 1st place |
| Global Final, Shenzhen, May 2025 | **Second Prize** ([official results](https://www.huawei.com/minisite/ict-competition-2024-2025-global/en/award.html)) |

The Global Final brought together [179 teams from 48 countries](https://www.huawei.com/en/news/2025/5/talent-ict), in a season with more than 210,000 participants.

## Projects

### Nodux

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/nodux-en-dark.svg">
  <img src="assets/nodux-en-light.svg" width="840" alt="A three-storey steel frame pushed by jacks. First it sways, with Nodux and SAP2000 at most 0.030 % apart. Then its bars are coloured by how much of their strength they use, and 11 of 39 fail. With the profiles Nodux picks, all 39 pass with 578 kg less steel">
</picture>

3D structural analysis, in the browser and on the desktop, by a team of two. You model a structure, load it, and get its deformed shape and its forces. Then Nodux checks the stresses in every bar against the code and helps you size it.

The frame above goes through all three steps. It sways the way Nodux calculates it, and SAP2000 gives the same answer to within 0.03 %. In the check, 11 of its 39 bars fail. So Nodux picks new profiles, and all 39 pass with 578 kg less steel.

<table>
<tr><td><b>Analysis</b></td><td>Linear, P-Delta and direct analysis method, plus slabs</td></tr>
<tr><td><b>Wind</b></td><td>CIRSOC 102, plus a numerical wind tunnel (lattice Boltzmann)</td></tr>
<tr><td><b>Code check</b></td><td>Every bar against CIRSOC 301 and 303: tension, buckling, bending, shear, and all of them combined</td></tr>
<tr><td><b>Sizing</b></td><td>Searches the catalogues for the lightest profiles that pass, bar by bar or by group, and works out built-up columns</td></tr>
<tr><td><b>Exchange</b></td><td>IFC, DXF, DWG and SketchUp, and PDF reports</td></tr>
<tr><td><b>Desktop</b></td><td>Python, NumPy, SciPy, PySide6, PyVista</td></tr>
<tr><td><b>Web</b></td><td>FastAPI, Next.js, React Three Fiber, Supabase</td></tr>
<tr><td><b>Tests</b></td><td>Almost 800</td></tr>
</table>

### Arquitectura de Computadoras

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/course-en-dark.svg">
  <img src="assets/course-en-light.svg" width="840" alt="A computer as a five-storey building with people at work. The bit has 14 topics, the gate 13, the processor 42, the program 7 and the outside world 13. A signal climbs from the first floor to the last, and the lamps on the ground floor spell MATEO in ASCII">
</picture>

I'm a student teaching assistant in Computer Architecture at UTN Resistencia, and that is why I built [**arquitectura-utnfrre.vercel.app**](https://arquitectura-utnfrre.vercel.app). It is a personal project, not affiliated with the university.

It takes the course notes and turns them into a site where every topic can be tried out. You read how a function is simplified and, on the same page, touch the Karnaugh map and watch the expression change.

It goes from the bit to the peripherals, with 89 topics and 77 simulators. It is free, it is in Spanish, and there is nothing to install. These are good places to start:

<table>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/emu8086">8086 emulator</a></b></td><td>Assembles and runs your code, with registers, memory, screen and keyboard</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/playground">Circuit builder</a></b></td><td>Gates, flip-flops and buses, and a working processor that you can open down to its gates</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/abacus">Abacus</a></b></td><td>The machine the course is taught with, one micro-operation at a time</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/maquina">Machine language</a></b></td><td>A flowchart that turns into binary and runs</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/sim/mealy">State diagrams</a></b></td><td>Draw an automaton, feed it a tape, and get the equations of its circuit</td></tr>
<tr><td><b><a href="https://arquitectura-utnfrre.vercel.app/sim/karnaugh">Karnaugh maps</a></b></td><td>Touch the cells and the groups form on their own</td></tr>
</table>

A simulator that gets it wrong teaches it wrong, so I check the results against something independent: 94,325 base conversions against exact arithmetic, 57,306 Hamming codes with an error in every position, 14,632 Karnaugh maps against their truth tables, and 596 circuit measurements against Logisim. The site is built with Astro, React, TypeScript, MDX and Tailwind.

### LockIT!

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/lockit-en-dark.svg">
  <img src="assets/lockit-en-light.svg" width="840" alt="A courier takes a parcel from a van and leaves it in a smart locker. Later the buyer opens the same door with a code and takes it away">
</picture>

A network of smart lockers, so that the courier and the buyer never have to wait for each other. It is my final degree project, built by a team of five and still in progress. I'm a co-author, and I designed the app from scratch.

<table>
<tr><td><b>App</b></td><td>React Native and Expo, with one role each for buyers, couriers and shops</td></tr>
<tr><td><b>Platform</b></td><td>NestJS, Prisma, PostgreSQL</td></tr>
<tr><td><b>Lockers</b></td><td>Our own firmware, talking to the platform over MQTT and simulated in Wokwi</td></tr>
</table>

### Pandu

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pandu-en-dark.svg">
  <img src="assets/pandu-en-light.svg" width="840" alt="A production line. Somebody asks for a wooden chair, a small robot passes the order on, and the chair gets modelled, painted in oak and photographed at sunset, while a plotter draws the plans">
</picture>

A studio inside SketchUp that you can talk to. You ask for something in plain words and it appears in the model you have open, to scale. From there it gets its materials, a photorealistic render and a set of drawings.

<table>
<tr><td><b>Assistant</b></td><td>A chat that builds doors, windows, walls and stairs to real measurements, searches the 3D Warehouse, and works out areas and volumes. Each request is a single undo</td></tr>
<tr><td><b>MCP server</b></td><td>80 tools, so Claude or any other MCP client can model in the open file. Claude has already rebuilt a bedroom from a photo with them</td></tr>
<tr><td><b>3D generation</b></td><td>A sentence or a picture becomes a model of about 150,000 faces in 2.3 minutes, on an RTX 3060 Ti with 8 GB</td></tr>
<tr><td><b>Renders</b></td><td>The view becomes a photo. Then you can change the light, repaint one area, drop in a piece of furniture from a picture, or copy the mood of another photo</td></tr>
<tr><td><b>Materials</b></td><td>A sentence or a photo becomes a seamless PBR material, with all its maps</td></tr>
<tr><td><b>CAD drawings</b></td><td>Numbered sets of plans, sections and schedules, with dimensions and title block, following Argentina's IRAM standards, in DXF, DWG and PDF</td></tr>
<tr><td><b>Built with</b></td><td>Ruby inside SketchUp, Python, TRELLIS.2, Qwen-Image and ComfyUI, with over 600 tests</td></tr>
</table>

### CrowdWisdom

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/crowd-en-dark.svg">
  <img src="assets/crowd-en-light.svg" width="840" alt="People argue about stocks, their messages ride into a machine that scores them, and next to it a wheel picks stocks at random. A big screen draws what each portfolio gains from July to December 2024: Reddit ends at 83 %, above the 47 % average of 200 random portfolios and below the 106 % it needed">
</picture>

Can Reddit predict the stock market? A language model running on our own computer read about 70,000 messages and news items, and scored how each one felt about a stock. A simulated portfolio then bought the three best rated of the ten most mentioned, every day. In the second half of 2024 it gained 83 %, and it looked like a yes.

Then we let chance play by the same rules: 200 portfolios that picked at random from those same ten stocks. They gained 47 % on average, and the luckiest one 180 %. With only four or five stocks at a time, it takes little more than landing on the ones that soared, and that semester Rocket Lab went up 431 %, Palantir 199 % and Tesla 104 %.

Reddit did better than 91 % of the random portfolios. The usual bar is 95 %, so that is not enough to say yes. The screen above draws the real race.

<table>
<tr><td><b>Data</b></td><td>About 70,000 mentions, 5,600 tickers and 3.4 million price candles</td></tr>
<tr><td><b>Built with</b></td><td>A language model running locally, TimescaleDB, and five services in Docker</td></tr>
<tr><td><b>Presented</b></td><td>Student poster at CoNaIISI 2026</td></tr>
</table>

### With classmates

| Project | What it is | My part |
|---|---|---|
| [DevOps_Practica](https://github.com/MaxDCoc/DevOps_Practica) | Live auctions with NestJS, React and Redis | Continuous integration and security scans |
| [NetParking](https://github.com/MauricioCastro16/netparking-gestion-estacionamientos) | Parking management in .NET 9, by a team of eight | On it from start to finish: use cases, table diagrams, database design, the dashboard and the PDF reports |
| [Shared store](https://github.com/FRRe-DS/2026-03-TPI) | One online store, with each team running a service | Metrics, traces and logs with OpenTelemetry, Grafana and Loki |
| [Bienal del Chaco](https://github.com/FRRe-DS/2024-06-TPI) | The sculpture event's site, where visitors vote by scanning QR codes. SvelteKit and Express | Managing artists, events and sculptures |
| [GIS project](https://github.com/cazm0/gis_TPI) | A web map with OpenLayers, GeoServer and PostGIS | Map components, measuring tools and legend |
| DataLeak (private) | A demand forecast and an assistant that answers questions in SQL, by a team of six | The data pipeline, with DuckDB and pandas |

## Tools

<table>
<tr><td><b>Languages</b></td><td>Python, TypeScript, C#, Ruby, SQL, 8086 assembly</td></tr>
<tr><td><b>Numbers and vision</b></td><td>NumPy, SciPy, OpenCV, pandas, DuckDB</td></tr>
<tr><td><b>Services</b></td><td>FastAPI, NestJS, .NET 9, Express, MQTT</td></tr>
<tr><td><b>Data</b></td><td>PostgreSQL, PostGIS, TimescaleDB, Redis, Supabase, Prisma</td></tr>
<tr><td><b>Web and mobile</b></td><td>React, Next.js, Astro, SvelteKit, React Native, Three.js</td></tr>
<tr><td><b>Desktop and 3D</b></td><td>PySide6, PyVista, SketchUp</td></tr>
<tr><td><b>Operations</b></td><td>Docker, GitHub Actions, OpenTelemetry, Grafana, Loki, openEuler</td></tr>
</table>


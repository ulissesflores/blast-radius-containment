<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img src="assets/brand/banner-es-light.svg" alt="Contención del radio de explosión: En un modelo ilustrativo de 1.200 hosts, con 16 segmentos cae el 70,1% de los hosts en 9 épocas y el 3,4% si la propagación se detiene tras 3." width="900">
</picture>

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

**Un modelo reproducible de Monte Carlo de la propagación lateral del ransomware y de cuánto cambia la proporción de hosts comprometidos con cada medida por separado, la microsegmentación Zero Trust y una ventana de contención más corta, bajo parámetros supuestos.**

[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.20769939-blue.svg)](https://doi.org/10.5281/zenodo.20769939)
[![License: Apache-2.0](https://img.shields.io/badge/License-Apache_2.0-green.svg)](https://opensource.org/licenses/Apache-2.0)
[![Docs: CC BY 4.0](https://img.shields.io/badge/Docs-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Python 3.11+](https://img.shields.io/badge/Python-3.11%2B-3776AB.svg?logo=python&logoColor=white)](pyproject.toml)
[![CI](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml/badge.svg)](https://github.com/ulissesflores/blast-radius-containment/actions/workflows/ci.yml)
[![Reproducible](https://img.shields.io/badge/reproducible-SHA--256_manifest-success.svg)](./output/hash-chain.md)
[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ulissesflores/blast-radius-containment/blob/main/colab/replication.ipynb)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18566/badge)](https://www.bestpractices.dev/projects/18566)

</div>

> [!IMPORTANT]
> **Hallazgo.** En este modelo ilustrativo, acortar la ventana de contención de 9 a 3 épocas reduce la proporción media de hosts comprometidos más que dividir la red en 16 segmentos: del 100,0% al **5,1%**, frente a una reducción del 100,0% al **70,1%**. La
> ventana es un dato de entrada supuesto, no medido, y el modelo carece de detector: solo detiene la propagación tras
> `D` épocas.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img src="assets/brand/cards-es-light.svg" alt="Cuatro celdas: 100,0% de hosts comprometidos en una red plana cuando la propagación dura 9 épocas, 70,1% con 16 segmentos y 9 épocas, 5,1% en una red plana al detenerla tras 3 épocas y 3,4% con 16 segmentos y 3 épocas" width="900">
</picture>
</p>

Este repositorio **se inspira en** la información pública sobre el ataque de ransomware de 2024 contra
Change Healthcare. No representa esa red, no utiliza ningún dato suyo ni estima el impacto de
aquel incidente. Es un modelo estocástico **ilustrativo** cuyos parámetros son todos supuestos.
Es un modelo pequeño y determinista que se puede leer entero. Los resultados se regeneran a partir de una semilla fija, y
un manifiesto recoge los hashes del código fuente y de los archivos de resultados.

## Aportaciones

1. **Un modelo de propagación transparente**: un proceso de contacto susceptible-infectado por segmento
   con filtraciones de tráfico este-oeste bajo denegación predeterminada (`blast_radius.py`, especificación en
   [`docs/algorithm.md`](docs/algorithm.md)).
2. **Resultados que separan los dos controles**: 400.000 réplicas para tres escenarios principales,
   una matriz de detección que cruza segmentos y ventanas de contención y un análisis de sensibilidad
   de un factor a la vez ([`docs/findings.md`](docs/findings.md)). La matriz muestra que el efecto de cada
   control depende del valor del otro.
3. **Una comprobación de reproducibilidad al alcance de cualquiera**: un manifiesto SHA-256 que vincula el
   código fuente y los resultados numéricos ([`output/hash-chain.md`](output/hash-chain.md), véase *Integridad* más abajo).

## El modelo de un vistazo

```mermaid
flowchart LR
    A["1 host infectado<br/>(acceso inicial supuesto)"] --> B["cada host infectado<br/>realiza intentos laterales<br/>(intensidad deg por época)"]
    B --> C{"¿objetivo en el<br/>mismo segmento?"}
    C -- "dentro del segmento" --> D["compromiso con prob. p"]
    C -- "entre segmentos (denegación predeterminada)" --> E["cruce permitido con prob. f<br/>después compromiso con prob. p"]
    D --> F["actualiza los recuentos de infectados"]
    E --> F
    F -- "época &lt; D" --> B
    F -- "época = D (propagación detenida)" --> G["radio de explosión = infectados / N"]
```

`N` = hosts, `S` = segmentos, `deg` = intensidad de contacto lateral, `p` = probabilidad de compromiso al alcanzar el objetivo, `f` =
fracción de tráfico este-oeste permitida, `D` = épocas antes de detener la propagación. Una **época** es un
paso de propagación adimensional, no un día natural. `deg` es una intensidad, no un límite estricto:
en cada segmento el número de hosts comprometidos se sortea de forma independiente, por lo que un host infectado puede comprometer más de
`deg` hosts en una época (el 3,1% de 40.000 ejecuciones de una época superó los 6).

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img src="assets/brand/chart-es-light.svg" alt="16 segmentos: el radio de explosión medio según las épocas transcurridas antes de la contención es del 1,2% a las 2 épocas, 3,4% a las 3, 6,5% a las 4, 17,1% a las 6, 70,1% a las 9 y 99,1% a las 12" width="900">
</picture>
</p>

## Inicio rápido

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img src="assets/demo/verify-light.gif" alt="Grabación del terminal: las pruebas se superan y los hashes SHA-256 de blast_radius.py y run_all.py coinciden con los de output/hash-chain.md" width="900">
</picture>

**Google Colab (sin configuración):** abre la insignia de arriba o
[`colab/replication.ipynb`](colab/replication.ipynb). Incluye el modelo y vuelve a ejecutar las cuatro
celdas del hallazgo con 400.000 réplicas y semillas de 513 a 516, por lo que las medias coinciden con las
registradas en el repositorio con un margen aproximado de una décima de punto, no byte por byte.

**En local (Python 3.11 o posterior, como exige la versión fijada de NumPy):**

```bash
git clone https://github.com/ulissesflores/blast-radius-containment
cd blast-radius-containment
pip install -r requirements.txt
python -m pytest -q          # model tests + the README pictures and numbers
python run_all.py            # ~20 s -> output/results.json + figures
python make_provenance.py    # -> output/provenance.json + hash-chain.md
```

**Docker:**

```bash
docker build -t blast-radius .
docker run --rm blast-radius   # runs tests, the experiment and the provenance step
```

## Protocolo de replicación en cinco pasos

1. **Comprueba el código fuente**: ejecuta `shasum -a 256 blast_radius.py run_all.py` y compara con
   [`output/hash-chain.md`](output/hash-chain.md).
2. **Ejecuta las pruebas**: `python -m pytest -q`.
3. **Ejecuta el experimento**: `python run_all.py` (determinista, semilla 513).
4. **Regenera el manifiesto**: `python make_provenance.py`.
5. **Compara**: `chain_hash` debe permanecer idéntico. Solo la sección "Informational" (plataforma,
   versiones de bibliotecas, commit, hashes de las figuras) puede variar entre equipos.

> [!WARNING]
> Si cambia un archivo de código o de números cubierto por la cadena, cambia `chain_hash`. Una discrepancia significa que al menos una de las entradas es
> distinta; compara los hashes individuales del manifiesto para ver cuál.

## Integridad

`make_provenance.py` calcula un único **`chain_hash`**, un SHA-256 sobre un JSON canónico que contiene los
parámetros, los SHA-256 de cuatro archivos fuente (`blast_radius.py`, `run_all.py`,
`make_provenance.py`, `tests/test_blast_radius.py`) y los SHA-256 de dos salidas numéricas
(`results.json`, `raw_replicas.jsonl`). Los resultados numéricos son reproducibles bit a bit a partir de la semilla
con la versión fijada de NumPy, por lo que repetir la ejecución debería dar el mismo hash; otro formato de fin de línea
cambiaría los bytes. Es un **manifiesto de contenido**, no una
prueba de ejecución. No abarca el README, los documentos, el cuaderno, el Dockerfile ni los
metadatos. Los hashes de las figuras, la plataforma y el commit se registran pero se excluyen del hash porque
varían entre equipos. El hash publicado carece de anclaje externo y de sello de tiempo.
Quien desee una referencia independiente debe guardar una copia del hash publicado.

## Resultados

Cuatro celdas de la misma matriz de detección (40.000 réplicas cada una, semilla maestra 513):

| Radio de explosión medio | 9 épocas | 3 épocas |
|---|---|---|
| Red plana | 100,0% | 5,1% |
| 16 segmentos | 70,1% | 3,4% |

Las ejecuciones de 400.000 réplicas de tres de estas celdas dan un 100,0%, un 70,2% y un 3,5%, con intervalos de confianza del 95%
cuyas semiamplitudes son 0,001, 0,043 y 0,004 puntos. Estos intervalos describen el error de Monte Carlo
de la media simulada, condicionado a los parámetros. No dicen nada sobre la incertidumbre del modelo
ni de los parámetros. La matriz completa (de 2 a 12 épocas, de 1 a 64 segmentos) está en
[`output/results.json`](output/results.json); [`docs/findings.md`](docs/findings.md) recoge filas seleccionadas y las demás tablas.

Lectura de la matriz: en una red plana, detener la propagación tras 2 épocas da un 1,3%, por debajo del 3,4% con 16
segmentos al detenerla tras 3. Dividir en 16 segmentos baja más la media con 6 épocas, del
85,6% al 17,1%. La caída es de unos 30 puntos con 9 épocas, de 1,7 con 3 y de menos de 1 con 12, cuando casi todos los hosts ya han caído.

> [!NOTE]
> Más réplicas estrechan el intervalo en torno a la media simulada; no acercan el modelo a una red real. Para eso hacen
> falta otro modelo o parámetros medidos. [`ROADMAP.md`](ROADMAP.md) prevé un grafo explícito de hosts.

## Qué se afirma y qué no

**Se afirma.** Con los parámetros supuestos, en este modelo de campo medio, las medias son las de las celdas anteriores,
el orden (red plana, 16 segmentos a las 9 épocas, 16 segmentos a las 3 épocas) se mantiene en cada una de las
nueve filas del análisis de sensibilidad de un factor a la vez (seis perturbaciones y tres copias del caso base) y las cifras publicadas se regeneran a partir de la semilla.

**No se afirma.**

- Nada sobre una red o un incidente reales: ningún parámetro se ha calibrado con datos y el modelo
  no incluye detector, demora de respuesta ni fallo de aislamiento. "3 épocas" es el supuesto de que algo
  detiene la propagación tras 3 pasos. Etiquetas como detección basada en el comportamiento o EDR describen
  la motivación, no un componente del modelo.
- Que ambos controles se refuercen mutuamente: en la matriz, lo que aporta uno depende del valor del otro,
  y con una ventana de 3 épocas la segmentación aporta poco.
- Independencia de los parámetros: solo el orden se mantiene en el análisis de sensibilidad. A las 9 épocas,
  la media con 16 segmentos va del 24,4% al 95,4% y a las 3 épocas del 1,6% al 5,3%. No se ensayaron
  perturbaciones conjuntas ni cambios en la razón entre las duraciones de las ventanas.
- Que `cross` y `f` sean identificables por separado: solo su producto interviene en la dinámica.

**Limitaciones conocidas que requieren una nueva versión** (el manifiesto sella el código fuente y los resultados, véase
[ADR 4](docs/adr/0004-readme-and-brand-assets-outside-the-manifest.md)):

- Tamaños de segmento desiguales (cuando el número de segmentos no divide 1.200): la presión entre segmentos divide por el complemento del segmento de destino, mientras que una elección uniforme entre hosts fuera del segmento de origen usaría el tamaño del segmento de origen; la diferencia es de como máximo un host por segmento. El brote empieza en el segmento 0, un host mayor cuando hay resto.
- `raw_replicas.jsonl` contiene tres registros agregados (resumen e histograma de 50 intervalos), no las
  réplicas sin procesar.
- Las ocho pruebas de `tests/` comprueban el determinismo, los límites y la monotonía, no las medias publicadas.
  `assets/brand/` comprueba cifras seleccionadas del README en inglés y de las imágenes frente a
  `output/results.json`, y que las cinco ediciones llevan el mismo conjunto de cifras.
- Las celdas del mapa de calor (1 segmento, 9 épocas) y (2 segmentos, 2 épocas) comparten la semilla 529.

## Estructura

```text
blast-radius-containment/
├── blast_radius.py        # core model and experiments
├── run_all.py             # runs everything -> output/
├── make_provenance.py     # SHA-256 manifest
├── tests/                 # model tests (determinism, bounds, monotonicity)
├── assets/brand/          # README pictures drawn from output/results.json, with their tests
├── assets/demo/           # terminal recordings (vhs)
├── colab/                 # notebook that re-runs the four cells
├── docs/                  # algorithm.md, findings.md, ADRs, community files in 5 languages
├── output/                # results and figures (committed for audit)
├── Dockerfile · requirements.txt · pyproject.toml
└── CITATION.cff · .zenodo.json · codemeta.json
```

Los nombres de los archivos de figuras de `output/` están en portugués (`fig1_blast_distribuicao.png`, ...) y se
conservan tal cual. El manifiesto registra los hashes de las figuras como información, fuera de `chain_hash`.

## Documentación

- [`docs/algorithm.md`](docs/algorithm.md): especificación del modelo, pseudocódigo, parámetros, limitaciones.
- [`docs/findings.md`](docs/findings.md): tablas de resultados, sensibilidad, curva.
- [`output/hash-chain.md`](output/hash-chain.md): el manifiesto.
- [`ROADMAP.md`](ROADMAP.md): versión v2.0 prevista (topología con grafo explícito de hosts).

## Autoría

**Carlos Ulisses Flores** — Codex Hash Research Laboratory

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" alt="Codex Hash Research Laboratory" height="44">
</picture>

[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-blue.svg)](https://ulissesflores.com) ·
[Página de este repositorio](https://ulissesflores.com/es/repositorios/blast-radius-containment)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-green.svg)](http://lattes.cnpq.br/6905246706890561)

## Cita

> [!NOTE]
> La insignia utiliza el **DOI del concepto** (`10.5281/zenodo.20769939`), que remite a la última versión archivada. El
> **DOI de la versión** que figura abajo (`10.5281/zenodo.20769940`) es la versión 1.0.0, archivada antes de la corrección
> del tamaño de los segmentos; para citar los resultados corregidos, indica también el commit. Metadatos legibles por
> máquina: [`CITATION.cff`](CITATION.cff).

```bibtex
@software{flores_blast_radius_containment_2026,
  author       = {Flores, Carlos Ulisses},
  title        = {{Blast-Radius Containment: a reproducible Monte Carlo
                   model of ransomware lateral propagation under Zero
                   Trust microsegmentation}},
  year         = {2026},
  publisher    = {Zenodo},
  version      = {1.0.0},
  doi          = {10.5281/zenodo.20769940},
  url          = {https://doi.org/10.5281/zenodo.20769940},
  orcid        = {0000-0002-6034-7765}
}
```

## Licencia

Código (`blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/`, `assets/brand/*.py`) bajo
**Apache-2.0** ([`LICENSE`](LICENSE)). Documentación, figuras y resultados numéricos bajo
**CC BY 4.0** ([`LICENSES/`](LICENSES)). La marca del laboratorio queda fuera de ambas licencias
([`NOTICE`](NOTICE)).

## Referencias fundamentales

- Rose, S., Borchert, O., Mitchell, S. & Connelly, S. (2020). *Zero Trust Architecture* (NIST SP 800-207). https://doi.org/10.6028/NIST.SP.800-207
- Rais, R., Morillo, C., Gilman, E. & Barth, D. (2024). *Zero Trust Networks* (2nd ed.). O'Reilly.
- Anderson, R. J. (2020). *Security Engineering* (3rd ed.). Wiley.

Estas obras fundamentan la idea arquitectónica (denegación predeterminada del tráfico este-oeste, reutilización de credenciales).
Ninguna de ellas respalda un valor numérico del modelo.

## Nota de corrección

**2026-12-22.** La versión 1.0.0 calculaba el tamaño del segmento como `1200 // S`; 32 y 64 segmentos dejaban fuera 16 y 48 hosts. Con la corrección, las medias a 9 épocas pasan de 39,0% a 40,4% y de 15,6% a 17,6%. Las celdas de 1 y 16 segmentos no cambian. La versión archivada conserva el error. Véase [`ERRATA.md`](ERRATA.md).

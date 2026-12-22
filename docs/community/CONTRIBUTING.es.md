<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Cómo contribuir

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · **Español** · [Italiano](CONTRIBUTING.it.md) · [עברית](CONTRIBUTING.he.md)

Gracias por tu interés. Este es un repositorio de investigación cuyos números publicados están sellados, por lo que algunas reglas difieren de las de un proyecto común.

## Preparación

```bash
pip install -r requirements.txt   # Python 3.12 or newer; numpy is pinned for bit-reproducible results
pip install ruff   # only for the lint step of the gate
```

## Comprobaciones obligatorias

Cada cambio debe superar las siguientes comprobaciones (las mismas que ejecuta el CI):

```bash
python -m pytest -q && \
python run_all.py && \
python make_provenance.py && \
ruff check --select F .
```

## Reglas

1. **Cada número publicado se verifica mediante una prueba.** Si un número cambia, cambia la prueba y explica el motivo en el pull request. Una funcionalidad nueva (un script, una verificación, un análisis) llega con una prueba en `tests/`, añadida en el mismo pull request; el CI ejecuta la suite en cada pull request.
2. **Nunca edites un archivo congelado.** Congelados: `blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/test_blast_radius.py`, `output/`. Publica cualquier corrección en una fe de erratas con fecha o en una nueva versión, sin modificar el original.
3. **Comprueba el sello antes y después de tu cambio** con `python run_all.py && python make_provenance.py` (la línea `chain_hash` de `output/hash-chain.md` no debe cambiar). Archivos bajo el sello: 6, registrados en `output/provenance.json`. Bajo el sello: `blast_radius.py`, `run_all.py`, `make_provenance.py`, `tests/test_blast_radius.py`. Congelados solo por esta regla, así que un cambio ahí no haría fallar la comprobación: `output/` (archivos sellados: 2 de 9); `.github/` y los archivos de la comunidad quedan fuera de él; si un archivo sellado debe cambiar, dilo en el pull request, porque exige un sello nuevo y una versión nueva.
4. **Ningún dato privado.** Ninguna ruta personal, token ni correo electrónico privado; la única excepción son los metadatos públicos del autor.
5. **Las decisiones van en un ADR** (`docs/adr/`), numerado y fechado, nunca reescrito.

## Contribuciones bienvenidas

Un comando de la documentación que falla; una comprobación de integridad que falla en una copia sin modificar; un número publicado que no coincide con su salida; un problema de dependencias; un desacuerdo científico o editorial, como issue público.

## Pull requests

Describe qué cambió y por qué en pocas líneas. Mantén los commits pequeños; los mensajes de commit van en inglés, en imperativo, con un título de 50 caracteres como máximo. Los cambios llegan a `main` solo mediante un pull request que pase las comprobaciones del CI.

Al contribuir aceptas que tu contribución se licencia bajo Apache-2.0 para el código y CC-BY-4.0 para texto y datos, como indica `NOTICE`.

## Seguridad

Informa las vulnerabilidades en privado; consulta `SECURITY.md`.

La participación se rige por el [Código de Conducta](../../CODE_OF_CONDUCT.md).

#!/usr/bin/env python3
"""Backstop determinista de la documentacion del repositorio SDD (M-01, M-09, M-10, M-15, M-18, M-19, M-20, M-23, M-24, M-27, M-28, M-30, M-31, M-34, M-38, M-40, M-49, M-50).

Verifica presencia y forma, NO adecuacion: que cada documento autorado tenga
spec registrada, que las referencias existan y que las reglas del registro se
cumplan mecanicamente. Que una spec describa *bien* a su documento es juicio
humano y queda fuera del alcance de este script (mismo limite declarado por el
proyecto testigo en docs/SDD-ENFORCEMENT.md).

Dos checks son SEÑAL, no veredicto, y por eso emiten WARN: `ssot-collision` y
`sdd-check-fields` (M-09) marcan candidatos a duplicacion entre SSOTs para que un
humano los mire. Rozan el limite de arriba a proposito, pero no lo cruzan: no
afirman que haya duplicacion, solo que dos documentos se declaran dueños del
mismo tema. Ambos se validaron reproduciendo los dos casos reales que la Fase 11
corrigio, corriendolos contra el arbol anterior a esa fase.

`sdd-check-fields` se llamo `normative-block` hasta el 2026-08-23 (M-24). El
nombre viejo prometia la categoria entera —cualquier bloque normativo— y la
implementacion cubre una sola cosa: enumeraciones de los campos del bloque
`[SDD-Check]`. Reglas normativas reproducidas en prosa fuera de su SSOT no las
ve, y no hay hoy criterio mecanico de «bloque normativo» que permita ampliarlo
sin inundar de falsos positivos: toda referencia legitima menciona su tema.

El check `constitucion` (M-15) cierra el lazo sobre este mismo script: cada
principio de CONSTITUTION.md declara en `Verificador:` que checks lo cubren —o
`ninguno`— y el check falla si nombra uno que este script no emite. Los ids
validos se derivan de la fuente, no de una lista aparte que volveria a poder
divergir. Verifica que el verificador EXISTA, no que ALCANCE: al 2026-08-15
cubre cuatro de los siete principios, y los otros tres declaran `ninguno` a
proposito.

El check `clarificacion` (M-18) es el verificador del Principio VII: ningun
documento que el registro declara `Activo` conserva un `[NEEDS CLARIFICATION]`
abierto. Tiene dos limites declarados en su propio docstring —la forma que
distingue marcador de mencion, y los documentos exentos de spec, que no tienen
`estado` que consultar— y el segundo es un hueco conocido, no un descuido.

El check `gate` (M-19) es el heartbeat del propio enforcement: verifica que el
hook versionado `tools/githooks/pre-commit` exista, sea ejecutable y este
cableado por `core.hooksPath`. Sin el, este script sigue siendo lo que fue hasta
el 2026-08-15 —una verificacion que corre solo si alguien se acuerda—, que es
exactamente el modo de falla que el repositorio investiga (BACKLOG prioridad
alta #4). No puede detectar un `--no-verify`; si que el gate esta desconectado.

El check `metodo-historial` (M-20) es el verificador del Principio VI y el unico
que depende de git: solo corre en modo `--staged`, con el contexto de commit que
el gate le da. Verifica que un commit que toca metodo asiente una entrada nueva
y arriba en `historial/sdd.md`. Fuera de ese modo no dice nada, a proposito: el
backstop sigue siendo utilizable en un arbol sin git.

El check `backlog-metodo` (2026-10-06) es el tercero que emite WARN: mira que la
tabla de estado de `agenda/MEJORAS-METODO.md` coincida con sus secciones de
detalle y con los punteros a `historial/sdd.md`. Que el estado sea verdadero no
lo mira; ver su docstring.

El check `historial-rotacion` (M-30, 2026-10-07) es el cuarto que emite WARN:
avisa cuando el archivo vivo del historial abarca mas de un trimestre, que es
el momento de mover los anteriores a su tomo. Sin el, la rotacion dependeria de
que alguien se acordara.

El check `deuda-punteros` (2026-10-06) tambien corre solo con `--staged`: la
«Deuda abierta» de una entrada nueva del historial cita donde vive cada
pendiente —backlog, experimento o documento— en vez de describirlo.

El check `autotest` (M-34, 2026-10-06) corre la tabla de regresion de este mismo
script: cada caso muta una copia del arbol y exige exactamente los hallazgos
esperados. Corre solo con `--staged` y cuando el commit toca `tools/`, porque
tarda del orden de veinte segundos; a pedido, con `--autotest`. Lo complementa
`autotest-anclas` (M-49, 2026-10-07), que corre siempre: cada texto que un caso
reemplaza sigue existiendo en su documento, para que un commit que no toca
`tools/` no deje casos desactualizados en silencio.

El check `ruta-externa` (2026-10-05) hace cumplir la forma de cita de fuentes
externas de `CONVENCIONES.md`: ningun documento autorado, fuera de `historial/` y
`experimentos/`, cita una copia local —la carpeta local de fuentes o un
repositorio hermano— que solo existe en la maquina de quien escribio.

Regla para todo check, actual o nuevo (M-31): el verde MUST significar que el
check miro. Dos obligaciones, porque son las dos formas en que un check sale
limpio sin haber mirado:

1. Un insumo DERIVADO de otro documento —campos, filas, ids, fechas leidos de
   su forma— MUST fallar con ERROR cuando la derivacion no produce nada, en vez
   de degradar a no-op. Si el insumo vacio ya hace fallar todo por si solo
   (cero specs dejan cada documento sin cobertura), alcanza con eso.
2. El docstring de cada check MUST nombrar el alcance que efectivamente cubre,
   y lo que no cubre si el nombre lo sugiere. El nombre corto puede quedarse
   corto; el docstring no puede prometer de mas.

Una enumeracion copiada a mano de otro documento (`METODO_FILES`,
`EXEMPT_PATTERNS`) no es una derivacion y esta regla no la cubre: su limite se
declara junto a ella.

Uso (el nombre del interprete depende de la plataforma: `python`, `python3`
o `py -3`; en POSIX tambien `./tools/check_docs.py` por el shebang):

    <interprete> tools/check_docs.py            # ERROR y WARN, sale 1 si hay ERROR
    <interprete> tools/check_docs.py --strict   # WARN tambien hace salir 1
    <interprete> tools/check_docs.py --quiet    # solo el resumen
    <interprete> tools/check_docs.py --staged   # suma los checks con contexto de commit
    <interprete> tools/check_docs.py --autotest # solo la tabla de regresion del backstop

Sin dependencias externas: stdlib de Python 3.8+. Las rutas se resuelven contra
la raiz del repo, no contra el directorio de trabajo, asi que puede invocarse
desde cualquier lado.
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import stat
import subprocess
import sys
import tempfile
import unicodedata
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = "SPECS_REGISTRY.md"
REFERENCIAS = "REFERENCIAS.md"
PROTOCOLO = "AGENTS.md"
CONSTITUCION = "CONSTITUTION.md"
HISTORIAL = "historial/sdd.md"
# Tomos cerrados del historial (M-30): el archivo vivo conserva el trimestre en
# curso y los anteriores migran intactos a `historial/sdd-<periodo>.md`. Se
# descubren por patron, no por lista, para que nadie tenga que mantener un indice.
HISTORIAL_TOMOS = "sdd-*.md"
CONVENCIONES = "CONVENCIONES.md"
MEJORAS = "agenda/MEJORAS-METODO.md"

# Gate de commit versionado (M-19): ruta del hook y valor esperado de core.hooksPath.
HOOKS_DIR = "tools/githooks"
GATE = f"{HOOKS_DIR}/pre-commit"

# Piezas que son METODO (M-20). La enumeracion sale literal del Principio VI
# —«protocolo del asistente, registro de specs, convenciones de lexico y forma,
# catalogo de referencias, templates, esta constitucion»— mas `tools/`, porque un
# check ES metodo: cambiar el verificador de un principio cambia el metodo tanto
# como cambiar el principio. `agenda/` queda afuera a proposito: proponer una
# mejora todavia no es adoptarla, y el historial asienta adopciones. `historial/`
# tampoco dispara: es el destino, no el origen. `00-INDEX.md` es navegacion, no
# norma (M-40).
METODO_FILES = frozenset({PROTOCOLO, CONSTITUCION, REGISTRY, CONVENCIONES, REFERENCIAS, "CLAUDE.md"})
METODO_DIRS = ("templates/", "tools/")

# Directorios que nunca se auditan: material fuente externo y tooling.
SKIP_DIRS = ("fuentes-externas", "tools", ".git")

# Registros fechados que conservan la forma de cita y las rutas vigentes de su
# momento y no se reescriben (Principio V, CONVENCIONES.md §Citas a fuentes externas).
REGISTROS_FECHADOS = ("historial/", "experimentos/")

# Mapa unico de rutas retiradas por reorganizacion de directorios (M-50):
# ruta vieja -> ruta nueva (ambas POSIX desde la raiz). Dentro de
# REGISTROS_FECHADOS una ruta vieja se verifica contra su destino nuevo; fuera
# de ellas da ERROR [rutas-md]. Los directorios de primer nivel retirados salen
# de este mapa y se suman a REPO_DIRS para que una ruta vieja escrita desde la
# raiz no pase en silencio como «de otro repositorio».
RUTAS_RETIRADAS: dict[str, str] = {
    "comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md": "sdd-marco-comun/ESCENARIOS-QUE-JUSTIFICAN-SDD.md",
    "comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md": "sdd-marco-comun/ESTADISTICAS-TENDENCIAS-EVOLUCION.md",
    "comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md": "sdd-marco-comun/IMPLEMENTACION-INICIAL-CONTEXTO-ACTUAL.md",
    "comun/MARCO-COMPARATIVO-DOS-LINEAS.md": "sdd-marco-comun/MARCO-COMPARATIVO-DOS-LINEAS.md",
    "comun/PRESENTACION-SDD-DOCS.md": "sdd-para-documentacion-investigacion/PRESENTACION-SDD-DOCS.md",
    "comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md": "sdd-marco-comun/PROYECTOS-LIDERES-Y-FRAMEWORKS.md",
    "comun/SDD-ADAPTATIVO-VS-CASCADA.md": "sdd-marco-comun/SDD-ADAPTATIVO-VS-CASCADA.md",
    "docs-y-investigacion/00-INDEX.md": "sdd-para-documentacion-investigacion/00-INDEX.md",
    "docs-y-investigacion/ANALISIS-CASO-CAMPO-1.md": "sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-CASO-CAMPO-1.md",
    "docs-y-investigacion/ANALISIS-EDICION-COLABORATIVA-IA.md": "sdd-para-documentacion-investigacion/casos-y-estudios/ANALISIS-EDICION-COLABORATIVA-IA.md",
    "docs-y-investigacion/GUIA-INICIO-PROYECTO-INVESTIGACION.md": "sdd-para-documentacion-investigacion/GUIA-INICIO-PROYECTO-INVESTIGACION.md",
    "docs-y-investigacion/LINEAS-INVESTIGACION.md": "sdd-para-documentacion-investigacion/LINEAS-INVESTIGACION.md",
    "docs-y-investigacion/NECESIDADES-Y-METRICAS.md": "sdd-para-documentacion-investigacion/NECESIDADES-Y-METRICAS.md",
    "docs-y-investigacion/PLAN-PRUEBAS.md": "sdd-para-documentacion-investigacion/PLAN-PRUEBAS.md",
    "software/00-INDEX.md": "sdd-para-software/00-INDEX.md",
    "software/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md": "sdd-para-software/conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md",
    "software/COMPARATIVA-SPECKIT-VS-TESTIGO.md": "sdd-para-software/evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md",
    "software/CONVERGENCIA-IMPLEMENTACIONES-SDD.md": "sdd-para-software/evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md",
    "software/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md": "sdd-para-software/evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md",
    "software/LINEAS-INVESTIGACION.md": "sdd-para-software/LINEAS-INVESTIGACION.md",
    "software/NECESIDADES-Y-METRICAS.md": "sdd-para-software/NECESIDADES-Y-METRICAS.md",
    "software/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md": "sdd-para-software/evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md",
    "software/PLAN-PRUEBAS.md": "sdd-para-software/PLAN-PRUEBAS.md",
    "software/RELACION-FR-VS-SC-Y-COBERTURA.md": "sdd-para-software/conceptos-y-patrones/RELACION-FR-VS-SC-Y-COBERTURA.md",
    "software/RELACION-SPEC-VS-EPICA.md": "sdd-para-software/conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md",
    "software/SDD-EN-LEGACY-Y-BROWNFIELD.md": "sdd-para-software/conceptos-y-patrones/SDD-EN-LEGACY-Y-BROWNFIELD.md",
    "software/analisis/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md": "sdd-para-software/implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md",
    "software/analisis/ANALISIS-KIRO.md": "sdd-para-software/implementaciones-sdd/ANALISIS-KIRO.md",
    "software/analisis/ANALISIS-OPENSPEC.md": "sdd-para-software/implementaciones-sdd/ANALISIS-OPENSPEC.md",
    "software/analisis/ANALISIS-SDD-FIRST.md": "sdd-para-software/implementaciones-sdd/ANALISIS-SDD-FIRST.md",
    "software/analisis/ANALISIS-SPEC-KIT.md": "sdd-para-software/implementaciones-sdd/ANALISIS-SPEC-KIT.md",
    "software/analisis/ANALISIS-SUPERPOWERS.md": "sdd-para-software/implementaciones-sdd/ANALISIS-SUPERPOWERS.md",
    "software/analisis/ANALISIS-TESSL.md": "sdd-para-software/implementaciones-sdd/ANALISIS-TESSL.md",
}

# Directorios de primer nivel de ESTE repositorio (vigentes en disco mas los
# retirados declarados en RUTAS_RETIRADAS). Sirven para distinguir una ruta
# propia de una mencion a otro proyecto: el testigo tiene directorios homonimos
# (`docs/`, `specs/`, `memory/`) que no deben resolverse contra nuestro disco.
REPO_DIRS = frozenset(
    d.name for d in ROOT.iterdir() if d.is_dir() and not d.name.startswith(".")
) | frozenset(p.split("/")[0] for p in RUTAS_RETIRADAS if "/" in p)

# Exentos de spec propia por generarse desde un template del proyecto
# (SPECS_REGISTRY.md, seccion "Docs excluidos del registro").
#
# Es una copia a mano de esa seccion, no una derivacion: el criterio del
# registro no se reduce a una regla de ruta. Si el registro AMPLIA la exencion,
# `spec-coverage` lo nota (da ERROR sobre el documento nuevo); si la ACHICA, esta
# lista sigue eximiendo y nada avisa (M-31).
#
# El segmento intermedio es la carpeta por experimento (`a04-conducta-agente`,
# `b07-formato-hibrido`, ...), obligatoria desde 2026-08-22. La exencion sigue
# atada al prefijo del nombre de archivo, no a la carpeta: un documento autorado
# que viva dentro de una carpeta de experimento —un runbook `PRUEBA-*`, un
# resumen— no queda exento por estar ahi.
EXEMPT_PATTERNS = (
    re.compile(r"^experimentos/[^/]+/EXPERIMENTO-[^/]+\.md$"),
    re.compile(r"^experimentos/[^/]+/RESULTADO-EXPERIMENTO-[^/]+\.md$"),
)

VALID_SSOT_LEVEL = {"SSOT", "derivado", "operativo"}
VALID_ESTADO = {"Activo", "Borrador", "Deprecado"}

# Claves de bloque de spec: MUST aparecer solo dentro del registro.
SPEC_FIELD_LINE = re.compile(r"^\s*-\s+`(proposito|incluye|excluye|validacion|deriva_de|ssot_level)`\s*:")

EMOJI = re.compile(
    "[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F0FF\U00002B00-\U00002BFF]"
)

PRECEDENCE_CHAIN = ["CONSTITUTION.md", "SPECS_REGISTRY.md", "AGENTS.md"]

# Spans de codigo inline: dentro de ellos no hay links markdown, pero si rutas.
CODE_SPAN = re.compile(r"`([^`\n]+)`")

# Una ruta escrita en backticks: sin espacios, sin comodines, terminada en .md.
BACKTICK_PATH = re.compile(r"^[\w./-]+\.md$")

# Un id de check tal como se pasa a `rep.error()` / `rep.warn()`: el primer
# argumento literal, que en las llamadas multi-linea cae en el renglon siguiente.
CHECK_ID_CALL = re.compile(r"rep\.(?:error|warn)\(\s*\n?\s*\"([a-z-]+)\"")

# Marcador de ambiguedad abierta (M-18). La convencion vive en AGENTS.md
# §Disambiguacion: `[NEEDS CLARIFICATION: <pregunta>]`. Lo que distingue un
# marcador vivo de una mencion a la convencion es la pregunta: sin `:` y sin
# texto propio, es prosa que habla del instrumento.
CLARIFICACION = re.compile(r"\[NEEDS\s+CLARIFICATION\s*:([^\]]*)\]")

# Encabezado de principio en la constitucion: `### VII. Titulo`.
PRINCIPIO = re.compile(r"^###\s+([IVXLC]+)\.\s+(.+)$")

# Campo que declara con que se verifica un principio (M-15).
VERIFICADOR = re.compile(r"^-\s+\*\*Verificador:\*\*\s*(.+)$")

# Encabezado de entrada del historial: `## <titulo> (AAAA-MM-DD) — ESTADO` (M-20).
ENTRADA_HISTORIAL = re.compile(r"^##\s+.*\(\d{4}-\d{2}-\d{2}\)")

# Fecha de una entrada del historial, para ubicarla en su trimestre (M-30). Toma
# la primera fecha del parentesis, asi que un rango (`2026-07-11 → 2026-07-28`)
# cuenta por su inicio.
FECHA_ENTRADA = re.compile(r"^##\s+.*?\((\d{4}-\d{2})-\d{2}")

STOPWORDS = frozenset(
    "de del la el los las un una y o en por para con que su sus al es son no"
    " este esta esto sobre entre como cada".split()
)


class Report:
    def __init__(self) -> None:
        self.items: list[tuple[str, str, str, str]] = []

    def add(self, severity: str, check: str, where: str, msg: str) -> None:
        self.items.append((severity, check, where, msg))

    def error(self, check: str, where: str, msg: str) -> None:
        self.add("ERROR", check, where, msg)

    def warn(self, check: str, where: str, msg: str) -> None:
        self.add("WARN", check, where, msg)

    @property
    def errors(self) -> int:
        return sum(1 for i in self.items if i[0] == "ERROR")

    @property
    def warns(self) -> int:
        return sum(1 for i in self.items if i[0] == "WARN")


def docs() -> list[str]:
    """Todos los .md autorados del repo, en rutas relativas POSIX."""
    out = []
    for path in sorted(ROOT.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if rel.split("/")[0] in SKIP_DIRS:
            continue
        out.append(rel)
    return out


def read(rel: str) -> str:
    return (ROOT / rel).read_text(encoding="utf-8")


def parse_registry() -> dict[str, dict]:
    """Devuelve {path_declarado: {campo: valor}} leyendo los bloques del registro.

    Los campos multi-linea (`incluye`, `excluye`, `validacion`) guardan ademas sus
    viñetas bajo la clave `<campo>_items`, que `ssot-collision` necesita.
    """
    specs: dict[str, dict] = {}
    current: list[str] = []
    field = ""
    for line in read(REGISTRY).splitlines():
        if line.startswith("### "):
            current, field = [], ""
            continue
        m = re.match(r"^-\s+`path`:\s+`([^`]+)`", line)
        if m:
            current.append(m.group(1))
            specs.setdefault(m.group(1), {})
            field = ""
            continue
        m = re.match(r"^-\s+`([a-z_]+)`:\s*(.*)$", line)
        if m and current:
            field, value = m.group(1), m.group(2).strip()
            for p in current:
                specs[p][field] = value
            continue
        m = re.match(r"^\s{2,}-\s+(.+)$", line)
        if m and current and field:
            for p in current:
                specs[p].setdefault(field + "_items", []).append(m.group(1).strip())
            continue
        if not line.strip():
            field = ""
    return specs


REGISTRO_RUTA_TITULO = re.compile(r"[^\s`]+\.md")


def check_registro_encabezados(rep: Report) -> None:
    """Cada ruta que nombra el titulo de un bloque del registro es uno de sus `path` (M-38).

    `parse_registry()` toma la ruta del campo `path` y el titulo `### ` queda como
    decoracion, asi que nada leia el titulo. Hasta el 2026-10-07 siete escribian
    `docs-y-investigación/`, con tilde, un directorio que no existe: quien copiara
    el titulo escribia una ruta invalida. Un bloque que declara dos documentos los
    titula con los dos (`A y B`); cada uno se busca por separado.
    """
    titulo, linea, paths = "", 0, []

    def cerrar() -> None:
        for ruta in REGISTRO_RUTA_TITULO.findall(titulo):
            if paths and ruta not in paths:
                rep.error("registro-encabezado", f"{REGISTRY}:{linea}",
                          f"el titulo nombra `{ruta}`, que no es ninguno de sus `path`: {', '.join(paths)}")

    for n, line in enumerate(read(REGISTRY).splitlines(), 1):
        if line.startswith("#"):
            cerrar()
            titulo, linea, paths = (line[4:], n, []) if line.startswith("### ") else ("", 0, [])
            continue
        m = re.match(r"^-\s+`path`:\s+`([^`]+)`", line)
        if m and titulo:
            paths.append(m.group(1))
    cerrar()


def parse_ssot_table() -> list[tuple[str, list[str]]]:
    """Devuelve [(concepto, [paths SSOT])] leyendo la tabla SSOT del registro."""
    rows: list[tuple[str, list[str]]] = []
    inside = False
    for line in read(REGISTRY).splitlines():
        if line.startswith("## "):
            inside = line.startswith("## Tabla SSOT")
            continue
        if not inside or not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip("|").split("|")]
        if len(cells) < 3 or cells[0].startswith("-") or cells[0] == "Linea":
            continue
        rows.append((cells[1], re.findall(r"`([^`]+\.md)`", cells[2])))
    return rows


def tokens(text: str) -> set[str]:
    """Palabras significativas, sin tildes ni stopwords, para comparar temas."""
    plain = unicodedata.normalize("NFKD", text.lower())
    plain = "".join(c for c in plain if not unicodedata.combining(c))
    return {t for t in re.findall(r"[a-z0-9]+", plain) if len(t) > 2 and t not in STOPWORDS}


def is_exempt(rel: str) -> bool:
    return any(p.match(rel) for p in EXEMPT_PATTERNS)


def check_spec_coverage(rep: Report, specs: dict, all_docs: list[str]) -> None:
    """Todo doc autorado tiene spec, o cae en una exencion declarada."""
    for rel in all_docs:
        if rel not in specs and not is_exempt(rel):
            rep.error("spec-coverage", rel, "documento autorado sin spec registrada ni exencion declarada")
    for path in specs:
        if not (ROOT / path).exists():
            rep.error("spec-coverage", REGISTRY, f"la spec declara `{path}`, que no existe en disco")


def check_spec_fields(rep: Report, specs: dict) -> None:
    """Valores validos de ssot_level/estado y coherencia de deriva_de."""
    for path, fields in specs.items():
        level = fields.get("ssot_level", "").strip("`")
        if level and level not in VALID_SSOT_LEVEL:
            rep.error("spec-fields", path, f"ssot_level invalido: {level!r}")
        estado = fields.get("estado", "")
        if estado:
            token = re.match(r"`?([A-Za-zñáéíóú]+)`?", estado)
            if token and token.group(1) not in VALID_ESTADO:
                rep.error("spec-fields", path, f"estado invalido: {token.group(1)!r}")
        if level == "derivado" and "deriva_de" not in fields:
            rep.error("spec-fields", path, "ssot_level derivado sin campo deriva_de")
        origen = fields.get("deriva_de", "").strip().strip("`")
        if origen:
            if not (ROOT / origen).exists():
                rep.error("spec-fields", path, f"deriva_de apunta a `{origen}`, que no existe")
            elif origen == path:
                rep.error("spec-fields", path, "deriva_de apunta al propio documento (ciclo)")
            elif origen not in specs:
                rep.error("spec-fields", path, f"deriva_de apunta a `{origen}`, que no tiene spec registrada")
            else:
                origen_level = specs[origen].get("ssot_level", "").strip("`")
                if origen_level not in ("SSOT", "derivado"):
                    rep.error(
                        "spec-fields",
                        path,
                        f"deriva_de apunta a `{origen}` con ssot_level `{origen_level or '(vacio)'}` "
                        "(MUST ser SSOT o derivado)",
                    )
        if "proposito" not in fields:
            rep.warn("spec-fields", path, "spec sin campo proposito")
        casillas = [v for v in fields.get("validacion_items", []) if re.match(r"\[[ xX]\]", v)]
        if casillas:
            rep.error(
                "spec-fields",
                path,
                f"`validacion` con {len(casillas)} casilla(s) `[ ]`: son criterios permanentes, no tareas (M-35)",
            )


def check_deriva_cycles(rep: Report, specs: dict) -> None:
    """La cadena deriva_de no puede tener ciclos."""
    edges = {p: f["deriva_de"].strip().strip("`") for p, f in specs.items() if f.get("deriva_de")}
    for start in edges:
        seen, node = [start], edges[start]
        while node in edges:
            if node in seen:
                rep.error("deriva-cycle", start, f"ciclo de deriva_de: {' -> '.join(seen + [node])}")
                break
            seen.append(node)
            node = edges[node]


def check_links(rep: Report, all_docs: list[str]) -> None:
    """Links markdown internos a .md que existan.

    Ignora bloques de codigo y spans inline: ahi un `[texto](destino.md)` es la
    sintaxis citada como ejemplo, no un link. Las rutas escritas en backticks las
    verifica `check_backtick_md_paths`, que sabe resolverlas.
    """
    for rel in all_docs:
        base = os.path.dirname(rel)
        body = "\n".join(strip_code_fences(read(rel).splitlines()))
        body = CODE_SPAN.sub(" ", body)
        for m in re.finditer(r"\]\(([^)\s]+\.md)(#[^)]*)?\)", body):
            target = m.group(1)
            if target.startswith(("http://", "https://")):
                continue
            resolved = os.path.normpath(os.path.join(base, target)).replace("\\", "/")
            if rel.startswith(REGISTROS_FECHADOS) and resolved in RUTAS_RETIRADAS:
                resolved = RUTAS_RETIRADAS[resolved]
            if not (ROOT / resolved).exists():
                rep.error("links", rel, f"link roto: {target}")


def resolve_ref(rel: str, ref: str) -> tuple[str, bool]:
    """Resuelve una ruta citada en `rel`. Devuelve (ruta, verificable). Ver M-10, M-50.

    Tres casos: prefijo relativo explicito se resuelve contra el documento; primer
    segmento que es directorio de este repo (vigente o retirado en
    `RUTAS_RETIRADAS`), contra la raiz; cualquier otro primer segmento pertenece
    a otro repositorio y no se verifica.
    """
    if "fuentes-externas" in ref.split("/"):
        return ref, False
    if ref.startswith(("./", "../")):
        resolved = os.path.normpath(os.path.join(os.path.dirname(rel), ref)).replace("\\", "/")
        # Un `../` que sale de la raiz apunta a un repo hermano: no es nuestro.
        return resolved, not resolved.startswith("..")
    if ref.split("/")[0] in REPO_DIRS:
        return os.path.normpath(ref).replace("\\", "/"), True
    return ref, False


def check_backtick_md_paths(rep: Report, all_docs: list[str]) -> None:
    """Las rutas a un `.md` escritas en backticks existen (M-10, M-31, M-50).

    En este repositorio la mayoria de las referencias se escriben asi, no como link
    markdown, y hasta la Fase 11 nadie las verificaba. Un backtick sin barra es una
    mencion por nombre, no una ruta, y se ignora.

    Rutas retiradas (`RUTAS_RETIRADAS`, M-50): dentro de `historial/` y
    `experimentos/` una ruta retirada se verifica contra su destino nuevo (una cita
    vieja mal escrita sigue dando ERROR); fuera de esas dos carpetas toda ruta
    retirada da ERROR. Ademas se vigila la integridad del propio mapa (destino
    existente y origen retirado del disco).

    Alcance: SOLO rutas `.md` (`BACKTICK_PATH`). Una ruta a un `.py`, un `.sh` o un
    directorio no la mira nadie. Hasta el 2026-10-07 el check se llamaba `rutas` y
    prometia todas; ampliarlo exige antes una convencion para citar herramientas
    de otro repositorio, sin la cual las del proyecto testigo entran como falsos
    positivos (M-31).
    """
    for vieja, nueva in sorted(RUTAS_RETIRADAS.items()):
        if not (ROOT / nueva).exists():
            rep.error(
                "rutas-md",
                "tools/check_docs.py",
                f"RUTAS_RETIRADAS apunta a destino inexistente: `{vieja}` -> `{nueva}`",
            )
        if (ROOT / vieja).exists():
            rep.error(
                "rutas-md",
                "tools/check_docs.py",
                f"RUTAS_RETIRADAS declara `{vieja}`, que todavia existe en disco",
            )
    for rel in all_docs:
        en_fechado = rel.startswith(REGISTROS_FECHADOS)
        body = "\n".join(strip_code_fences(read(rel).splitlines()))
        for m in CODE_SPAN.finditer(body):
            ref = m.group(1).strip()
            if "/" not in ref or not BACKTICK_PATH.match(ref):
                continue
            resolved, verifiable = resolve_ref(rel, ref)
            if not verifiable:
                continue
            if resolved in RUTAS_RETIRADAS:
                if en_fechado:
                    destino = RUTAS_RETIRADAS[resolved]
                    if not (ROOT / destino).exists():
                        rep.error("rutas-md", rel, f"ruta retirada con destino inexistente: {ref} -> {destino}")
                else:
                    rep.error(
                        "rutas-md",
                        rel,
                        f"ruta retirada (ahora `{RUTAS_RETIRADAS[resolved]}`): {ref}",
                    )
                continue
            if not (ROOT / resolved).exists():
                rep.error("rutas-md", rel, f"ruta inexistente: {ref}")


# Registro fechado: describe lo que se hizo con la forma de cita de su momento y
# no se reescribe (Principio V), asi que `ruta-externa` no lo mira.
RUTA_EXTERNA_EXENTOS = REGISTROS_FECHADOS
MD_LINK_TARGET = re.compile(r"\]\(([^)\s]+)\)")
# Ruta escrita en prosa, sin backticks ni link: lo unico que la delata es la forma.
PROSA_RUTA = re.compile(r"(?:\.\./)+[\w.-]+/[^\s)`»,;]*|[^\s(`«]*fuentes-externas/[^\s)`»,;]*")
# `<repo>:<ruta>` o `<repo>@<commit>:<ruta>`. La ruta MUST tener barra o extension:
# sin eso, `path:line` o `campo:valor` serian falsos positivos.
CITA_REPO = re.compile(r"^([A-Za-z][\w.-]*)(?:@[0-9a-f]{6,})?:([^\s:]*(?:/[^\s:]*|\.\w+))$")
GITHUB_REPO = re.compile(r"https://github\.com/[\w.-]+/([\w.-]+?)(?:\.git)?(?=[\s)>]|$)", re.MULTILINE)
HERMANOS_MARCA = "Repositorios hermanos admitidos:"


def repos_admitidos(rep: Report) -> set[str]:
    """Repos que una cita `<repo>:<ruta>` puede nombrar, derivados de la fuente.

    Los externos salen de las URLs de GitHub de REFERENCIAS.md; los hermanos, de la
    linea de CONVENCIONES.md que los enumera. Ninguna lista vive aca: una copia
    podria divergir. Si la linea de hermanos desaparece, falla cerrado.
    """
    repos = set(GITHUB_REPO.findall(read(REFERENCIAS)))
    texto = re.sub(r"\s+", " ", read(CONVENCIONES))
    if HERMANOS_MARCA not in texto:
        rep.error("ruta-externa", CONVENCIONES, f"falta la linea «{HERMANOS_MARCA}»")
        return repos
    tramo = texto.split(HERMANOS_MARCA, 1)[1].split(". ", 1)[0]
    return repos | set(re.findall(r"`([\w.-]+)`", tramo))


def check_ruta_externa(rep: Report, all_docs: list[str]) -> None:
    """Ninguna cita apunta a una copia local de una fuente externa.

    Una ruta a la carpeta local de fuentes o a un repositorio hermano (`../` que
    sale de la raiz) solo existe en la maquina de quien escribio: nadie mas la
    resuelve. La forma admitida es `<repo>:<ruta>` (`CONVENCIONES.md` §Citas a
    fuentes externas), y el `<repo>` MUST estar en `REFERENCIAS.md` o en la lista
    de hermanos. A diferencia de `rutas-md`, mira cualquier extension y tambien
    directorios, porque lo que falla no es que el destino no exista sino que este
    fuera del repositorio. En prosa sin backticks ve solo las dos formas que se
    delatan solas —`../` y la carpeta local de fuentes—; una ruta absoluta o
    una que no empiece asi pasa.
    """
    admitidos = repos_admitidos(rep)
    for rel in all_docs:
        if rel.startswith(RUTA_EXTERNA_EXENTOS):
            continue
        body = "\n".join(strip_code_fences(read(rel).splitlines()))
        spans = [m.group(1).strip() for m in CODE_SPAN.finditer(body)]
        prosa = MD_LINK_TARGET.sub(" ", CODE_SPAN.sub(" ", body))
        refs = spans + [m.group(1) for m in MD_LINK_TARGET.finditer(CODE_SPAN.sub(" ", body))]
        refs += PROSA_RUTA.findall(prosa)
        for ref in refs:
            if ref.startswith(("http://", "https://")):
                continue
            fuera = ref.startswith("../") and os.path.normpath(
                os.path.join(os.path.dirname(rel), ref)
            ).startswith("..")
            if "fuentes-externas/" in ref or fuera:
                rep.error("ruta-externa", rel, f"cita una copia local fuera del repositorio: {ref}")
        for span in spans:
            m = CITA_REPO.match(span)
            if m and m.group(1) not in admitidos:
                rep.error("ruta-externa", rel, f"repositorio no registrado ni hermano: {span}")


def check_ssot_collision(rep: Report, specs: dict, ssot_rows: list) -> None:
    """Señal: dos specs que se declaran dueñas del mismo tema (M-09).

    Cruza el concepto de cada fila de la tabla SSOT contra las viñetas de `incluye`
    de las demas specs. Es señal para revision humana, no veredicto: que una spec
    mencione un tema ajeno puede ser legitimo si lo referencia en vez de contenerlo.
    """
    for concepto, ssot_paths in ssot_rows:
        tema = tokens(concepto)
        if len(tema) < 2:
            continue
        for path, fields in specs.items():
            if path in ssot_paths:
                continue
            for item in fields.get("incluye_items", []):
                if tema <= tokens(item):
                    rep.warn(
                        "ssot-collision",
                        path,
                        f"`incluye` cubre «{concepto}», cuyo SSOT es {' / '.join(ssot_paths) or 'otro'}: "
                        f"«{item}»",
                    )
                    break


def normative_fields() -> set[str]:
    """Primeras palabras de los campos del bloque `[SDD-Check]`, leidas de AGENTS.md."""
    body = read(PROTOCOLO)
    block = re.search(r"\[SDD-Check\]\n(.*?)```", body, re.S)
    if not block:
        return set()
    heads = set()
    for line in block.group(1).splitlines():
        m = re.match(r"^-\s+([A-Za-zÁÉÍÓÚáéíóúñ/]+)", line)
        if m:
            heads |= tokens(m.group(1))
    return heads


def check_sdd_check_fields(rep: Report, all_docs: list[str], heads: set[str]) -> None:
    """Señal: la definicion del bloque `[SDD-Check]` reproducida fuera de su SSOT (M-09).

    Distingue instancia de definicion. Una entrega que cierra con el bloque lleno es
    legitima en cualquier documento y lleva el literal `[SDD-Check]` al lado; lo que
    no lo es, es enumerar los campos como definicion — el caso corregido en la Fase 11.

    Alcance exacto, y no mas (M-24): ITEMS DE LISTA que enumeran tres o mas
    encabezados de campo del bloque. No ve la misma enumeracion puesta en TABLA, no
    mira `templates/` ni `historial/`, y no ve ninguna otra regla normativa
    reproducida en prosa.
    """
    if len(heads) < 3:
        rep.error(
            "sdd-check-fields",
            PROTOCOLO,
            "no se pudieron derivar los campos del bloque `[SDD-Check]` (se esperaba "
            "«[SDD-Check]» en su propia linea dentro de un bloque de codigo): este check "
            "quedaria vacio sin avisar (M-31)",
        )
        return
    for rel in all_docs:
        # `historial/` queda exento y `templates/` no (M-27). El historial registra
        # entregas pasadas y MUST NOT reescribirse hacia atras, asi que un WARN ahi
        # no seria accionable. Un template si: es metodo, se copia en cada
        # experimento, y una definicion reproducida ahi se propaga sola. Quitar la
        # exencion no cambio nada en el arbol del 2026-08-23 — los templates hablan
        # del bloque en prosa, no enumeran sus campos —, que es precisamente por que
        # sale barato: no hay deuda que pagar, solo un hueco que cerrar antes de que
        # alguien lo use. Un template que muestre el bloque para llenar lleva el
        # literal `[SDD-Check]` y no dispara, por la misma regla instancia/definicion.
        if rel == PROTOCOLO or rel.startswith("historial/"):
            continue
        lines = read(rel).splitlines()
        for n, line in enumerate(lines):
            m = re.match(r"^\s*-\s+([A-Za-zÁÉÍÓÚáéíóúñ/]+)", line)
            if not m or not (tokens(m.group(1)) & heads):
                continue
            window = lines[n : n + 10]
            found = {
                t
                for w in window
                for mm in [re.match(r"^\s*-\s+([A-Za-zÁÉÍÓÚáéíóúñ/]+)", w)]
                if mm
                for t in tokens(mm.group(1)) & heads
            }
            # La ventana hacia atras cubre un bloque entero: sus 8 campos mas el titulo.
            if len(found) >= 3 and not any("[SDD-Check]" in w for w in lines[max(0, n - 20) : n + 10]):
                rep.warn(
                    "sdd-check-fields",
                    f"{rel}:{n + 1}",
                    f"enumera campos del bloque `[SDD-Check]` fuera de {PROTOCOLO}: "
                    f"{', '.join(sorted(found))}",
                )
                break


def check_references(rep: Report, all_docs: list[str]) -> None:
    """Toda [Rxx] usada existe en el catalogo, y el catalogo no tiene duplicados.

    El id admite dos o mas digitos. Hasta el 2026-10-07 exigia exactamente dos, y
    desde `[R100]` ni la entrada del catalogo ni la cita se habrian visto: el check
    habria seguido en verde sobre las referencias nuevas (M-31).
    """
    catalog_text = read(REFERENCIAS)
    declared = re.findall(r"^-\s+\[(R\d{2,})\]", catalog_text, re.M)
    dupes = {r for r in declared if declared.count(r) > 1}
    for r in sorted(dupes):
        rep.error("referencias", REFERENCIAS, f"id duplicado en el catalogo: [{r}]")
    known = set(declared)
    for rel in all_docs:
        if rel == REFERENCIAS:
            continue
        for r in sorted(set(re.findall(r"\[(R\d{2,})\]", read(rel)))):
            if r not in known:
                rep.error("referencias", rel, f"cita [{r}] sin entrada en {REFERENCIAS}")


LIST_ITEM_WITH_LINK = re.compile(r"^\s*(?:[-*+]|\d+\.)\s+.*\[[^\]]+\]\([^)]+\)(?P<desc>.*)$")


def annotation_slots(line: str):
    """Fragmentos de una linea donde una anotacion de campo seria una anotacion (M-23).

    Dos formas, y solo dos, porque son las dos en que este repositorio anota rol o
    estado junto a un documento:

    - fila de tabla: cada celda, comparada por igualdad exacta;
    - item de lista que contiene un link markdown: el texto que sigue al link,
      comparado por palabra completa.

    La segunda existe porque `sdd-para-software/00-INDEX.md` anotaba el rol en lista y el
    check solo miraba tablas. Se exige el link a proposito: es lo que distingue una
    entrada de indice de la prosa. `sdd-para-documentacion-investigacion/00-INDEX.md` dice «Un modelo
    operativo SDD liviano» en un parrafo suelto, y escanear cualquier linea de
    contenido —la forma en que M-23 estaba enunciada— lo habria marcado.
    """
    stripped = line.strip()
    if stripped.startswith("|"):
        return [(c.strip().strip("*"), True) for c in stripped.strip("|").split("|")]
    m = LIST_ITEM_WITH_LINK.match(line)
    if m:
        return [(m.group("desc"), False)]
    return []


def registry_spec_fields() -> list[str]:
    """Los campos que el registro reserva para si, leidos de su propia regla global.

    Derivados, no listados a mano: la autoridad es la vinneta «Los campos de una spec
    viven en un solo lugar» de SPECS_REGISTRY.md §Reglas globales, y una lista aparte
    volveria a poder divergir de ella — la misma razon por la que `emitted_check_ids()`
    lee la fuente del script en vez de enumerar sus ids.
    """
    m = re.search(
        r"^- \*\*Los campos de una spec viven en un solo lugar.*?MUST vivir",
        read(REGISTRY),
        re.S | re.M,
    )
    return re.findall(r"`([a-z_]+)`", m.group(0)) if m else []


def check_excluded_fields(rep: Report, specs: dict, all_docs: list[str]) -> None:
    """Ningun documento reproduce un campo que el registro reserva (M-14, M-23, M-28).

    La autoridad es la regla global del registro, no el `excluye` de cada spec: la
    regla vale para todo documento, original o derivado, y cablearla a las specs
    dejaba fuera a los 48 que no la declaraban.

    Tres formas, porque son las tres en que este repositorio anoto un campo del
    registro fuera de el:

    1. Encabezado, por CLAVE: linea `Campo: valor` antes del primer `## `. Es la unica
       forma que alcanza a `owner` y `deriva_de`, que no tienen conjunto de valores
       validos y por valor son indetectables. La clave se normaliza `_` -> espacio,
       sin distinguir mayusculas, asi que `deriva_de` matchea «Deriva de:».
    2. Titulo de columna, por CLAVE: una celda que sea el nombre de un campo.
    3. Anotacion, por VALOR: celda de tabla o texto junto a un link que sea un valor
       valido de `estado` o `ssot_level` (ver `annotation_slots`).

    La ventana difiere a proposito: la forma 1 corre solo en el encabezado —fuera de
    el, «Estado:» aparece en prosa legitima— y las formas 2 y 3 corren en todo el
    documento, porque los indices de linea anotan a media pagina, no en la cabecera.

    Excepcion unica, declarada por la misma regla: la tabla de rol del `00-INDEX.md`
    de raiz, y solo para `ssot_level`.

    Limite: detecta la anotacion, no la parafrasis. «Este documento manda sobre X» es
    una anotacion de rol y ningun reconocedor de claves ni de valores la ve.
    """
    campos = registry_spec_fields()
    if len(campos) < 4:
        rep.error(
            "excluded-field",
            REGISTRY,
            "no se pudieron derivar los campos reservados de §Reglas globales: la regla "
            "cambio de forma y este check quedaria vacio sin avisar",
        )
        return
    norm = {c.replace("_", " "): c for c in campos}
    claves = {
        c: re.compile(rf"^\s*[*_]*{re.escape(c).replace('_', '[ _]')}[*_]*\s*:", re.I)
        for c in campos
    }
    for rel in all_docs:
        if rel == REGISTRY:
            continue
        lines = strip_code_fences(read(rel).splitlines())
        exento_rol = rel == "00-INDEX.md"
        for n, line in enumerate(lines, 1):
            if line.startswith("## "):
                break
            for campo, rx in claves.items():
                if rx.match(line):
                    rep.error(
                        "excluded-field",
                        f"{rel}:{n}",
                        f"el encabezado anota `{campo}`; ese campo vive en {REGISTRY}",
                    )
            for text, _ in annotation_slots(line):
                campo = norm.get(text.strip().lower())
                if campo and not (exento_rol and campo == "ssot_level"):
                    rep.error(
                        "excluded-field",
                        f"{rel}:{n}",
                        f"una columna del encabezado se titula `{campo}`; ese campo vive en {REGISTRY}",
                    )
        for n, line in enumerate(lines, 1):
            for text, exact in annotation_slots(line):
                for field, valid in (("estado", VALID_ESTADO), ("ssot_level", VALID_SSOT_LEVEL)):
                    if field not in campos or (exento_rol and field == "ssot_level"):
                        continue
                    hit = next(
                        (
                            v
                            for v in sorted(valid)
                            if (text == v if exact else re.search(rf"(?<![\w`]){re.escape(v)}(?![\w`])", text))
                        ),
                        None,
                    )
                    if hit:
                        donde = "tabla" if exact else "link"
                        etiqueta = "`estado`" if field == "estado" else "`ssot_level`/rol"
                        rep.error(
                            "excluded-field",
                            f"{rel}:{n}",
                            f"{donde} anota {etiqueta} ({hit}); ese campo vive en {REGISTRY}",
                        )


def check_scope_single_home(rep: Report, all_docs: list[str]) -> None:
    """El alcance (campos de spec) vive solo en el registro (regla del Principio I)."""
    for rel in all_docs:
        if rel == REGISTRY:
            continue
        for n, line in enumerate(read(rel).splitlines(), 1):
            if SPEC_FIELD_LINE.match(line):
                rep.error("scope-home", f"{rel}:{n}", "campo de spec fuera de SPECS_REGISTRY.md")


def strip_code_fences(lines: list[str]) -> list[str]:
    """Reemplaza por vacio el contenido de los bloques ```...```."""
    out, inside = [], False
    for line in lines:
        if line.lstrip().startswith("```"):
            inside = not inside
            out.append("")
            continue
        out.append("" if inside else line)
    return out


def check_precedence(rep: Report, all_docs: list[str]) -> None:
    """Heuristica: quien invoca la precedencia MUST nombrar la constitucion.

    Atrapa la deriva de la Fase 8, donde cuatro documentos declaraban la cadena
    sin el eslabon nuevo. Es heuristica, no prueba: mira una ventana de texto
    alrededor de cada mencion, ignora bloques de codigo y acepta tanto el nombre
    de archivo como la palabra "constitucion".

    Limite propio de la ventana, observado al reordenar `agenda/MEJORAS-METODO.md`
    el 2026-08-23 (M-29): el veredicto depende de la **disposicion** del documento
    y no solo de su contenido. Dos secciones sobre temas distintos que quedan a
    menos de la ventana producen un hallazgo que ninguna de las dos justifica por
    si sola, y separarlas lo borra, sin que cambie una sola afirmacion. Mover
    secciones puede entonces crear o borrar hallazgos. Se deja asi a proposito:
    ensanchar el contexto exigido —por ejemplo, exigir que la mencion y el
    registro esten en la misma seccion— es afinar un verificador sobre un caso
    unico, y ese es el criterio que M-21 ya decidio no aplicar sin datos.
    """
    for rel in all_docs:
        if rel.startswith("historial/"):  # registro cronologico: describe estados pasados
            continue
        lines = strip_code_fences(read(rel).splitlines())
        for n, line in enumerate(lines):
            if "recedencia" not in line:
                continue
            window = "\n".join(lines[max(0, n - 4) : n + 12])
            names_registry = PRECEDENCE_CHAIN[1] in window
            names_constitution = PRECEDENCE_CHAIN[0] in window or re.search(
                r"constituc", window, re.IGNORECASE
            )
            if names_registry and not names_constitution:
                rep.error(
                    "precedencia",
                    f"{rel}:{n + 1}",
                    "invoca la cadena de precedencia sin nombrar la constitucion",
                )


def emitted_check_ids() -> set[str]:
    """Los ids de check que este script realmente emite, leidos de su propia fuente.

    Se derivan en vez de mantenerse en una lista aparte a proposito: una lista a
    mano habria vuelto a introducir, un nivel mas arriba, la misma deriva que
    `constitucion` existe para detectar — un nombre declarado que ya no
    corresponde a nada que corra.
    """
    return set(CHECK_ID_CALL.findall(Path(__file__).read_text(encoding="utf-8")))


def check_constitucion(rep: Report) -> None:
    """Cada principio declara `Verificador:` con checks existentes o `ninguno` (M-15).

    Portado de sdd-first [R39] (`sdd-para-software/implementaciones-sdd/ANALISIS-SDD-FIRST.md`, C1), donde el
    principio declara el paso de pipeline que lo activa y el pipeline verifica
    que ese paso este cableado. Lo que produce no es enforcement universal —hay
    principios que un repositorio documental no puede mecanizar— sino
    visibilidad de cual tiene mecanismo y cual depende de que alguien se acuerde.

    Limite, en la linea del resto del script: verifica que el verificador
    declarado EXISTA, no que ALCANCE para sostener el principio. Que
    `spec-coverage` baste para «documento autorado, spec registrada» es juicio
    humano y queda fuera.
    """
    ids = emitted_check_ids()
    if len(ids) < 10:
        rep.error(
            "constitucion",
            "tools/check_docs.py",
            f"solo se derivaron {len(ids)} ids de check de la fuente; revisar CHECK_ID_CALL",
        )
        return

    lines = read(CONSTITUCION).splitlines()
    principios: list[tuple[str, int, str | None]] = []
    titulo, inicio, valor = "", 0, None
    for n, line in enumerate(lines, start=1):
        m = PRINCIPIO.match(line)
        if m:
            if titulo:
                principios.append((titulo, inicio, valor))
            titulo, inicio, valor = f"{m.group(1)}. {m.group(2)}", n, None
            continue
        if line.startswith("## ") and titulo:
            principios.append((titulo, inicio, valor))
            titulo, valor = "", None
            continue
        m = VERIFICADOR.match(line)
        if m and titulo:
            valor = m.group(1).strip()
    if titulo:
        principios.append((titulo, inicio, valor))

    if not principios:
        rep.error("constitucion", CONSTITUCION, "no se encontro ningun principio (`### N. Titulo`)")
        return

    for titulo, n, valor in principios:
        where = f"{CONSTITUCION}:{n}"
        if valor is None:
            rep.error("constitucion", where, f"principio «{titulo}» no declara `Verificador:`")
            continue
        # Solo el segmento anterior al em dash declara; lo que sigue es la nota
        # de alcance, prosa libre donde un backtick no nombra un check.
        declaracion = valor.split("—")[0]
        nombrados = [n for n in re.findall(r"`([a-z-]+)`", declaracion) if n != "ninguno"]
        declara_ninguno = re.search(r"\bninguno\b", declaracion, re.IGNORECASE) is not None
        if nombrados and declara_ninguno:
            rep.error("constitucion", where, f"principio «{titulo}» declara `ninguno` y checks a la vez")
            continue
        if not nombrados and not declara_ninguno:
            rep.error(
                "constitucion",
                where,
                f"principio «{titulo}»: `Verificador:` no nombra ningun check ni declara `ninguno`",
            )
            continue
        for nombre in nombrados:
            if nombre not in ids:
                rep.error(
                    "constitucion",
                    where,
                    f"principio «{titulo}» declara el check `{nombre}`, que este script no emite",
                )


def es_placeholder(payload: str) -> bool:
    """La pregunta del marcador es un relleno de la convencion, no una duda real.

    Cubre las dos formas en que este repositorio cita el marcador cuando habla de
    el: la elipsis (`[NEEDS CLARIFICATION: ...]`) y el metavariable entre angulos
    (`[NEEDS CLARIFICATION: <pregunta>]`).
    """
    texto = payload.strip()
    if not texto.strip(". …"):
        return True
    return texto.startswith("<") and texto.endswith(">")


def check_clarificacion(rep: Report, specs: dict, all_docs: list[str]) -> None:
    """Ningun documento `Activo` conserva un `[NEEDS CLARIFICATION]` abierto (M-18).

    Verificador del Principio VII. `AGENTS.md` §Disambiguacion permite marcar
    incertidumbre puntual en un borrador y obliga a resolverla antes de considerar
    el documento `Activo`; hasta ahora nada verificaba la segunda mitad, que es la
    que importa. `Borrador` es justamente donde el marcador es legitimo, asi que
    solo se mira lo que el registro declara vigente — recordando que `estado`
    ausente significa `Activo` por default (`SPECS_REGISTRY.md` §Campo `estado`).

    Dos limites declarados, ambos por el mismo motivo de no producir falsos
    positivos sobre un corpus que discute la convencion en 30 lugares:

    1. Un marcador sin `:` y sin pregunta propia no cuenta. Es como se cita el
       instrumento en prosa; un marcador vivo trae la duda escrita al lado.
    2. Los documentos exentos de spec (`experimentos/<exp>/EXPERIMENTO-*`,
       `RESULTADO-EXPERIMENTO-*`) quedan fuera: no tienen `estado` que consultar,
       y la obligacion del protocolo esta enunciada contra ese campo. Es el hueco
       conocido de este check, y es donde los marcadores reales mas aparecen.

    Los bloques de codigo se ignoran: ahi el marcador es ejemplo citado, igual
    que en `check_links`. Los spans inline NO se ignoran a proposito — un
    marcador vivo escrito entre backticks sigue siendo un marcador vivo.
    """
    for rel in all_docs:
        fields = specs.get(rel)
        if fields is None:
            continue
        estado = re.match(r"`?([A-Za-z\u00f1\u00e1\u00e9\u00ed\u00f3\u00fa]+)`?", fields.get("estado", "") or "")
        if estado and estado.group(1) != "Activo":
            continue
        for n, line in enumerate(strip_code_fences(read(rel).splitlines()), 1):
            for m in CLARIFICACION.finditer(line):
                if es_placeholder(m.group(1)):
                    continue
                rep.error(
                    "clarificacion",
                    f"{rel}:{n}",
                    "documento Activo con `[NEEDS CLARIFICATION]` sin resolver: "
                    f"«{m.group(1).strip()}»",
                )


def git(*args: str) -> str | None:
    """Salida de un comando git, o None si git no esta o el comando fallo.

    Ningun check trata None como «todo bien»: quien lo llama decide, y en modo
    `--staged` decide fallar. Es la misma regla que gobierna el hook.
    """
    try:
        out = subprocess.run(
            ["git", *args],
            cwd=str(ROOT),
            stdout=subprocess.PIPE,
            stderr=subprocess.DEVNULL,
            check=False,
        )
    except (OSError, ValueError):
        return None
    if out.returncode != 0:
        return None
    return out.stdout.decode("utf-8", errors="replace").strip()


def check_gate(rep: Report) -> None:
    """El gate de commit esta instalado y puede correr (M-19).

    Heartbeat del enforcement, en la linea de lo que `agenda/BACKLOG-INVESTIGACION.md`
    prioridad alta #4 pide: un gate caido no se anuncia solo. Verifica las tres
    formas en que este gate puede estar desconectado sin que nadie lo note —el
    hook no existe, `core.hooksPath` no lo apunta, o el archivo no es ejecutable
    y git lo ignora en silencio.

    Limite: no observa `git commit --no-verify`, que es un bypass deliberado del
    operador y queda cubierto por `AGENTS.md` §Excepciones. Verifica que el gate
    este cableado, no que se haya usado.
    """
    if not (ROOT / ".git").exists():
        return  # sin git no hay gate posible; el resto del backstop sigue valiendo
    hook = ROOT / GATE
    if not hook.exists():
        rep.error("gate", GATE, "el gate versionado no existe en el arbol; el backstop no corre al commit")
        return
    configurado = git("config", "--get", "core.hooksPath")
    if configurado != HOOKS_DIR:
        rep.error(
            "gate",
            ".git/config",
            f"core.hooksPath es `{configurado or '(no configurado)'}`, no `{HOOKS_DIR}`: "
            f"el gate no corre. Instalar con `git config core.hooksPath {HOOKS_DIR}`",
        )
    if os.name != "nt" and not os.access(hook, os.X_OK):
        rep.error("gate", GATE, "sin permiso de ejecucion; git lo saltea sin avisar. Corregir con `chmod +x`")


def es_metodo(path: str) -> bool:
    return path in METODO_FILES or path.startswith(METODO_DIRS)


def check_metodo_historial(rep: Report, staged: list[str] | None) -> None:
    """Un commit que cambia metodo asienta una entrada nueva en el historial (M-20).

    Verificador del Principio VI. `AGENTS.md` §Al cerrar una iteracion lo obliga
    desde siempre —entrada al principio, mas reciente arriba— y hasta ahora nada
    lo miraba: la separacion metodo/contenido dependia enteramente de que el autor
    se acordara, que es justo lo que el principio no puede permitirse.

    Solo corre con contexto de commit (`--staged`), asi que el backstop sigue
    funcionando en un arbol sin git; ahi este principio vuelve a no tener
    verificador, y esa es la respuesta a la pregunta que M-18 dejo abierta sobre
    si el backstop puede depender de git: puede, en un modo opcional que degrada.

    Limite, del mismo tipo que el resto del script: verifica que la entrada
    exista y quede arriba, no que CLASIFIQUE bien. Que un cambio sea metodo y no
    hallazgo —y la direccion simetrica del principio, que un hallazgo no mueva el
    metodo sin decision explicita y fechada— sigue siendo juicio humano.
    """
    if staged is None:
        return
    tocados = sorted(p for p in staged if es_metodo(p))
    if not tocados:
        return
    muestra = ", ".join(f"`{p}`" for p in tocados[:3]) + (f" (+{len(tocados) - 3})" if len(tocados) > 3 else "")
    if HISTORIAL not in staged:
        rep.error(
            "metodo-historial",
            HISTORIAL,
            f"el commit cambia metodo ({muestra}) sin entrada en el historial (Principio VI)",
        )
        return

    diff = git("diff", "--cached", "--unified=0", "--", HISTORIAL)
    if diff is None:
        rep.error("metodo-historial", HISTORIAL, "no se pudo leer el diff staged del historial")
        return
    agregadas = [ln[1:] for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
    if not any(ENTRADA_HISTORIAL.match(ln) for ln in agregadas):
        rep.error(
            "metodo-historial",
            HISTORIAL,
            f"el commit cambia metodo ({muestra}) y toca el historial, pero no agrega una "
            "entrada nueva (`## <titulo> (AAAA-MM-DD)`)",
        )
        return
    primera = next((ln for ln in read(HISTORIAL).splitlines() if ENTRADA_HISTORIAL.match(ln)), None)
    if primera is not None and primera not in agregadas:
        rep.error(
            "metodo-historial",
            HISTORIAL,
            "la entrada nueva no quedo al principio del historial (mas reciente arriba); "
            f"la primera sigue siendo: {primera.lstrip('# ').strip()}",
        )


# Lo que cuenta como puntero a deuda (`AGENTS.md`, campo `Deuda arrastrada`):
# un item de backlog, un experimento o una ruta a un archivo con extension. Hasta
# el 2026-10-06 la ruta tenia que ser `.md`, y el primer commit que apunto a un
# limite declarado en `tools/check_docs.py` quedo bloqueado: lo vio el gate.
PUNTERO_DEUDA = re.compile(r"\bM-\d+\b|#\d+\b|\b[AB]-\d{2}\b|`[\w./-]+\.\w+`|^ningun[ao]\b", re.IGNORECASE)


def check_deuda_punteros(rep: Report, staged: list[str] | None) -> None:
    """La deuda de una entrada nueva del historial apunta, no describe (2026-10-06).

    Solo corre con `--staged` y solo mira lineas AGREGADAS: las 72 entradas
    anteriores a la regla describen su deuda en prosa y quedan como estan,
    porque el historial no se reescribe. Cada viñeta de «Deuda abierta» tiene que
    citar al menos un `M-NN`, un `#N`, un ID de experimento o una ruta.

    Limite: verifica que haya un puntero, no que apunte bien. Una viñeta que nombra
    `M-21` y describe otra cosa pasa.

    Una entrada nueva sin el titulo literal `### Deuda abierta` da ERROR: el
    titulo es lo que este check reconoce, y sin el no miraria nada y saldria en
    verde (M-31). La seccion es obligatoria de todos modos (`AGENTS.md` §Al cerrar
    una iteracion, paso 3).
    """
    if staged is None or HISTORIAL not in staged:
        return
    diff = git("diff", "--cached", "--unified=0", "--", HISTORIAL)
    if not diff:
        return
    agregadas = [ln[1:] for ln in diff.splitlines() if ln.startswith("+") and not ln.startswith("+++")]
    if any(ENTRADA_HISTORIAL.match(ln) for ln in agregadas) and "### Deuda abierta" not in (
        ln.strip() for ln in agregadas
    ):
        rep.error(
            "deuda-punteros",
            HISTORIAL,
            "la entrada nueva no tiene seccion `### Deuda abierta`: este check no tendria que mirar",
        )
    dentro = False
    for ln in agregadas:
        if ln.startswith("#"):
            dentro = ln.strip() == "### Deuda abierta"
            continue
        if ln.startswith("---"):
            dentro = False
        if dentro and ln.startswith("- ") and not PUNTERO_DEUDA.search(ln[2:].strip()):
            rep.error(
                "deuda-punteros",
                HISTORIAL,
                f"viñeta de deuda sin puntero (M-NN, #N, experimento o ruta): {ln[2:80]}",
            )


def trimestres_vivos() -> list[str]:
    """Trimestres (`AAAA-Tn`) que abarcan las entradas del archivo vivo, del mas reciente al mas viejo."""
    vistos: list[str] = []
    for ln in read(HISTORIAL).splitlines():
        m = FECHA_ENTRADA.match(ln)
        if m:
            anio, mes = m.group(1).split("-")
            t = f"{anio}-T{(int(mes) - 1) // 3 + 1}"
            if t not in vistos:
                vistos.append(t)
    return vistos


def check_historial_rotacion(rep: Report) -> None:
    """El archivo vivo del historial abarca un solo trimestre (M-30).

    Es SEÑAL y emite WARN: aparece cuando se asienta la primera entrada de un
    trimestre nuevo y avisa que los anteriores tienen que migrar a su tomo
    (`SPECS_REGISTRY.md`, spec de `historial/sdd.md`). No bloquea el commit que
    la dispara, porque esa entrada es legitima; bloquear obligaria a rotar dentro
    de un commit de otra cosa.

    No depende del reloj: compara las entradas entre si, asi que da lo mismo en
    cualquier fecha y en la tabla de regresion.

    Limite: verifica que se rote, no COMO. Que el traslado deje el texto intacto
    —«mover no es reescribir»— lo verifica quien rota, y lo asienta en la entrada.
    """
    vivos = trimestres_vivos()
    if not vivos:
        rep.error(
            "historial-rotacion",
            HISTORIAL,
            "ninguna entrada con fecha (`## <titulo> (AAAA-MM-DD)`): el encabezado cambio de "
            "forma y este check quedaria vacio sin avisar (M-31)",
        )
        return
    if len(vivos) > 1:
        rep.warn(
            "historial-rotacion",
            HISTORIAL,
            f"el archivo vivo abarca {len(vivos)} trimestres ({', '.join(vivos)}): las entradas "
            f"anteriores a {vivos[0]} migran a su tomo `historial/sdd-<periodo>.md`",
        )


def historial_completo() -> list[str]:
    """El archivo vivo del historial mas sus tomos cerrados (M-30).

    Una cita a `historial/sdd.md` designa el historial completo
    (`SPECS_REGISTRY.md`, spec de ese documento): lo que la resuelve tiene que
    buscar tambien en los tomos.
    """
    tomos = sorted((ROOT / "historial").glob(HISTORIAL_TOMOS), reverse=True)
    return [HISTORIAL] + [t.relative_to(ROOT).as_posix() for t in tomos]


FILA_MEJORA = re.compile(r"^\|\s*(M-\d+)\s*\|(.*)$")
DETALLE_MEJORA = re.compile(r"^###\s+(M-\d+)\b")


def check_backlog_metodo(rep: Report) -> None:
    """La tabla de estado del backlog de metodo coincide con sus secciones (M-08, M-40).

    Es SEÑAL y emite WARN, como `ssot-collision`: el backlog es operativo, no
    norma, y una incoherencia aca no rompe nada salvo la confianza en el estado.
    Lo que mira es lo que `SPECS_REGISTRY.md` pide de ese documento y nadie
    verificaba: todo item `Hecha` tiene fila en «Items cerrados» con un puntero
    que existe en el historial —archivo vivo o tomo cerrado (M-30)— y no
    conserva seccion de detalle; todo item abierto tiene la suya; nada figura en
    «Items cerrados» sin estar `Hecha`.

    Limite: verifica que el estado declarado sea coherente consigo mismo, no que
    sea VERDADERO. Un item resuelto de hecho que sigue en `Propuesta` —M-08 hasta
    el 2026-10-06— pasa este check igual; eso sigue siendo juicio humano.
    """
    texto = read(MEJORAS)
    cerrados_idx = texto.find("\n## Items cerrados")
    if cerrados_idx < 0:
        rep.warn("backlog-metodo", MEJORAS, "falta la seccion «Items cerrados»")
        return
    cuerpo, cerrados = texto[:cerrados_idx], texto[cerrados_idx:]

    estado: dict[str, str] = {}
    for ln in cuerpo.splitlines():
        m = FILA_MEJORA.match(ln)
        if m:
            celdas = [c.strip() for c in m.group(2).split("|")]
            estado[m.group(1)] = celdas[2].replace("*", "").split()[0] if len(celdas) > 2 and celdas[2] else ""
    detalle = {m.group(1) for ln in cuerpo.splitlines() if (m := DETALLE_MEJORA.match(ln))}
    punteros = {}
    for ln in cerrados.splitlines():
        m = FILA_MEJORA.match(ln)
        if m:
            punteros[m.group(1)] = m.group(2).split("|")[0].strip().strip("«»")
    entradas = [ln for rel in historial_completo() for ln in read(rel).splitlines() if ln.startswith("## ")]

    for mid, est in sorted(estado.items()):
        if est == "Hecha":
            if mid not in punteros:
                rep.warn("backlog-metodo", MEJORAS, f"{mid} esta `Hecha` y no tiene fila en «Items cerrados»")
            if mid in detalle:
                rep.warn("backlog-metodo", MEJORAS, f"{mid} esta `Hecha` y conserva su seccion de detalle")
        elif est in ("Propuesta", "Aprobada") and mid not in detalle:
            rep.warn("backlog-metodo", MEJORAS, f"{mid} esta abierto (`{est}`) y no tiene seccion de detalle")
    for mid, puntero in sorted(punteros.items()):
        if estado.get(mid) != "Hecha":
            rep.warn("backlog-metodo", MEJORAS, f"{mid} figura en «Items cerrados» sin estar `Hecha` en la tabla")
        if not any(puntero in e for e in entradas):
            rep.warn("backlog-metodo", MEJORAS, f"{mid}: el puntero «{puntero}» no es ninguna entrada del historial")


# Documentos sellados que traian emoticones antes del sello. Corregirlos es
# reescribir un sellado (Principio V), y un WARN que suena siempre enseña a no
# mirarlo. La lista es a mano a proposito, y por eso se vigila: una entrada cuyo
# archivo ya no existe, o que ya no tiene emoticones, es una excepcion vencida y
# da ERROR, para que no sobreviva en silencio a lo que la justificaba.
EMOJI_SELLADOS = frozenset({"experimentos/b07-formato-hibrido/PREREG-B7.md"})


def check_no_emoji(rep: Report, all_docs: list[str]) -> None:
    """Regla global: sin emoticones en documentos de contenido.

    Alcance: los rangos Unicode de `EMOJI`, que cubren los pictogramas usuales y no
    todos los emoji. Banderas (pares de indicadores regionales), los del bloque
    U+2300 (como el reloj) y las secuencias con selector de variacion sobre un
    caracter de texto pasan sin aviso (M-31).
    """
    for rel in sorted(EMOJI_SELLADOS):
        if rel not in all_docs or not EMOJI.search(read(rel)):
            rep.error("emoji", rel, "excepcion vencida en EMOJI_SELLADOS: quitarla")
    for rel in all_docs:
        if rel in EMOJI_SELLADOS:
            continue
        hits = sorted(set(EMOJI.findall(read(rel))))
        if hits:
            rep.warn("emoji", rel, f"emoticones presentes: {' '.join(hits)}")


def check_ssot_table(rep: Report, specs: dict, ssot_rows: list) -> None:
    """Validar que los paths en la tabla SSOT existan y tengan spec (M-11).

    Si la tabla no se encontro o no dio filas, falla: este check y
    `ssot-collision` recorrerian cero filas y el backstop saldria en verde sin
    haberla mirado. Se verifico el 2026-08-30 renombrando el titulo (M-31).
    """
    if not ssot_rows:
        rep.error("ssot-table", REGISTRY,
                  "no se encontro la seccion `## Tabla SSOT` o no tiene filas: `ssot-table` y "
                  "`ssot-collision` quedarian vacios sin avisar")
        return
    for concepto, paths in ssot_rows:
        for path in paths:
            if not (ROOT / path).exists():
                rep.error("ssot-table", REGISTRY, f"path en tabla SSOT no existe en disco; corregir path o crear archivo: {path}")
            elif path not in specs:
                rep.error("ssot-table", REGISTRY, f"path en tabla SSOT no tiene spec registrada; crear entrada en SPECS_REGISTRY.md: {path}")


def check_file_hygiene(rep: Report, all_docs: list[str]) -> None:
    """Higiene de archivo: sin CRLF, sin BOM, y con newline final (M-12)."""
    for rel in all_docs:
        path = ROOT / rel
        if not path.exists():
            continue
        with open(path, "rb") as f:
            content = f.read()
        if not content:
            continue
        if b"\r\n" in content:
            rep.error("higiene", rel, "tiene finales de linea CRLF; convertir a LF")
        if content.startswith(b"\xef\xbb\xbf"):
            rep.error("higiene", rel, "tiene BOM (Byte Order Mark); guardar como UTF-8 sin BOM")
        if not content.endswith(b"\n"):
            rep.error("higiene", rel, "no termina en salto de linea; agregar newline al final")


# Tabla de regresion del propio backstop (M-34). Cada caso muta una COPIA del
# arbol —nunca el arbol real—, corre este mismo script sobre ella y exige que
# aparezcan exactamente los hallazgos esperados, ni uno mas: un caso que pasa con
# un hallazgo de sobra es un falso positivo que el arbol real todavia no tiene.
#
# Operaciones: ("append", ruta, texto), ("write", ruta, texto),
# ("replace", ruta, viejo, nuevo) sobre la primera ocurrencia, ("git", *args) y
# ("stage", ruta). Un `replace` cuyo texto ya no existe es un caso desactualizado
# y falla como tal, para que la tabla no se pudra en silencio.
#
# Las mutaciones agregan en vez de editar siempre que se puede: anclarse a una
# frase del cuerpo de un documento vuelve el caso fragil ante cualquier edicion.
#
# Sin caso todavia, y por eso sin regresion: `ssot-collision`, `deriva-cycle`,
# las filas con ruta invalida de `ssot-table`, las ramas de `spec-fields` que no
# son la casilla, la excepcion vencida de `emoji`, la guarda de
# `historial-rotacion` (vaciar el historial de fechas dispara medio backstop) y
# el propio `autotest`. Sumar un check MUST sumar su caso.
#
# La entrada de prueba se inserta antes de la primera entrada real —el primer
# separador del archivo— y lleva el mes de esa entrada, para no abrir un
# trimestre nuevo y disparar `historial-rotacion` en casos que no lo miran. Hasta
# el 2026-10-07 el ancla era el texto del encabezado, y la rotacion de M-30, que
# lo cambio, dejo tres casos desactualizados sin que el gate lo viera.
_NUEVA_ENTRADA = "---\n\n## "
_MES_TOPE = next((m.group(1) for ln in read(HISTORIAL).splitlines() for m in [FECHA_ENTRADA.match(ln)] if m), "2000-01")
_ENTRADA_PRUEBA = "---\n\n## Prueba (" + _MES_TOPE + "-01) — X\n\n### Deuda abierta\n- {}\n\n---\n\n## "
AUTOTEST_CASOS: list[tuple[str, list[tuple], bool, list[tuple[str, str]]]] = [
    # (id, operaciones, con --staged, hallazgos esperados como (severidad, check))
    ("base", [], False, []),
    ("base-staged", [], True, []),
    ("spec-coverage", [("write", "sdd-marco-comun/SIN-SPEC.md", "# Sin spec\n")], False, [("ERROR", "spec-coverage")]),
    ("links", [("append", "README.md", "\n[x](NO-EXISTE.md)\n")], False, [("ERROR", "links")]),
    ("links-en-codigo", [("append", "README.md", "\n`[x](NO-EXISTE.md)`\n")], False, []),
    ("rutas-md", [("append", "README.md", "\n`sdd-marco-comun/NO-EXISTE.md`\n")], False, [("ERROR", "rutas-md")]),
    # Mapa de rutas retiradas (M-50): valida en historial/, rota en historial/ y prohibida en doc vivo.
    ("rutas-md-retirada-historial",
     [("replace", "tools/check_docs.py", "RUTAS_RETIRADAS: dict[str, str] = {\n",
       "RUTAS_RETIRADAS: dict[str, str] = {\n    \"retirada-prueba/DOC.md\": \"README.md\",\n"),
      ("append", HISTORIAL, "\nver `retirada-prueba/DOC.md` y `../retirada-prueba/DOC.md`\n")],
     False, []),
    ("rutas-md-retirada-historial-rota",
     [("replace", "tools/check_docs.py", "RUTAS_RETIRADAS: dict[str, str] = {\n",
       "RUTAS_RETIRADAS: dict[str, str] = {\n    \"retirada-prueba/DOC.md\": \"README.md\",\n"),
      ("append", HISTORIAL, "\nver `retirada-prueba/NO-EXISTE.md`\n")],
     False, [("ERROR", "rutas-md")]),
    ("rutas-md-retirada-vivo",
     [("replace", "tools/check_docs.py", "RUTAS_RETIRADAS: dict[str, str] = {\n",
       "RUTAS_RETIRADAS: dict[str, str] = {\n    \"retirada-prueba/DOC.md\": \"README.md\",\n"),
      ("append", "README.md", "\nver `retirada-prueba/DOC.md`\n")],
     False, [("ERROR", "rutas-md")]),
    ("ruta-externa-copia", [("append", "README.md", "\nver `fuentes-externas/spec-kit/README.md`\n")], False,
     [("ERROR", "ruta-externa")]),
    ("ruta-externa-repo", [("append", "README.md", "\n[R39] `sdd-frist:docs/PATRONES.md`\n")], False,
     [("ERROR", "ruta-externa")]),
    ("ruta-externa-prosa", [("append", "README.md", "\nla copia en ../otro/README.md\n")], False,
     [("ERROR", "ruta-externa")]),
    ("ruta-externa-validas",
     [("append", "README.md", "\n`check_docs.py:120` y [R39] `sdd-first:docs/PATRONES.md`\n")], False, []),
    ("referencias", [("append", "README.md", "\n[R99]\n")], False, [("ERROR", "referencias")]),
    ("referencias-tres-digitos", [("append", "README.md", "\n[R100]\n")], False, [("ERROR", "referencias")]),
    ("emoji", [("append", "README.md", "\n\U0001F642\n")], False, [("WARN", "emoji")]),
    ("clarificacion", [("append", "README.md", "\n[NEEDS CLARIFICATION: ¿cuál?]\n")], False,
     [("ERROR", "clarificacion")]),
    ("clarificacion-mencion", [("append", "README.md", "\nel marcador `[NEEDS CLARIFICATION]`\n")], False, []),
    ("scope-home", [("append", "README.md", "\n- `proposito`: algo\n")], False, [("ERROR", "scope-home")]),
    ("sdd-check-fields", [("append", "README.md", "\n- Spec leida\n- Cobertura\n- Deuda arrastrada\n")], False,
     [("WARN", "sdd-check-fields")]),
    ("sdd-check-fields-instancia",
     [("append", "README.md", "\n[SDD-Check]\n- Spec leida: SI\n- Cobertura: completa\n- Deuda arrastrada: ninguna\n")],
     False, []),
    # Un bloque vacio antes del real: la derivacion lee el primero y no encuentra
    # campos. El ancla queda intacta dentro del texto mutado, por `autotest-anclas`.
    ("sdd-check-fields-sin-bloque",
     [("replace", PROTOCOLO, "[SDD-Check]\n- Spec leida", "[SDD-Check]\n```\n\n```text\n[SDD-Check]\n- Spec leida")],
     False, [("ERROR", "sdd-check-fields")]),
    ("spec-fields-casilla", [("replace", REGISTRY, "- `validacion`:\n  - ", "- `validacion`:\n  - [ ] ")], False,
     [("ERROR", "spec-fields")]),
    # El ancla sigue siendo prefijo del titulo mutado, para no disparar `autotest-anclas` en la copia.
    ("registro-encabezado",
     [("replace", REGISTRY, "### templates/EXPERIMENTO.md y templates/RESULTADO-EXPERIMENTO.md",
       "### templates/EXPERIMENTO.md y templates/RESULTADO-EXPERIMENTO.md y templates/NO-DECLARADO.md")],
     False, [("ERROR", "registro-encabezado")]),
    ("ssot-table-vacia", [("replace", REGISTRY, "## Tabla SSOT", "## Tabla SSOT\n\n## Otra")], False,
     [("ERROR", "ssot-table")]),
    ("constitucion",
     [("replace", CONSTITUCION, "- **Verificador:** `ninguno`", "- **Verificador:** `inexistente`")], False,
     [("ERROR", "constitucion")]),
    ("backlog-metodo", [("append", MEJORAS, "| M-99 | «nada» |\n")], False,
     [("WARN", "backlog-metodo"), ("WARN", "backlog-metodo")]),
    # El puntero resuelve contra un tomo cerrado: queda solo el WARN de estado, y
    # el tomo de prueba, sin spec, da su ERROR de cobertura.
    ("backlog-metodo-tomo",
     [("write", "historial/sdd-2000-T1.md", "# Tomo\n\n## Entrada de tomo (2000-01-01) — X\n"),
      ("append", MEJORAS, "| M-99 | «Entrada de tomo» |\n")], False,
     [("ERROR", "spec-coverage"), ("WARN", "backlog-metodo")]),
    ("higiene", [("append", "README.md", "sin salto final")], False, [("ERROR", "higiene")]),
    ("precedencia", [("append", "README.md", "\nLa precedencia la fija SPECS_REGISTRY.md.\n")], False,
     [("ERROR", "precedencia")]),
    ("precedencia-completa",
     [("append", "README.md", "\nLa precedencia la fijan CONSTITUTION.md y SPECS_REGISTRY.md.\n")], False, []),
    ("excluded-field", [("append", "README.md", "\n| Documento | Rol |\n|---|---|\n| [x](README.md) | Activo |\n")],
     False, [("ERROR", "excluded-field")]),
    ("gate", [("git", "config", "--unset", "core.hooksPath")], False, [("ERROR", "gate")]),
    ("metodo-historial", [("append", CONVENCIONES, "\nx\n"), ("stage", CONVENCIONES)], True,
     [("ERROR", "metodo-historial")]),
    ("metodo-historial-indice", [("append", "00-INDEX.md", "\nx\n"), ("stage", "00-INDEX.md")], True, []),
    ("deuda-punteros",
     [("replace", HISTORIAL, _NUEVA_ENTRADA, _ENTRADA_PRUEBA.format("algo sin puntero")), ("stage", HISTORIAL)],
     True, [("ERROR", "deuda-punteros")]),
    ("deuda-punteros-sin-seccion",
     [("replace", HISTORIAL, _NUEVA_ENTRADA, "---\n\n## Prueba (" + _MES_TOPE + "-01) — X\n\n---\n\n## "),
      ("stage", HISTORIAL)], True, [("ERROR", "deuda-punteros")]),
    ("deuda-punteros-ruta-no-md",
     [("replace", HISTORIAL, _NUEVA_ENTRADA, _ENTRADA_PRUEBA.format("declarado en `tools/check_docs.py`")),
      ("stage", HISTORIAL)], True, []),
    ("historial-rotacion",
     [("replace", HISTORIAL, _NUEVA_ENTRADA, "---\n\n## Prueba (2000-01-01) — X\n\n---\n\n## ")], False,
     [("WARN", "historial-rotacion")]),
    ("deuda-punteros-validas",
     [("replace", HISTORIAL, _NUEVA_ENTRADA, _ENTRADA_PRUEBA.format("sigue en M-21")), ("stage", HISTORIAL)],
     True, []),
    # La copia gana un caso cuya ancla no existe en su documento.
    ("autotest-anclas",
     [("replace", "tools/check_docs.py", "AUTOTEST_CASOS: list[tuple[str, list[tuple], bool, list[tuple[str, str]]]] = [\n",
       "AUTOTEST_CASOS: list[tuple[str, list[tuple], bool, list[tuple[str, str]]]] = [\n"
       "    (\"x\", [(\"replace\", \"README.md\", \"ancla-que-no-existe\", \"y\")], False, []),\n")], False,
     [("ERROR", "autotest-anclas")]),
]
HALLAZGO = re.compile(r"^(ERROR|WARN)\s+\[([a-z-]+)\]")


def _rmtree(path: Path) -> None:
    def forzar(func, p, _exc):
        os.chmod(p, stat.S_IWRITE)
        func(p)

    shutil.rmtree(path, onerror=forzar)


def _clean_git_env() -> dict[str, str]:
    """Entorno sin variables `GIT_*` heredadas de un hook (p. ej. en un `git worktree`)."""
    return {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}


def _git_en(cwd: Path, *args: str) -> None:
    subprocess.run(
        ["git", *args],
        cwd=str(cwd),
        env=_clean_git_env(),
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def _correr_caso(base: Path, caso: tuple) -> str | None:
    """Corre un caso sobre su propia copia. Devuelve None si pasa, o el motivo."""
    cid, ops, staged, esperado = caso
    d = base.parent / cid
    shutil.copytree(base, d)
    try:
        for op in ops:
            kind, args = op[0], op[1:]
            if kind == "git":
                _git_en(d, *args)
                continue
            path = d / args[0]
            if kind == "stage":
                _git_en(d, "add", "--", args[0])
            elif kind == "write":
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(args[1].encode("utf-8"))
            elif kind == "append":
                path.write_bytes(path.read_bytes() + args[1].encode("utf-8"))
            elif kind == "replace":
                texto = path.read_bytes().decode("utf-8")
                if args[1] not in texto:
                    return f"caso desactualizado: `{args[0]}` ya no contiene el texto que el caso reemplaza"
                path.write_bytes(texto.replace(args[1], args[2], 1).encode("utf-8"))
        cmd = [sys.executable, str(d / "tools" / "check_docs.py")] + (["--staged"] if staged else [])
        out = subprocess.run(cmd, cwd=str(d), env=_clean_git_env(), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, check=False)
        salida = out.stdout.decode("utf-8", errors="replace").splitlines()
        hallado = sorted(m.groups() for ln in salida for m in [HALLAZGO.match(ln)] if m)
        if hallado != sorted(esperado):
            return f"esperado {sorted(esperado)}, hallado {hallado}"
        return None
    finally:
        _rmtree(d)


def autotest() -> list[tuple[str, str]]:
    """Corre la tabla de regresion; devuelve [(caso, motivo)] de los que fallan (M-34).

    La copia excluye `.git` y `fuentes-externas/` (se recrea vacia, porque
    `ruta-externa` la reconoce por nombre) y estrena un repositorio git propio con
    el gate cableado, para que los checks que dependen de git corran como en un
    clon real. Los casos corren en paralelo: cada uno tiene su copia.
    """
    tmp = Path(tempfile.mkdtemp(prefix="sdd-autotest-"))
    try:
        base = tmp / "_base"
        shutil.copytree(ROOT, base, ignore=shutil.ignore_patterns(".git", "fuentes-externas", "__pycache__"))
        (base / "fuentes-externas").mkdir()
        for args in (
            ("init", "-q"),
            ("config", "user.email", "autotest@localhost"),
            ("config", "user.name", "autotest"),
            ("config", "core.autocrlf", "false"),
            ("config", "core.hooksPath", HOOKS_DIR),
            ("add", "-A"),
            ("commit", "-q", "--no-verify", "-m", "base"),
        ):
            _git_en(base, *args)
        with ThreadPoolExecutor(max_workers=min(8, os.cpu_count() or 2)) as pool:
            resultados = list(pool.map(lambda c: (c[0], _correr_caso(base, c)), AUTOTEST_CASOS))
        return [(cid, motivo) for cid, motivo in resultados if motivo]
    finally:
        _rmtree(tmp)


def check_autotest(rep: Report, staged: list[str] | None) -> None:
    """Un commit que toca `tools/` corre la tabla de regresion del backstop (M-34)."""
    if staged is None or not any(p.startswith("tools/") for p in staged):
        return
    for cid, motivo in autotest():
        rep.error("autotest", cid, motivo)


def check_autotest_anclas(rep: Report) -> None:
    """Cada texto que un caso de la tabla reemplaza sigue existiendo en su documento (M-49).

    La tabla completa corre solo cuando el commit toca `tools/`, pero varios casos
    mutan documentos reales con `replace` y dependen de su texto. Un commit que lo
    cambia sin tocar `tools/` dejaba el caso desactualizado en silencio: paso el
    2026-10-07, cuando la rotacion de M-30 cambio el encabezado del historial y
    tres casos quedaron apuntando a un texto que ya no estaba. Esto es una
    busqueda de texto, corre siempre y tarda milisegundos.

    Se saltea el `replace` sobre un archivo que una operacion anterior del mismo
    caso ya modifico: su texto no es el del disco.

    Limite: verifica que el ancla EXISTA, no que el caso siga probando lo que
    declara. Un ancla que sigue presente pero perdio el sentido pasa; eso lo ve
    la tabla completa al correr.
    """
    for cid, ops, _staged, _esperado in AUTOTEST_CASOS:
        tocados: set[str] = set()
        for op in ops:
            kind, args = op[0], op[1:]
            if kind == "replace" and args[0] not in tocados:
                if not (ROOT / args[0]).is_file() or args[1] not in read(args[0]):
                    rep.error(
                        "autotest-anclas",
                        args[0],
                        f"el caso `{cid}` reemplaza un texto que ya no esta en el archivo: actualizar el caso",
                    )
            if kind in ("write", "append", "replace"):
                tocados.add(args[0])


def main() -> int:
    import io
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--strict", action="store_true", help="los WARN tambien fallan")
    ap.add_argument("--quiet", action="store_true", help="solo el resumen")
    ap.add_argument(
        "--autotest",
        action="store_true",
        help="solo corre la tabla de regresion del propio backstop sobre copias del arbol (M-34)",
    )
    ap.add_argument(
        "--staged",
        action="store_true",
        help="suma los checks que necesitan contexto de commit (lo usa el gate pre-commit)",
    )
    args = ap.parse_args()

    if args.autotest:
        fallas = autotest()
        for cid, motivo in fallas:
            print(f"FALLA [{cid}] {motivo}")
        print(f"autotest: {len(AUTOTEST_CASOS)} casos, {len(fallas)} fallas")
        return 1 if fallas else 0

    rep = Report()
    all_docs = docs()
    specs = parse_registry()

    staged: list[str] | None = None
    if args.staged:
        listado = git("diff", "--cached", "--name-only", "--diff-filter=ACMR")
        if listado is None:
            # Fail-closed: se pidio el modo commit y no hay contexto de commit.
            # Salir en verde aca seria el mismo `exit 0` silencioso que este gate
            # existe para no repetir.
            rep.error("metodo-historial", "(git)", "se pidio `--staged` pero git no devolvio el indice")
            staged = []
        else:
            staged = [ln for ln in listado.splitlines() if ln]

    check_spec_coverage(rep, specs, all_docs)
    check_spec_fields(rep, specs)
    check_registro_encabezados(rep)
    check_deriva_cycles(rep, specs)
    check_links(rep, all_docs)
    check_backtick_md_paths(rep, all_docs)
    check_ruta_externa(rep, all_docs)
    check_references(rep, all_docs)
    check_scope_single_home(rep, all_docs)
    check_excluded_fields(rep, specs, all_docs)
    ssot_rows = parse_ssot_table()
    check_ssot_collision(rep, specs, ssot_rows)
    check_sdd_check_fields(rep, all_docs, normative_fields())
    check_precedence(rep, all_docs)
    check_constitucion(rep)
    check_clarificacion(rep, specs, all_docs)
    check_no_emoji(rep, all_docs)
    check_ssot_table(rep, specs, ssot_rows)
    check_file_hygiene(rep, all_docs)
    check_gate(rep)
    check_metodo_historial(rep, staged)
    check_deuda_punteros(rep, staged)
    check_autotest(rep, staged)
    check_autotest_anclas(rep)
    check_backlog_metodo(rep)
    check_historial_rotacion(rep)

    if not args.quiet:
        for severity, check, where, msg in sorted(rep.items, key=lambda i: (i[0] != "ERROR", i[1], i[2])):
            print(f"{severity:5} [{check}] {where}: {msg}")
        if rep.items:
            print()

    print(f"{len(all_docs)} documentos, {len(specs)} specs — {rep.errors} ERROR, {rep.warns} WARN")
    if rep.errors or (args.strict and rep.warns):
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())

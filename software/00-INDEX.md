# Linea B - Software

## Pregunta central
Como aplicar SDD para convertir especificaciones en software confiable, verificable y evolutivo.

## Gobernanza SDD de esta linea
1. La cadena de precedencia (`../CONSTITUTION.md` -> `../SPECS_REGISTRY.md` -> `../AGENTS.md`) MUST regir tambien esta linea; su definicion vive en `../SPECS_REGISTRY.md` §Precedencia y no se reproduce aca.
2. Las excepciones SHOULD justificarse explicitamente en resultados de experimento.

## Lectura sugerida
1. [LINEAS-INVESTIGACION.md](./LINEAS-INVESTIGACION.md)
2. [NECESIDADES-Y-METRICAS.md](./NECESIDADES-Y-METRICAS.md)
3. [PLAN-PRUEBAS.md](./PLAN-PRUEBAS.md)

## Análisis de frameworks
- [ANALISIS-SPEC-KIT.md](./analisis/ANALISIS-SPEC-KIT.md) — análisis de GitHub Spec Kit. Fuente: [R10].
- [ANALISIS-SUPERPOWERS.md](./analisis/ANALISIS-SUPERPOWERS.md) — análisis de Superpowers. Fuente: [R37].
- [ANALISIS-OPENSPEC.md](./analisis/ANALISIS-OPENSPEC.md) — análisis de OpenSpec. Fuente: [R38].
- [ANALISIS-SDD-FIRST.md](./analisis/ANALISIS-SDD-FIRST.md) — análisis de sdd-first. Fuente: [R39].
- [ANALISIS-KIRO.md](./analisis/ANALISIS-KIRO.md) — análisis de Kiro (AWS). Sin código que clonar: producto cerrado, leído de su documentación oficial.
- [ANALISIS-TESSL.md](./analisis/ANALISIS-TESSL.md) — análisis de Tessl. Sin código que clonar: producto cerrado. Su Framework de specs, el único del corpus que regeneraba código, está pausado desde el 2025-11-14; el producto vigente es una plataforma de skills y plugins.
- [ANALISIS-ELEPHANT-GOLDFISH-MODEL.md](./analisis/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md) — análisis de Elephant-Goldfish Model (EGM, Google). Fuente: [R76].
- [CONVERGENCIA-IMPLEMENTACIONES-SDD.md](./CONVERGENCIA-IMPLEMENTACIONES-SDD.md) — convergencia entre implementaciones de SDD, leído sobre los análisis de arriba y el testigo.
- [ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md](./ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md) — orientación práctica sobre esas implementaciones, leída con un instrumento propio de dimensiones.
- [COMPARATIVA-SPECKIT-VS-TESTIGO.md](./COMPARATIVA-SPECKIT-VS-TESTIGO.md) — comparación Spec Kit vs. proyecto testigo.
- [DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md](./DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md) — decisión adoptar vs. portar Spec Kit.
- [RELACION-SPEC-VS-EPICA.md](./RELACION-SPEC-VS-EPICA.md) — spec vs. épica/historia de usuario.
- [RELACION-FR-VS-SC-Y-COBERTURA.md](./RELACION-FR-VS-SC-Y-COBERTURA.md) — relación FR vs. SC y cobertura.

## Análisis temáticos
- [SDD-EN-LEGACY-Y-BROWNFIELD.md](./SDD-EN-LEGACY-Y-BROWNFIELD.md) — SDD en legacy/brownfield.
- [COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md](./COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md) — slices verticales funcionales frente a componentes en SDD con IA.

## Resultado esperado
Un marco pragmatico de requisitos, contratos y pruebas ligado a resultados de entrega (calidad, flujo, estabilidad).

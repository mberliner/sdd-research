# Línea B - Software

## Pregunta central
Cómo aplicar SDD para convertir especificaciones en software confiable, verificable y evolutivo.

## Gobernanza SDD de esta línea
1. La cadena de precedencia (`../CONSTITUTION.md` -> `../SPECS_REGISTRY.md` -> `../AGENTS.md`) MUST regir también esta línea; su definición vive en `../SPECS_REGISTRY.md` §Precedencia y no se reproduce acá.
2. Las excepciones SHOULD justificarse explícitamente en resultados de experimento.

## Lectura sugerida
1. [LINEAS-INVESTIGACION.md](./LINEAS-INVESTIGACION.md)
2. [NECESIDADES-Y-METRICAS.md](./NECESIDADES-Y-METRICAS.md)
3. [PLAN-PRUEBAS.md](./PLAN-PRUEBAS.md)

## Implementaciones SDD
- [ANALISIS-SPEC-KIT.md](./implementaciones-sdd/ANALISIS-SPEC-KIT.md) — análisis de GitHub Spec Kit. Fuente: [R10].
- [ANALISIS-SUPERPOWERS.md](./implementaciones-sdd/ANALISIS-SUPERPOWERS.md) — análisis de Superpowers. Fuente: [R37].
- [ANALISIS-OPENSPEC.md](./implementaciones-sdd/ANALISIS-OPENSPEC.md) — análisis de OpenSpec. Fuente: [R38].
- [ANALISIS-SDD-FIRST.md](./implementaciones-sdd/ANALISIS-SDD-FIRST.md) — análisis de sdd-first. Fuente: [R39].
- [ANALISIS-KIRO.md](./implementaciones-sdd/ANALISIS-KIRO.md) — análisis de Kiro (AWS). Sin código que clonar: producto cerrado, leído de su documentación oficial.
- [ANALISIS-TESSL.md](./implementaciones-sdd/ANALISIS-TESSL.md) — análisis de Tessl. Sin código que clonar: producto cerrado. Su Framework de specs, el único del corpus que regeneraba código, está pausado desde el 2025-11-14; el producto vigente es una plataforma de skills y plugins.
- [ANALISIS-ELEPHANT-GOLDFISH-MODEL.md](./implementaciones-sdd/ANALISIS-ELEPHANT-GOLDFISH-MODEL.md) — análisis de Elephant-Goldfish Model (EGM, Google). Fuente: [R76].

## Evaluación de implementaciones
- [CONVERGENCIA-IMPLEMENTACIONES-SDD.md](./evaluacion-implementaciones/CONVERGENCIA-IMPLEMENTACIONES-SDD.md) — convergencia entre implementaciones de SDD, leído sobre los análisis de arriba y el testigo.
- [ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md](./evaluacion-implementaciones/ORIENTACION-PRACTICA-IMPLEMENTACIONES-SDD.md) — orientación práctica sobre esas implementaciones, leída con un instrumento propio de dimensiones.
- [COMPARATIVA-SPECKIT-VS-TESTIGO.md](./evaluacion-implementaciones/COMPARATIVA-SPECKIT-VS-TESTIGO.md) — comparación Spec Kit vs. proyecto testigo.
- [DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md](./evaluacion-implementaciones/DECISION-ADOPTAR-VS-PORTAR-SPECKIT.md) — decisión adoptar vs. portar Spec Kit.

## Conceptos y patrones
- [RELACION-SPEC-VS-EPICA.md](./conceptos-y-patrones/RELACION-SPEC-VS-EPICA.md) — spec vs. épica/historia de usuario.
- [RELACION-FR-VS-SC-Y-COBERTURA.md](./conceptos-y-patrones/RELACION-FR-VS-SC-Y-COBERTURA.md) — relación FR vs. SC y cobertura.
- [SDD-EN-LEGACY-Y-BROWNFIELD.md](./conceptos-y-patrones/SDD-EN-LEGACY-Y-BROWNFIELD.md) — SDD en legacy/brownfield.
- [COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md](./conceptos-y-patrones/COMPARATIVA-SDD-SLICES-VERTICALES-VS-COMPONENTES.md) — slices verticales funcionales frente a componentes en SDD con IA.
- [CONWAY-EN-SDD-CON-AGENTES.md](./conceptos-y-patrones/CONWAY-EN-SDD-CON-AGENTES.md) — ley de Conway en SDD con agentes: organización, spec y arnés.

## Resultado esperado
Un marco pragmático de requisitos, contratos y pruebas ligado a resultados de entrega (calidad, flujo, estabilidad).

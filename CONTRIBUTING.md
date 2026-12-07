# Cómo contribuir a costo-obra

Gracias por querer ayudar. El proyecto es pequeño a propósito: mejor una
herramienta que hace bien una cosa que una grande a medias.

## Lo más útil ahora mismo

1. **Tablas de precios de otras ciudades** — un CSV como
   `data/precios-mercado-bogota-2026-12.csv`, con ciudad y fecha claras.
   Solo precios que puedas respaldar (cotización real anonimizada o
   lista de proveedor con fecha).
2. **Más ejemplos** — baño solo, cocina solo, local comercial, con sus
   partidas en JSON + CSV, anonimizados.
3. **Documentación** — traducción del README a portugués, o una guía
   paso a paso para alguien que nunca ha hecho un presupuesto.
4. **Código** — mejoras al motor (exportar a Excel, PDF, o un `pyproject`
   instalable completo), siempre con tests.

## Reglas

- **Nada de cifras inventadas.** Todo precio o total lleva su fuente
  (ciudad, fecha, origen) o se marca explícitamente como ejemplo.
- **Nada de datos personales.** Los ejemplos se anonimizan: sin nombres de
  clientes, direcciones, teléfonos ni correos.
- **Español primero.** El código y los comentarios pueden estar en inglés,
  pero la documentación de usuario va en español.
- **Tests para todo cambio de cálculo.** `python -m unittest discover -s tests`
  debe pasar antes de abrir un PR.
- Sin dependencias externas: solo la biblioteca estándar de Python.

## Cómo proponer un cambio

1. Haz un fork y crea una rama (`git checkout -b precios-medellin`).
2. Haz tus cambios con tests si tocan cálculos.
3. Corre `python -m unittest discover -s tests -v` y
   `python -m costo_obra example`.
4. Abre un pull request describiendo qué cambia y de dónde salen los datos.

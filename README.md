# costo-obra

**Costeo abierto para remodelaciones pequeñas en Latinoamérica.**

Una herramienta pequeña, gratis y en español para que un remodelador
independiente arme un presupuesto itemizado — con costo directo, dirección
de obra, AIU e IVA — sin pagar software empresarial ni cotizar "a ojo".

> **Proyecto nuevo.** Publicado en diciembre de 2026. Todavía no tiene
> descargas, estrellas ni usuarios registrados. Si te sirve, úsalo y cuéntanos
> cómo te fue: eso es lo que lo hará crecer.

---

## El problema

En Colombia y en buena parte de Latinoamérica, una remodelación pequeña
— un apartamento, una cocina, un baño — se cotiza de dos maneras:

1. **A ojo**, en una hoja o por WhatsApp, sin estructura y sin margen claro.
2. **Con software empresarial**, caro y en inglés, pensado para constructoras
   grandes, no para un contratista de dos o tres personas.

No había una herramienta libre, en español, que hiciera lo básico bien:
partidas con cantidad y precio unitario, subtotales por capítulo, AIU
desglosado e IVA calculado como se calcula en obra. Este proyecto es eso.

## Uso rápido

Requisitos: Python 3.10 o superior. Sin dependencias externas.

```bash
git clone https://github.com/[CONFIRM: tu-usuario]/costo-obra.git
cd costo-obra
python -m costo_obra example
```

Eso imprime el presupuesto del ejemplo incluido: una remodelación real
(anonimizada) de un apartamento de 32 m² en Bogotá, diciembre de 2026.

```text
Ejemplo: remodelación apartamento 32 m² — Bogotá (dic 2026)
============================================================

A — Demolición y escombros
  Demolición muro ladrillo — 5.4 m² x $35.000 = $190.000
  ...
Costo directo: $53.900.000
Dirección de obra / supervisión (3%): $1.617.000
AIU (18% = Adm. 8% + Imprev. 3% + Util. 7%): $9.702.000
Subtotal: $65.219.000
IVA (19% sobre AIU): $1.843.380
TOTAL: $67.062.380
```

### La alternativa del IVA

Por defecto el IVA se calcula sobre el AIU, que es la práctica habitual en
obra en Colombia. Algunos contadores prefieren calcularlo sobre el subtotal
completo, lo que sube el total del ejemplo a **$77.610.610**. Puedes verlo con:

```bash
python -m costo_obra example --iva-full
```

Es una decisión contable, no de la herramienta: **consulta a tu contador**
cuál aplica a tu caso antes de firmar una cotización.

## Usarlo en tu propio proyecto

```python
from decimal import Decimal
from costo_obra.engine import LineItem, Quote, render

quote = Quote("Remodelación cocina — [tu proyecto]", items=[
    LineItem("Cocina", "Muebles bajos RH melamina", Decimal("4.0"), "ml", 950_000),
    LineItem("Cocina", "Piedra sinterizada instalada", Decimal("8"), "m²", 950_000),
])
print(render(quote))
```

Cada partida es cantidad × precio unitario. Si tu cotización redondea un
total de línea, puedes fijarlo con el parámetro `total=` y se respeta tal cual.

Las tasas se pueden cambiar por proyecto:

```python
Quote("Mi obra", items=[...],
      supervision_rate=Decimal("0.05"),  # 5% en vez de 3%
      aiu_rate=Decimal("0.15"),          # 15% en vez de 18%
      iva_rate=Decimal("0.19"))
```

## Datos incluidos

| Archivo | Contenido |
|---|---|
| `data/ejemplo-apartamento-32m2.json` | El ejemplo completo: 51 partidas en 11 capítulos. |
| `data/ejemplo-apartamento-32m2.csv` | El mismo ejemplo en CSV, para abrir en Excel o Sheets. |
| `data/precios-mercado-bogota-2026-12.csv` | Tabla de precios unitarios de ejemplo, Bogotá, dic 2026. |

**Sobre los precios:** son precios de mercado de ejemplo, tomados de una
cotización real de diciembre de 2026 y anonimizados. No son tarifas internas
de ninguna empresa. Los precios cambian por ciudad, proveedor y fecha:
verifica los tuyos antes de cotizar.

## Tests

```bash
python -m unittest discover -s tests -v
```

Los tests verifican, entre otras cosas, que el ejemplo reproduce el total
original de la cotización: **$67.062.380**, y que la alternativa de IVA
sobre el subtotal completo da **$77.610.610**.

## Alcance y límites

- Esto es una **calculadora de presupuestos**, no asesoría legal, fiscal ni
  estructural. No reemplaza la visita técnica: en el ejemplo, el muro a
  demoler se presupuesta como tabique no estructural y hay que confirmarlo
  en sitio antes de demoler.
- Las cantidades del ejemplo son aproximadas según plano; toda cotización
  real debe re-medición en obra.
- Los precios son de diciembre de 2026 y de Bogotá. En otra ciudad o en
  otra fecha, ajústalos.

## Contribuir

Ver [CONTRIBUTING.md](CONTRIBUTING.md). Las contribuciones más útiles ahora
mismo: tablas de precios de otras ciudades, traducción de la documentación y
ejemplos de otros tipos de obra (baño solo, cocina solo, local comercial).

## Licencia

MIT — ver [LICENSE](LICENSE).

---

## English summary

**costo-obra** is a small, free, Spanish-first open-source costing toolkit
for small remodeling contractors in Latin America. It builds itemized
budgets (line items by quantity and unit price, direct cost, 3% site
supervision, 18% AIU — administration, contingency and profit — and 19%
VAT on the AIU), with an included worked example: a real, anonymized
32 m² apartment remodel in Bogotá, December 2026, totaling COP
$67,062,380. No dependencies beyond Python 3.10+. Run
`python -m costo_obra example` to see it. New project (December 2026):
no downloads, stars or users yet. MIT licensed.

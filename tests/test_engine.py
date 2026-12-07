"""Tests de costo-obra.

El test principal reproduce el ejemplo anonimizado y verifica que el total
coincide con la cotización original: $67.062.380.
"""

import unittest
from decimal import Decimal
from pathlib import Path

from costo_obra.engine import LineItem, Quote, format_cop
from costo_obra.example import load_example

EXPECTED_TOTAL = 67_062_380
EXPECTED_DIRECT = 53_900_000
EXPECTED_SUPERVISION = 1_617_000
EXPECTED_AIU = 9_702_000
EXPECTED_SUBTOTAL = 65_219_000
EXPECTED_IVA = 1_843_380
EXPECTED_TOTAL_IVA_FULL = 77_610_610


class TestExample(unittest.TestCase):
    def test_example_reproduces_original_quote_total(self):
        quote = load_example()
        self.assertEqual(quote.direct_cost(), EXPECTED_DIRECT)
        self.assertEqual(quote.supervision(), EXPECTED_SUPERVISION)
        self.assertEqual(quote.aiu(), EXPECTED_AIU)
        self.assertEqual(quote.subtotal(), EXPECTED_SUBTOTAL)
        self.assertEqual(quote.iva(), EXPECTED_IVA)
        self.assertEqual(quote.total(), EXPECTED_TOTAL)

    def test_example_category_subtotals(self):
        quote = load_example()
        subs = quote.category_subtotals()
        self.assertEqual(subs["A — Demolición y escombros"], 600_000)
        self.assertEqual(subs["B — Piso SPC"], 4_270_000)
        self.assertEqual(subs["C — Cielo raso drywall"], 4_505_000)
        self.assertEqual(subs["D — Guardaescobas y puertas"], 3_530_000)
        self.assertEqual(subs["E — Cocina"], 21_825_000)
        self.assertEqual(subs["F — Cuarto de ropas"], 3_340_000)
        self.assertEqual(subs["G — Baño"], 6_330_000)
        self.assertEqual(subs["H — Centro de entretenimiento"], 2_000_000)
        self.assertEqual(subs["I — Closet alcoba principal"], 4_770_000)
        self.assertEqual(subs["J — Instalaciones eléctricas"], 1_780_000)
        self.assertEqual(subs["K — Generales de obra"], 950_000)

    def test_example_item_count(self):
        # 51 partidas en la cotización original (3+4+2+3+12+7+12+2+1+2+3).
        quote = load_example()
        self.assertEqual(len(quote.items), 51)

    def test_iva_on_full_subtotal_alternative(self):
        # Alternativa conservadora: IVA 19% sobre el subtotal completo.
        quote = load_example()
        quote.iva_on_full_subtotal = True
        self.assertEqual(quote.iva(), 12_391_610)
        self.assertEqual(quote.total(), EXPECTED_TOTAL_IVA_FULL)

    def test_aiu_breakdown_sums_to_aiu(self):
        quote = load_example()
        breakdown = quote.aiu_breakdown()
        self.assertEqual(breakdown["administracion"], 4_312_000)  # 8%
        self.assertEqual(breakdown["imprevistos"], 1_617_000)     # 3%
        self.assertEqual(breakdown["utilidad"], 3_773_000)        # 7%
        self.assertEqual(sum(breakdown.values()), quote.aiu())


class TestEngine(unittest.TestCase):
    def test_line_total_computed_when_not_given(self):
        item = LineItem("X", "Prueba", Decimal("2.5"), "m²", 100_000)
        self.assertEqual(item.line_total(), 250_000)

    def test_line_total_uses_stated_total_when_given(self):
        # Las cotizaciones reales redondean totales de línea; se respeta el valor.
        item = LineItem("X", "Prueba", Decimal("28.6"), "m²", 30_000, total=860_000)
        self.assertEqual(item.line_total(), 860_000)

    def test_empty_quote_totals_zero(self):
        quote = Quote("Vacío")
        self.assertEqual(quote.direct_cost(), 0)
        self.assertEqual(quote.total(), 0)

    def test_custom_rates(self):
        quote = Quote(
            "Prueba",
            items=[LineItem("X", "A", Decimal("1"), "glb", 1_000_000)],
            supervision_rate=Decimal("0.05"),
            aiu_rate=Decimal("0.10"),
            iva_rate=Decimal("0.19"),
        )
        self.assertEqual(quote.supervision(), 50_000)
        self.assertEqual(quote.aiu(), 100_000)
        self.assertEqual(quote.subtotal(), 1_150_000)
        self.assertEqual(quote.iva(), 19_000)
        self.assertEqual(quote.total(), 1_169_000)

    def test_format_cop(self):
        self.assertEqual(format_cop(67_062_380), "$67.062.380")
        self.assertEqual(format_cop(0), "$0")
        self.assertEqual(format_cop(1_000), "$1.000")


class TestDataFiles(unittest.TestCase):
    def test_example_json_and_csv_exist(self):
        data = Path(__file__).resolve().parent.parent / "data"
        self.assertTrue((data / "ejemplo-apartamento-32m2.json").exists())
        self.assertTrue((data / "ejemplo-apartamento-32m2.csv").exists())
        self.assertTrue((data / "precios-mercado-bogota-2026-12.csv").exists())


if __name__ == "__main__":
    unittest.main()

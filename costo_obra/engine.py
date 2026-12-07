"""costo-obra: motor de costeo para remodelaciones pequeñas.

Calcula presupuestos por partidas con la estructura habitual en Colombia:
costo directo + dirección de obra + AIU + IVA.

Todas las cantidades son pesos colombianos (COP) enteros, sin centavos.
Los porcentajes se calculan con Decimal para evitar errores de redondeo.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

# Tasas por defecto (práctica habitual en obra en Colombia).
DEFAULT_SUPERVISION_RATE = Decimal("0.03")  # Dirección de obra / supervisión
DEFAULT_AIU_RATE = Decimal("0.18")           # Adm. 8% + Imprevistos 3% + Utilidad 7%
DEFAULT_AIU_ADMIN = Decimal("0.08")
DEFAULT_AIU_CONTINGENCY = Decimal("0.03")
DEFAULT_AIU_PROFIT = Decimal("0.07")
DEFAULT_IVA_RATE = Decimal("0.19")           # IVA sobre el AIU (ver nota en README)


def _money(value: Decimal) -> int:
    """Redondea un Decimal a pesos enteros (mitad hacia arriba)."""
    return int(value.quantize(Decimal("1"), rounding=ROUND_HALF_UP))


@dataclass
class LineItem:
    """Una partida del presupuesto.

    ``total`` es opcional: si se da, se usa tal cual (las cotizaciones reales
    suelen redondear los totales de línea); si no se da, se calcula como
    cantidad x precio unitario.
    """

    category: str
    description: str
    quantity: Decimal
    unit: str
    unit_price: int
    total: int | None = None

    def line_total(self) -> int:
        if self.total is not None:
            return self.total
        return _money(self.quantity * Decimal(self.unit_price))


@dataclass
class Quote:
    """Un presupuesto completo: partidas + cargos + impuestos."""

    title: str
    items: list[LineItem] = field(default_factory=list)
    supervision_rate: Decimal = DEFAULT_SUPERVISION_RATE
    aiu_rate: Decimal = DEFAULT_AIU_RATE
    iva_rate: Decimal = DEFAULT_IVA_RATE
    iva_on_full_subtotal: bool = False

    def direct_cost(self) -> int:
        return sum(item.line_total() for item in self.items)

    def supervision(self) -> int:
        return _money(Decimal(self.direct_cost()) * self.supervision_rate)

    def aiu(self) -> int:
        return _money(Decimal(self.direct_cost()) * self.aiu_rate)

    def aiu_breakdown(self) -> dict[str, int]:
        direct = Decimal(self.direct_cost())
        return {
            "administracion": _money(direct * DEFAULT_AIU_ADMIN),
            "imprevistos": _money(direct * DEFAULT_AIU_CONTINGENCY),
            "utilidad": _money(direct * DEFAULT_AIU_PROFIT),
        }

    def subtotal(self) -> int:
        return self.direct_cost() + self.supervision() + self.aiu()

    def iva_base(self) -> int:
        """Base del IVA: el AIU por defecto, o el subtotal completo si se pide."""
        return self.subtotal() if self.iva_on_full_subtotal else self.aiu()

    def iva(self) -> int:
        return _money(Decimal(self.iva_base()) * self.iva_rate)

    def total(self) -> int:
        return self.subtotal() + self.iva()

    def category_subtotals(self) -> dict[str, int]:
        totals: dict[str, int] = {}
        for item in self.items:
            totals[item.category] = totals.get(item.category, 0) + item.line_total()
        return totals


def format_cop(amount: int) -> str:
    """$67.062.380 — formato colombiano con punto como separador de miles."""
    return "$" + f"{amount:,}".replace(",", ".")


def render(quote: Quote) -> str:
    """Presupuesto itemizado en texto plano, listo para imprimir o pegar."""
    lines = [quote.title, "=" * len(quote.title), ""]
    current_category = None
    for item in quote.items:
        if item.category != current_category:
            current_category = item.category
            lines.append("")
            lines.append(current_category)
        qty = f"{item.quantity.normalize():f}"
        lines.append(
            f"  {item.description} — {qty} {item.unit} x "
            f"{format_cop(item.unit_price)} = {format_cop(item.line_total())}"
        )
    lines.append("")
    lines.append(f"Costo directo: {format_cop(quote.direct_cost())}")
    lines.append(
        f"Dirección de obra / supervisión "
        f"({quote.supervision_rate * 100:.0f}%): {format_cop(quote.supervision())}"
    )
    breakdown = quote.aiu_breakdown()
    lines.append(
        f"AIU ({quote.aiu_rate * 100:.0f}% = Adm. 8% + Imprev. 3% + Util. 7%): "
        f"{format_cop(quote.aiu())}"
    )
    lines.append(
        f"    Adm. {format_cop(breakdown['administracion'])} · "
        f"Imprev. {format_cop(breakdown['imprevistos'])} · "
        f"Util. {format_cop(breakdown['utilidad'])}"
    )
    lines.append(f"Subtotal: {format_cop(quote.subtotal())}")
    base_label = "subtotal" if quote.iva_on_full_subtotal else "AIU"
    lines.append(
        f"IVA ({quote.iva_rate * 100:.0f}% sobre {base_label}): "
        f"{format_cop(quote.iva())}"
    )
    lines.append(f"TOTAL: {format_cop(quote.total())}")
    return "\n".join(lines)

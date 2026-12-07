"""Ejemplo incluido: remodelación de un apartamento de 32 m² en Bogotá.

Los datos viven en data/ejemplo-apartamento-32m2.json. Este módulo solo los
carga y construye el Quote; no hay cifras inventadas aquí.
"""

from __future__ import annotations

import json
from decimal import Decimal
from pathlib import Path

from .engine import LineItem, Quote

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


def load_example(path: Path | None = None) -> Quote:
    """Carga el ejemplo anonimizado y devuelve el presupuesto calculado."""
    path = path or DATA_DIR / "ejemplo-apartamento-32m2.json"
    raw = json.loads(path.read_text(encoding="utf-8"))
    items = [
        LineItem(
            category=item["categoria"],
            description=item["descripcion"],
            quantity=Decimal(str(item["cantidad"])),
            unit=item["unidad"],
            unit_price=item["precio_unitario"],
            total=item.get("total"),
        )
        for item in raw["partidas"]
    ]
    return Quote(
        title=raw["titulo"],
        items=items,
        supervision_rate=Decimal(str(raw.get("supervision_pct", 3))) / 100,
        aiu_rate=Decimal(str(raw.get("aiu_pct", 18))) / 100,
        iva_rate=Decimal(str(raw.get("iva_pct", 19))) / 100,
    )

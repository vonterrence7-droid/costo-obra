"""CLI de costo-obra.

Uso:
    python -m costo_obra example              # presupuesto del ejemplo
    python -m costo_obra example --iva-full   # IVA sobre el subtotal completo
"""

from __future__ import annotations

import argparse
import sys

from .engine import render
from .example import load_example


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="costo-obra",
        description="Costeo de remodelaciones pequeñas (COP).",
    )
    sub = parser.add_subparsers(dest="command", required=True)

    example = sub.add_parser("example", help="Imprime el presupuesto del ejemplo.")
    example.add_argument(
        "--iva-full",
        action="store_true",
        help="Calcula el IVA sobre el subtotal completo en vez de sobre el AIU.",
    )
    args = parser.parse_args(argv)

    if args.command == "example":
        quote = load_example()
        if args.iva_full:
            quote.iva_on_full_subtotal = True
            print(render(quote))
            print()
            print(
                "Nota: el IVA sobre el subtotal completo es la alternativa "
                "conservadora. Consulta a tu contador cuál aplica a tu caso."
            )
        else:
            print(render(quote))
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main())

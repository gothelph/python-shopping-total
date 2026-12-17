"""Посчитать стоимость списка покупок."""

import argparse
import re
from decimal import Decimal

ITEM = re.compile(r"([0-9]{1,12}(?:[.,][0-9]{1,2})?)[xX]([1-9][0-9]{0,5})")


def parse_item(value: str) -> tuple[Decimal, int]:
    match = ITEM.fullmatch(value)
    if not match:
        raise argparse.ArgumentTypeError("Введите цену и количество в формате 49.90x3.")
    price, quantity = match.groups()
    return Decimal(price.replace(",", ".")), int(quantity)


def main() -> None:
    parser = argparse.ArgumentParser(description="Сумма покупок")
    parser.add_argument("items", nargs="+", type=parse_item, metavar="ЦЕНАxКОЛИЧЕСТВО")
    args = parser.parse_args()
    total = Decimal("0")
    for price, quantity in args.items:
        subtotal = price * quantity
        print(f"{price:.2f} × {quantity} = {subtotal:.2f}")
        total += subtotal
    print(f"Итого: {total:.2f}")


if __name__ == "__main__":
    main()

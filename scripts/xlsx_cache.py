"""Записывает в .xlsx посчитанные значения формул.

openpyxl сохраняет только формулы. Excel и Google Таблицы пересчитают их сами, а просмотр файла
на iPhone, в почте и в Telegram берет сохраненное значение и без него показывает нули.
Нужен пакет formulas: pip install formulas.
"""
from __future__ import annotations

import re
import shutil
import tempfile
import zipfile
from pathlib import Path
from xml.sax.saxutils import escape

import formulas
from openpyxl import load_workbook


def cache_values(path: Path) -> int:
    """Считает книгу и дописывает значения в каждую ячейку с формулой. Возвращает число ячеек."""
    solution = formulas.ExcelModel().loads(str(path)).finish().calculate()
    values: dict[tuple[str, str], object] = {}
    for key, cell in solution.items():
        m = re.fullmatch(r"'\[[^\]]+\](.+)'!([A-Z]+\d+)", str(key))
        if m:
            values[(m.group(1).upper(), m.group(2))] = cell.value[0, 0]
    names = load_workbook(path, read_only=True).sheetnames
    done = 0
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / path.name
        with zipfile.ZipFile(path) as src, zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
            for item in src.infolist():
                data = src.read(item.filename)
                m = re.fullmatch(r"xl/worksheets/sheet(\d+)\.xml", item.filename)
                if m:
                    sheet = names[int(m.group(1)) - 1].upper()

                    def fill(cell: re.Match) -> str:
                        nonlocal done
                        value = values[(sheet, cell.group(1))]
                        done += 1
                        if isinstance(value, str):
                            return f'<c r="{cell.group(1)}"{cell.group(2)} t="str">{cell.group(3)}<v>{escape(value)}</v></c>'
                        return f'<c r="{cell.group(1)}"{cell.group(2)}>{cell.group(3)}<v>{float(value):.15g}</v></c>'

                    text = data.decode("utf-8")
                    data = re.sub(r'<c r="([A-Z]+\d+)"((?: s="\d+")?)>(<f>[^<]*</f>)<v ?/?>(?:</v>)?</c>', fill, text).encode("utf-8")
                dst.writestr(item, data)
        shutil.copyfile(out, path)
    return done

#!/usr/bin/env python3
"""Файлы для /tablica-nakopleniy/, /treker-nakopleniy/ и /finansovyy-plan-na-2027-god/.

Собирает landing/files/*.xlsx (нужны openpyxl и formulas) и *.pdf (нужен установленный Google Chrome, печать без окна).
Запуск: python3 scripts/build_savings_files.py
"""
from __future__ import annotations

import html
import subprocess
import tempfile
from pathlib import Path

from openpyxl import Workbook
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.worksheet.datavalidation import DataValidation

from xlsx_cache import cache_values

FILES = Path(__file__).resolve().parents[1] / "landing" / "files"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
LIME = PatternFill("solid", fgColor="CEF16C")
GREY = PatternFill("solid", fgColor="F2F2F6")
INPUT = PatternFill("solid", fgColor="FFFBE6")
BOLD = Font(bold=True)
TITLE = Font(bold=True, size=16)
NOTE = Font(italic=True, color="666666")
THIN = Border(bottom=Side(style="thin", color="DDDDDD"))
RUB = '#,##0" ₽"'
MONTHS = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]


def head(ws, title: str, note: str, widths: list[int]) -> None:
    for i, w in enumerate(widths):
        ws.column_dimensions["ABCDEFGHIJKLMNOP"[i]].width = w
    ws["A1"], ws["A2"] = title, note
    ws["A1"].font, ws["A2"].font = TITLE, NOTE


def labels(ws, row: int, names: list[str]) -> None:
    for i, name in enumerate(names, 1):
        c = ws.cell(row, i, name)
        c.font, c.fill, c.alignment = BOLD, GREY, Alignment(wrap_text=True, vertical="center")


def scheme(wb: Workbook, title: str, heading: str, unit: str, count: int, step: int, formula: str) -> None:
    """Лист со схемой: шаг в B4, строки с 8-й, отметка «да» в колонке C."""
    ws = wb.create_sheet(title)
    head(ws, heading, "Меняйте желтую ячейку. В колонке «Отложено» выбирайте «да». Шаблон от kubysh.com", [16, 18, 14, 20])
    last = 7 + count
    ws["A4"], ws["B4"] = "Шаг, ₽", step
    ws["B4"].fill = INPUT
    ws["A5"], ws["B5"] = "Итог в конце", f"=SUM(B8:B{last})"
    ws["C4"], ws["D4"] = "Уже отложено", f'=SUMIF(C8:C{last},"да",B8:B{last})'
    ws["C5"], ws["D5"] = "Осталось", "=B5-D4"
    for cell in ("A4", "A5", "C4", "C5"):
        ws[cell].font = BOLD
    for cell in ("B4", "B5", "D4", "D5"):
        ws[cell].number_format, ws[cell].font = RUB, BOLD
    ws["B5"].fill = LIME
    labels(ws, 7, [unit, "Взнос", "Отложено", "Накоплено по плану"])
    for n in range(1, count + 1):
        r = 7 + n
        ws.cell(r, 1, n)
        ws.cell(r, 2, formula.format(r=r)).number_format = RUB
        ws.cell(r, 3).fill = INPUT
        ws.cell(r, 4, f"=SUM(B$8:B{r})").number_format = RUB
        for col in range(1, 5):
            ws.cell(r, col).border = THIN
    dv = DataValidation(type="list", formula1='"да"', allow_blank=True)
    ws.add_data_validation(dv)
    dv.add(f"C8:C{last}")
    ws.conditional_formatting.add(f"A8:D{last}", FormulaRule(formula=['$C8="да"'], fill=LIME))
    ws.freeze_panes = "A8"
    ws.page_setup.paperSize, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 9, 1, 0
    ws.sheet_properties.pageSetUpPr.fitToPage = True


def savings_workbook() -> None:
    wb = Workbook()
    wb.remove(wb.active)
    scheme(wb, "52 недели", "Таблица накоплений: 52 недели", "Неделя", 52, 100, "=A{r}*$B$4")
    scheme(wb, "52 недели наоборот", "52 недели наоборот: сначала крупные взносы", "Неделя", 52, 100, "=(53-A{r})*$B$4")
    scheme(wb, "365 дней", "Таблица накоплений: 365 дней", "День", 365, 1, "=A{r}*$B$4")
    scheme(wb, "100 конвертов", "100 конвертов: вычеркивайте в любом порядке", "Конверт", 100, 10, "=A{r}*$B$4")
    scheme(wb, "100 дней", "100 000 ₽ за 100 дней ровными взносами", "День", 100, 1000, "=$B$4")
    wb.save(FILES / "tablica-nakopleniy-kubysh.xlsx")
    cache_values(FILES / "tablica-nakopleniy-kubysh.xlsx")


def plan_workbook() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "План 2027"
    head(ws, "Финансовый план на 2027 год", "Желтые ячейки заполняете вы, остальное считается само. Внутри пример: февраль и март в нем нарочно не сходятся. Шаблон от kubysh.com", [30, 14, 14, 16, 16, 16])
    labels(ws, 4, ["Цель", "Сумма", "Уже есть", "Месяц цели (1–12)", "Взнос в месяц"])
    goals = [("Резерв на 1 месяц", 60000, 0, 6), ("Отпуск", 150000, 30000, 6), ("Подарки к Новому году", 24000, 0, 12), (None, None, None, None), (None, None, None, None)]
    for i, goal in enumerate(goals):
        r = 5 + i
        for col, value in enumerate(goal, 1):
            c = ws.cell(r, col, value)
            c.fill = INPUT
            if col in (2, 3):
                c.number_format = RUB
        ws.cell(r, 5, f'=IF(OR(B{r}="",D{r}=""),0,MAX(0,B{r}-C{r})/D{r})').number_format = RUB
    dv = DataValidation(type="whole", operator="between", formula1="1", formula2="12", allow_blank=True, showErrorMessage=True, error="Введите номер месяца от 1 до 12")
    ws.add_data_validation(dv)
    dv.add("D5:D9")
    labels(ws, 12, ["Месяц", "Доход", "Обязательные платежи", "Обычная жизнь", "Крупные траты", "Взносы в цели"])
    for i, name in enumerate(("Остаток", "Подсказка")):
        c = ws.cell(12, 7 + i, name)
        c.font, c.fill = BOLD, GREY
    ws.column_dimensions["G"].width, ws.column_dimensions["H"].width = 16, 44
    big = {2: 5000, 3: 5000, 9: 15000, 11: 12000}
    for m, name in enumerate(MONTHS, 1):
        r = 12 + m
        ws.cell(r, 1, name)
        for col, value in ((2, 120000), (3, 45000), (4, 40000), (5, big.get(m, 0))):
            c = ws.cell(r, col, value)
            c.fill, c.number_format = INPUT, RUB
        ws.cell(r, 6, f'=SUMIF($D$5:$D$9,">={m}",$E$5:$E$9)').number_format = RUB
        ws.cell(r, 7, f"=B{r}-C{r}-D{r}-E{r}-F{r}").number_format = RUB
        ws.cell(r, 8, f'=IF(G{r}<0,"Не сходится: сдвиньте срок цели или крупную трату",IF(F{r}>B{r}*0.25,"Взносы больше 25% дохода, план напряженный","Сходится"))')
        for col in range(1, 9):
            ws.cell(r, col).border = THIN
    ws.cell(25, 1, "Год")
    for col, letter in enumerate("BCDEFG", 2):
        ws.cell(25, col, f"=SUM({letter}13:{letter}24)").number_format = RUB
    for col in range(1, 9):
        ws.cell(25, col).font, ws.cell(25, col).fill = BOLD, LIME
    ws.conditional_formatting.add("G13:H24", FormulaRule(formula=["$G13<0"], font=Font(bold=True, color="C62828")))
    ws.freeze_panes = "B13"
    ws.page_setup.orientation, ws.page_setup.paperSize, ws.page_setup.fitToHeight = "landscape", 9, 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(FILES / "finansovyy-plan-2027-kubysh.xlsx")
    cache_values(FILES / "finansovyy-plan-2027-kubysh.xlsx")


STYLE = """@page{size:A4;margin:13mm}*{box-sizing:border-box}body{margin:0;color:#111;font:13px/1.35 -apple-system,Arial,sans-serif}h1{font-size:27px;margin:0 0 4px}p{margin:0 0 12px;color:#444}
.grid{display:grid;gap:5px}.grid i{display:flex;align-items:center;justify-content:center;border:1px solid #777;border-radius:6px;font-style:normal;color:#555}.line{display:flex;gap:18px;margin:0 0 14px}.line div{flex:1;border-bottom:1px solid #777;padding-bottom:3px;color:#444;height:24px}
.weeks{columns:2;column-gap:9mm}table{width:100%;border-collapse:collapse;font-size:12.5px}td,th{padding:4.6px 5px;border-bottom:1px solid #ccc;text-align:right}td:first-child,th:first-child{text-align:left}.box{display:inline-block;width:13px;height:13px;border:1px solid #777;border-radius:3px;vertical-align:-2px}footer{margin-top:10px;color:#666;font-size:11px}"""
FOOT = "<footer>kubysh.com: бесплатные таблицы и калькуляторы накоплений</footer>"


def money(n: int) -> str:
    return f"{n:,}".replace(",", " ") + " ₽"


def tracker_page(total: int | None, count: int) -> str:
    title = f"Трекер накоплений: {money(total)}" if total else "Трекер накоплений"
    text = f"Одна клетка {money(total // count)}. Отложили сумму, закрасили клетку." if total else "Впишите цель и сумму. Разделите сумму на 100: столько стоит одна клетка."
    height = 21 if count == 50 else 20
    cols = 5 if count == 50 else 10
    label = f"{total // count:,}".replace(",", " ") if total else ""
    cells = "".join(f"<i>{label}</i>" for _ in range(count))
    return (f"<h1>{html.escape(title)}</h1><p>{text}</p><div class='line'><div>На что коплю:</div><div>К какому месяцу:</div></div>"
            f"<div class='grid' style='grid-template-columns:repeat({cols},1fr);grid-auto-rows:{height}mm'>{cells}</div>{FOOT}")


def weeks_page(step: int = 100) -> str:
    def part(a: int, b: int) -> str:
        rows = "".join(f"<tr><td>{w}</td><td>{money(step * w)}</td><td>{money(step * w * (w + 1) // 2)}</td><td><span class='box'></span></td></tr>" for w in range(a, b + 1))
        return f"<table><tr><th>Неделя</th><th>Взнос</th><th>Накоплено</th><th></th></tr>{rows}</table>"
    return f"<h1>52 недели накоплений</h1><p>Шаг {step} ₽, за год {money(1378 * step)}. Отложили взнос, поставили галочку.</p><div style='display:flex;gap:9mm'>{part(1, 26)}{part(27, 52)}</div>{FOOT}"


def pdf(name: str, title: str, body: str) -> None:
    with tempfile.TemporaryDirectory() as tmp:
        src = Path(tmp) / "page.html"
        src.write_text(f"<!doctype html><html lang='ru'><head><meta charset='utf-8'><title>{html.escape(title)}</title><style>{STYLE}</style></head><body>{body}</body></html>", encoding="utf-8")
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={tmp}/profile", "--no-pdf-header-footer",
                        f"--print-to-pdf={FILES / name}", src.as_uri()], check=True, capture_output=True, timeout=60)


def main() -> None:
    savings_workbook()
    plan_workbook()
    pdf("tablica-52-nedeli-kubysh.pdf", "Таблица накоплений: 52 недели", weeks_page())
    pdf("treker-nakopleniy-50000-kubysh.pdf", "Трекер накоплений на 50 000 рублей", tracker_page(50000, 50))
    pdf("treker-nakopleniy-100000-kubysh.pdf", "Трекер накоплений на 100 000 рублей", tracker_page(100000, 100))
    pdf("treker-nakopleniy-300000-kubysh.pdf", "Трекер накоплений на 300 000 рублей", tracker_page(300000, 100))
    pdf("treker-nakopleniy-pustoy-kubysh.pdf", "Трекер накоплений: пустой шаблон", tracker_page(None, 100))


if __name__ == "__main__":
    main()

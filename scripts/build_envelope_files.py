#!/usr/bin/env python3
"""Файлы для /metod-konvertov/ (PDF и Excel) и бланк по дням для /tablica-dohodov-i-rashodov/.

Окружение то же, что у build_savings_files.py. Запуск: python3 scripts/build_envelope_files.py
"""
from __future__ import annotations

from openpyxl import Workbook

from build_savings_files import BOLD, FILES, FOOT, INPUT, LIME, RUB, THIN, head, labels, pdf
from seo_pages_20261229 import ENVELOPES, LIFE
from xlsx_cache import cache_values

LABELS = [n for n, _ in ENVELOPES] + ["", "", ""]
CSS = """<style>.cut{display:grid;grid-template-columns:1fr 1fr;gap:0}.cut div{border:1px dashed #888;height:44mm;padding:6mm;display:flex;flex-direction:column;justify-content:space-between}
.cut b{font-size:21px;min-height:26px;border-bottom:1px solid #777;padding-bottom:3px}.cut span{display:flex;justify-content:space-between;gap:8mm;color:#444}.cut span i{flex:1;border-bottom:1px solid #777;font-style:normal}
.page{break-after:page}.tab{table-layout:fixed}.tab td,.tab th{border:1px solid #999;text-align:center;height:14mm;padding:0 4px}.tab td:first-child,.tab th:first-child{text-align:left}.days td,.days th{height:7.05mm;font-size:11.5px}</style>"""


def envelope_pages() -> str:
    cards = "".join(f"<div><b>{n}</b><span>На период:<i></i></span><span>До какого числа:<i></i></span></div>" for n in LABELS)
    rows = "".join(f"<tr><td>{n}</td>" + "<td></td>" * 7 + "</tr>" for n in LABELS + ["Всего"])
    return (CSS + f"<div class='page'><h1>Подписи для конвертов</h1><p>Вырежьте по пунктиру и наклейте. Три последних без названия: впишите свое.</p><div class='cut'>{cards}</div>{FOOT}</div>"
            "<h1>Остатки в конвертах</h1><p>В день получки впишите план. Раз в неделю записывайте, сколько осталось.</p>"
            "<div class='line'><div>Получка:</div><div>Следующая получка:</div><div>Денег на жизнь:</div></div>"
            "<table class='tab'><tr><th style='width:27%'>Конверт</th><th>План</th><th>1-я нед.</th><th>2-я нед.</th><th>3-я нед.</th><th>4-я нед.</th><th>5-я нед.</th><th>Итог</th></tr>"
            f"{rows}</table><p style='margin-top:14px'>Конверт опустел раньше срока: доложите из соседнего, а не из накоплений. Если это случилось второй раз подряд, увеличьте сумму в плане.</p>{FOOT}")


def blank_page() -> str:
    names = ["Продукты", "Кафе", "Транспорт", "Дом", "Здоровье", "Другое", "За день", "Осталось"]
    rows = "".join(f"<tr><td>{d}</td>" + "<td></td>" * len(names) + "</tr>" for d in range(1, 32))
    return (CSS + "<h1 style='font-size:22px'>Расходы на месяц по дням</h1><div class='line' style='margin-bottom:8px'><div>Месяц:</div><div>Денег на жизнь до получки:</div></div>"
            f"<table class='tab days'><tr><th style='width:8%'>День</th>{''.join(f'<th>{n}</th>' for n in names)}</tr>{rows}<tr><td><b>Итого</b></td>{'<td></td>' * len(names)}</tr></table>{FOOT}")


def workbook() -> None:
    wb = Workbook()
    ws = wb.active
    ws.title = "Конверты"
    head(ws, "Метод конвертов: план и остатки", "Желтые ячейки заполняете вы, остальное считается само. Внутри пример на 80 000 ₽. Шаблон от kubysh.com", [30, 15, 13, 13, 13, 13, 13, 15])
    for r, (name, value) in enumerate((("Получка", 80000), ("Обязательные платежи", 35000), ("На цели", 15000), ("Дней до следующей получки", 30)), 4):
        ws.cell(r, 1, name).font = BOLD
        c = ws.cell(r, 2, value)
        c.fill, c.number_format = INPUT, RUB if r < 7 else "0"
    for r, name, formula in ((4, "На жизнь", "=B4-B5-B6"), (5, "На неделю", "=IF(B7>0,(B4-B5-B6)/B7*7,0)"), (6, "Не разложено", "=E4-B20")):
        ws.cell(r, 4, name).font = BOLD
        c = ws.cell(r, 5, formula)
        c.number_format, c.font = RUB, BOLD
    ws["E4"].fill = LIME
    labels(ws, 9, ["Конверт", "План", "1-я неделя", "2-я неделя", "3-я неделя", "4-я неделя", "5-я неделя", "Осталось"])
    for i in range(10):
        r = 10 + i
        name, value = ENVELOPES[i] if i < len(ENVELOPES) else (None, None)
        for col, v in ((1, name), (2, value), *((c, None) for c in range(3, 8))):
            cell = ws.cell(r, col, v)
            cell.fill = INPUT
            if col > 1:
                cell.number_format = RUB
        ws.cell(r, 8, f"=B{r}-SUM(C{r}:G{r})").number_format = RUB
        for col in range(1, 9):
            ws.cell(r, col).border = THIN
    ws.cell(20, 1, "Всего")
    for col, letter in enumerate("BCDEFGH", 2):
        ws.cell(20, col, f"=SUM({letter}10:{letter}19)").number_format = RUB
    for col in range(1, 9):
        ws.cell(20, col).font, ws.cell(20, col).fill = BOLD, LIME
    ws["A22"] = "В колонки недель пишите, сколько потратили из конверта. «Не разложено» должно быть 0."
    ws.freeze_panes = "B10"
    ws.page_setup.orientation, ws.page_setup.paperSize, ws.page_setup.fitToHeight = "landscape", 9, 1
    ws.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(FILES / "metod-konvertov-kubysh.xlsx")
    cache_values(FILES / "metod-konvertov-kubysh.xlsx")


if __name__ == "__main__":
    assert LIFE == 30000
    workbook()
    pdf("metod-konvertov-kubysh.pdf", "Метод конвертов: подписи и таблица остатков", envelope_pages())
    pdf("blank-rashodov-na-mesyats-kubysh.pdf", "Бланк расходов на месяц по дням", blank_page())

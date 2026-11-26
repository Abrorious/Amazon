#!/usr/bin/env python3
"""Рабочая книга Amazon FBA Toolkit: калькуляторы и трекеры с формулами и примерами.
Запуск: python3 src/make_xlsx.py  ->  Amazon_FBA_Toolkit.xlsx
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
from openpyxl.formatting.rule import CellIsRule
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.utils import get_column_letter

OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Amazon_FBA_Toolkit.xlsx")
BRAND = "0F3D3E"; ACC = "E8A33D"; INP = "FFF4D6"; OUTF = "E8F5EE"; GREY = "F2F4F7"
thin = Side(style="thin", color="D9DEE5"); BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
H = Font(bold=True, color="FFFFFF"); B = Font(bold=True)

wb = Workbook()

def sheet(name, title, note):
    ws = wb.create_sheet(name)
    ws["A1"] = title; ws["A1"].font = Font(bold=True, size=14, color=BRAND)
    ws["A2"] = note; ws["A2"].font = Font(italic=True, color="5B6675")
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    return ws

def header(ws, row, cols, widths=None):
    for i, c in enumerate(cols, 1):
        cell = ws.cell(row=row, column=i, value=c)
        cell.font = H; cell.fill = PatternFill("solid", fgColor=BRAND)
        cell.alignment = Alignment(wrap_text=True, vertical="center"); cell.border = BORDER
    if widths:
        for i, w in enumerate(widths, 1):
            ws.column_dimensions[get_column_letter(i)].width = w
    ws.freeze_panes = ws.cell(row=row + 1, column=1)

def style_range(ws, rng, fill=None, fmt=None, bold=False):
    for row in ws[rng]:
        for c in row:
            c.border = BORDER
            if fill: c.fill = PatternFill("solid", fgColor=fill)
            if fmt: c.number_format = fmt
            if bold: c.font = B

def kv(ws, start, rows, label_w=46, val_w=16):
    """rows: (label, value_or_formula, kind[in/out], fmt, comment)"""
    ws.column_dimensions["A"].width = label_w
    for col in "BCD": ws.column_dimensions[col].width = val_w
    ws.column_dimensions["E"].width = 60
    r = start
    for lab, val, kind, fmt, com in rows:
        ws.cell(row=r, column=1, value=lab).border = BORDER
        c = ws.cell(row=r, column=2, value=val); c.border = BORDER
        if fmt: c.number_format = fmt
        if kind == "in": c.fill = PatternFill("solid", fgColor=INP)
        elif kind == "out": c.fill = PatternFill("solid", fgColor=OUTF); c.font = B
        elif kind == "h":
            ws.cell(row=r, column=1).font = H; ws.cell(row=r, column=1).fill = PatternFill("solid", fgColor=BRAND)
            c.fill = PatternFill("solid", fgColor=BRAND)
        if com: ws.cell(row=r, column=5, value=com).font = Font(color="5B6675")
        r += 1
    return r

# ---------------- README ----------------
ws = wb.active; ws.title = "README"
lines = [
    ("AMAZON FBA TOOLKIT — рабочая книга к учебнику «Amazon FBA Masterclass: UAE & USA»", True),
    ("Обновлено: 26.11.2026. Все расчёты — моделирование; ставки Amazon и пошлины проверяйте по ссылкам в учебнике.", False),
    ("", False),
    ("Цвета ячеек: ЖЁЛТЫЕ — вводите свои данные; ЗЕЛЁНЫЕ — результат формулы (не редактировать); серые — пояснения.", False),
    ("Курс AED/USD закреплён: 3,6725. Курс CNY/USD вводите актуальный (лист Landed_Cost).", False),
    ("", False),
    ("Листы:", True),
    ("1. Product_Research — трекер 100 идей (модуль 6)", False),
    ("2. Product_Scoring — оценка товара 0–100 с автоматическими баллами (модуль 6.10)", False),
    ("3. Supplier_Comparison — сравнение поставщиков в одинаковых условиях (модуль 7)", False),
    ("4. Landed_Cost — полная себестоимость единицы (модули 8, 12)", False),
    ("5. FBA_Profit_Calculator — прибыль на единицу США и ОАЭ, ROI, break-even ACoS (модуль 12)", False),
    ("6. Break_Even — цена безубыточности и прибыль при разном ACoS (модуль 12)", False),
    ("7. PPC_Tracker — метрики кампаний/ключей, max CPC и рекомендации (модуль 14)", False),
    ("8. Inventory_Forecast — точка заказа, страховой запас, дата заказа (модуль 15)", False),
    ("9. Cash_Flow — помесячный денежный поток на 12 месяцев (модуль 12)", False),
    ("10. Monthly_PnL — отчёт о прибылях и убытках по месяцам (модуль 15)", False),
    ("11. Launch_Budget — бюджет запуска и резерв (модуль 12.6)", False),
    ("12. UAE_vs_USA — сравнение ниш на двух рынках (модуль 2)", False),
    ("13. Daily_Checklist — ежедневный, еженедельный и ежемесячный регламент (модуль 15.8)", False),
    ("14. Listing_Template — шаблон листинга со счётчиками символов и байтов (модуль 10)", False),
    ("15. Templates — шаблоны писем поставщикам, логистам и в Amazon", False),
]
for i, (t, b) in enumerate(lines, 1):
    c = ws.cell(row=i, column=1, value=t); c.font = Font(bold=b, size=13 if i == 1 else 11, color=BRAND if b else "1B2430")
ws.column_dimensions["A"].width = 120

# ---------------- Product_Research ----------------
ws = sheet("Product_Research", "Product Research Tracker — трекер идей",
           "Вводите данные по каждой идее. Колонки M–O считаются автоматически: экспресс-проверка цены, веса и правила 3×.")
cols = ["#", "Идея товара", "Рынок (AE/US)", "Категория", "Цена медиана ТОП-10", "Выручка ТОП-10 / мес", "Медиана отзывов ТОП-10",
        "Доля ТОП-3, %", "«bought in past month» у #1", "Вес в упаковке, кг", "Сезонность (пик/среднее)", "Стоп-критерии (да/нет)",
        "Оценка landed cost", "Цена ≥ 3× landed?", "Экспресс-вывод", "Заметки"]
header(ws, 4, cols, [4, 34, 9, 18, 12, 14, 12, 10, 14, 11, 12, 13, 12, 12, 26, 30])
data = [
    [1, "Силиконовые пакеты для еды, 6 шт.", "AE", "Kitchen Storage", 75, 35000, 140, 45, "300+", 0.36, 1.2, "нет", 11.5],
    [2, "Набор силиконовых лопаток", "AE", "Kitchen Utensils", 16, 9000, 278, 60, "300+", 0.3, 1.1, "нет", 9],
    [3, "Бамбуковый органайзер для ящика", "US", "Kitchen Storage", 30, 180000, 900, 40, "1K+", 0.65, 1.3, "нет", 8.24],
]
for i in range(30):
    r = 5 + i
    row = data[i] if i < len(data) else [i + 1] + [None] * 12
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER
        if 2 <= j <= 13 and j != 1: c.fill = PatternFill("solid", fgColor=INP)
    ws.cell(row=r, column=14, value=f'=IF(OR(E{r}="",M{r}=""),"",IF(E{r}>=3*M{r},"да","НЕТ"))')
    ws.cell(row=r, column=15, value=f'=IF(B{r}="","",IF(L{r}="да","ОТКАЗ: стоп-критерий",IF(N{r}="НЕТ","ОТКАЗ: цена < 3× landed",IF(G{r}>1500,"Слишком сильные конкуренты",IF(J{r}>2,"Тяжёлый: проверить FBA","В анализ")))))')
    for j in (14, 15):
        ws.cell(row=r, column=j).fill = PatternFill("solid", fgColor=OUTF); ws.cell(row=r, column=j).border = BORDER
dv = DataValidation(type="list", formula1='"да,нет"', allow_blank=True); ws.add_data_validation(dv); dv.add("L5:L34")

# ---------------- Product_Scoring ----------------
ws = sheet("Product_Scoring", "Product Scoring Calculator — оценка 0–100",
           "Введите фактические значения в колонку C (жёлтые). Баллы считаются линейно между «0 баллов» и «макс. баллов». ≥75 — образцы; 60–74 — доработать; <60 — отказ.")
header(ws, 4, ["#", "Критерий", "Ваше значение", "Вес", "Значение для макс. баллов", "Значение для 0 баллов", "Баллы", "Комментарий"],
       [4, 46, 14, 7, 18, 16, 10, 46])
crit = [
    ("Спрос: выручка ТОП-10 в месяц (в валюте рынка)", 35000, 15, 60000, 10000, "США: 100 000 / 20 000; ОАЭ: 60 000 / 10 000 AED — поменяйте пороги под рынок"),
    ("Конкуренция: медиана отзывов ТОП-10", 140, 15, 100, 1500, "Меньше — лучше"),
    ("Концентрация: доля ТОП-3 в выручке, %", 45, 8, 35, 75, "Меньше — лучше"),
    ("Чистая маржа после рекламы, %", 31, 15, 30, 10, "Из FBA_Profit_Calculator"),
    ("ROI, %", 185, 7, 150, 50, ""),
    ("Размер/вес: 1=Small std/≤0,5 кг; 2=Large std ≤1 lb; 3=≤3 lb; 4=≤20 lb; 5=Bulky", 1, 8, 1, 5, "Код размера"),
    ("Сезонность: пик / среднее", 1.2, 6, 1.5, 3, "Google Trends, Keepa"),
    ("Решаемые жалобы конкурентов (кол-во)", 3, 8, 3, 0, "Из анализа отзывов 1–3★"),
    ("Регуляторный риск: 0=нет; 1=тесты пищевого контакта; 2=CPSIA/FDA/ECAS; 3=hazmat", 1, 8, 0, 3, ""),
    ("IP-риск: 0=чисто; 1=похожие дизайны; 2=найден патент/ТЗ", 0, 5, 0, 2, ""),
    ("Повторные покупки / линейка: 0=нет; 1=линейка ИЛИ расходник; 2=оба", 1, 5, 2, 0, ""),
]
for i, (name, val, w, best, worst, com) in enumerate(crit):
    r = 5 + i
    vals = [i + 1, name, val, w, best, worst]
    for j, v in enumerate(vals, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER
    ws.cell(row=r, column=3).fill = PatternFill("solid", fgColor=INP)
    ws.cell(row=r, column=7, value=f"=ROUND(D{r}*MAX(0,MIN(1,(C{r}-F{r})/(E{r}-F{r}))),1)")
    ws.cell(row=r, column=7).fill = PatternFill("solid", fgColor=OUTF); ws.cell(row=r, column=7).border = BORDER
    ws.cell(row=r, column=8, value=com)
r = 5 + len(crit)
ws.cell(row=r, column=2, value="ИТОГО").font = B
ws.cell(row=r, column=4, value=f"=SUM(D5:D{r-1})")
ws.cell(row=r, column=7, value=f"=SUM(G5:G{r-1})").font = Font(bold=True, size=13)
ws.cell(row=r + 1, column=2, value="Стоп-критерий найден? (да/нет)")
ws.cell(row=r + 1, column=3, value="нет").fill = PatternFill("solid", fgColor=INP)
ws.cell(row=r + 2, column=2, value="РЕШЕНИЕ").font = B
ws.cell(row=r + 2, column=3, value=f'=IF(C{r+1}="да","ОТКАЗ (стоп-критерий)",IF(G{r}>=75,"Заказывать образцы",IF(G{r}>=60,"Доработать идею","Отказ")))')
ws.cell(row=r + 2, column=3).fill = PatternFill("solid", fgColor=OUTF); ws.cell(row=r + 2, column=3).font = B

# ---------------- Supplier_Comparison ----------------
ws = sheet("Supplier_Comparison", "Supplier Comparison Tracker — сравнение поставщиков",
           "Приводим цены к одному виду: цена за единицу FOB + разовые расходы / количество. Балл = цена (40%) + качество образца (30%) + надёжность (30%).")
cols = ["Поставщик", "Площадка", "Тип (фабрика/трейдер)", "Лет на площадке", "Verified/TA (да/нет)", "MOQ", "Цена/ед.", "Incoterms",
        "Доп. к FOB/ед. (если EXW)", "Разовые (пресс-форма, логотип, $)", "Кол-во заказа", "Срок пр-ва, дней", "Образец: оценка 1–10",
        "Надёжность (ответы, документы) 1–10", "Цена FOB-экв./ед.", "Балл цены", "ИТОГ (0–10)"]
header(ws, 4, cols, [22, 10, 12, 8, 9, 7, 9, 8, 10, 12, 9, 9, 10, 11, 11, 9, 9])
sup = [["Ningbo Factory A", "Alibaba", "фабрика", 8, "да", 500, 1.85, "FOB", 0, 0, 300, 20, 9, 9],
       ["Yiwu Trading B", "Alibaba", "трейдер", 4, "да", 200, 2.05, "FOB", 0, 0, 300, 15, 7, 8],
       ["1688 Shop C (агент)", "1688", "фабрика", 6, "нет", 50, 1.48, "EXW", 0.17, 35, 300, 10, 7, 6]]
for i in range(10):
    r = 5 + i
    row = sup[i] if i < len(sup) else [None] * 14
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER; c.fill = PatternFill("solid", fgColor=INP)
    ws.cell(row=r, column=15, value=f'=IF(G{r}="","",G{r}+I{r}+IF(K{r}>0,J{r}/K{r},0))')
    ws.cell(row=r, column=16, value=f'=IF(O{r}="","",ROUND(10*MIN($O$5:$O$14)/O{r},1))')
    ws.cell(row=r, column=17, value=f'=IF(O{r}="","",ROUND(0.4*P{r}+0.3*M{r}+0.3*N{r},1))')
    for j in (15, 16, 17):
        c = ws.cell(row=r, column=j); c.fill = PatternFill("solid", fgColor=OUTF); c.border = BORDER; c.number_format = "0.00"

# ---------------- Landed_Cost ----------------
ws = sheet("Landed_Cost", "Landed Cost Calculator — себестоимость с доставкой",
           "Пример заполнен для кейса 1 (ОАЭ, 300 наборов). Для США укажите % пошлины по сценарию или по HTS.")
rows = [
    ("ВВОДНЫЕ ДАННЫЕ", None, "h", None, None),
    ("Количество единиц в партии", 300, "in", "0", ""),
    ("Цена товара за единицу (FOB/EXW), USD", 1.85, "in", "0.00", "Из PI"),
    ("Упаковка за единицу, USD", 0.25, "in", "0.00", "Коробка, вкладыш, пакет"),
    ("Разовые расходы на партию (логотип, пресс-форма), USD", 0, "in", "0.00", ""),
    ("Инспекция / контроль качества за партию, USD", 45, "in", "0.00", "PSI третьей стороной ≈ $250–350 за выезд"),
    ("Комиссия за оплату поставщику, %", 0.0299, "in", "0.00%", "Trade Assurance картой ≈ 2,99%"),
    ("Комиссия агента, %", 0, "in", "0.00%", "Для 1688: 3–10%"),
    ("Доставка до склада Amazon за партию, USD", 245, "in", "0.00", "Котировка форвардера/карго"),
    ("Пошлина, % от FOB (если не включена в доставку)", 0, "in", "0.00%", "ОАЭ door-to-door — обычно включена; США — сценарий 28% или по HTS"),
    ("Импортный НДС / прочие сборы за партию, USD", 0, "in", "0.00", "Если не включены"),
    ("Страховка, % от стоимости товара", 0, "in", "0.00%", "0,3–0,5%"),
    ("Этикетки и прочее за единицу, USD", 0.06, "in", "0.00", ""),
    ("Inbound placement fee за единицу, USD", 0, "in", "0.00", "Если выбран минимальный split"),
    ("Курс AED за 1 USD", 3.6725, "in", "0.0000", "Фиксированный"),
    ("РЕЗУЛЬТАТ", None, "h", None, None),
    ("Стоимость товара на партию, USD", "=B5*(B6+B7)+B8", "out", "#,##0.00", ""),
    ("Комиссии за оплату и агента, USD", "=B20*(B10+B11)", "out", "#,##0.00", ""),
    ("Пошлина на партию, USD", "=B5*B6*B13", "out", "#,##0.00", ""),
    ("Страховка, USD", "=B20*B15", "out", "#,##0.00", ""),
    ("ИТОГО landed cost на партию, USD", "=B20+B21+B22+B23+B9+B12+B14+B5*(B16+B17)", "out", "#,##0.00", ""),
    ("LANDED COST НА ЕДИНИЦУ, USD", "=B24/B5", "out", "0.00", "Переносится в FBA_Profit_Calculator"),
    ("Landed cost на единицу, AED", "=B25*B18", "out", "0.00", ""),
    ("Доля доставки в landed cost", "=B12/B24", "out", "0.0%", ""),
]
kv(ws, 4, rows)

# ---------------- FBA_Profit_Calculator ----------------
ws = sheet("FBA_Profit_Calculator", "Amazon FBA Profit Calculator — США и ОАЭ",
           "Колонка B — США (USD), C — ОАЭ (AED). FBA-тариф берите из таблиц модуля 12 или Revenue Calculator. НДС на комиссии в ОАЭ = 5%, если вы не плательщик НДС (иначе 0).")
ws.column_dimensions["A"].width = 46
for col in "BCD": ws.column_dimensions[col].width = 16
ws.column_dimensions["E"].width = 55
header(ws, 4, ["Параметр", "США (USD)", "ОАЭ (AED)", "", "Пояснение"])
P = [
    ("Цена продажи", 24.99, 69, "in", "ОАЭ — цена с НДС, как видит покупатель"),
    ("Реферальная комиссия, %", 0.15, 0.15, "in", "По категории (Fee Preview)"),
    ("FBA-комиссия за единицу", 4.60, 9.5, "in", "США: Large std 12–16 oz $10–50; ОАЭ: Std Parcel ≤0,5 кг >25 AED"),
    ("Надбавка к FBA (топливо), %", 0.035, 0, "in", "США 3,5% с 17.04.2026"),
    ("НДС на комиссии Amazon, %", 0, 0.05, "in", "ОАЭ: 5% если не зарегистрированы по НДС"),
    ("НДС с продажи, % (если вы плательщик)", 0, 0, "in", "ОАЭ: 5/105 от цены, если зарегистрированы — введите 0.0476"),
    ("Хранение на единицу", 0.13, 0.21, "in", "Объём × ставка × месяцы хранения"),
    ("Inbound placement на единицу", 0, 0, "in", ""),
    ("Landed cost на единицу", 3.79, 11.49, "in", "Из Landed_Cost"),
    ("Реклама, % от выручки (TACoS)", 0.12, 0.10, "in", "Запуск 20–35%, стабильно 8–15%"),
    ("Возвраты/потери, % от выручки", 0.03, 0.02, "in", ""),
    ("Купоны/скидки, % от выручки", 0, 0, "in", ""),
]
r = 5
for lab, us, ae, kind, com in P:
    ws.cell(row=r, column=1, value=lab).border = BORDER
    for col, v in ((2, us), (3, ae)):
        c = ws.cell(row=r, column=col, value=v); c.border = BORDER; c.fill = PatternFill("solid", fgColor=INP)
        c.number_format = "0.00%" if "%" in lab else "#,##0.00"
    ws.cell(row=r, column=5, value=com).font = Font(color="5B6675")
    r += 1
# r == 17
calc = [
    ("Реферальная комиссия", "={c}5*{c}6*(1+{c}9)"),
    ("FBA-комиссия итого", "={c}7*(1+{c}8)*(1+{c}9)"),
    ("Хранение + размещение (с НДС)", "=({c}11+{c}12)*(1+{c}9)"),
    ("НДС с продажи", "={c}5*{c}10"),
    ("Реклама", "={c}5*{c}14"),
    ("Возвраты", "={c}5*{c}15"),
    ("Купоны", "={c}5*{c}16"),
    ("ПРИБЫЛЬ ДО РЕКЛАМЫ", "={c}5-{c}17-{c}18-{c}19-{c}20-{c}13-{c}22-{c}23"),
    ("ЧИСТАЯ ПРИБЫЛЬ НА ЕДИНИЦУ", "={c}24-{c}21"),
    ("Маржа, %", "={c}25/{c}5"),
    ("ROI, %", "={c}25/{c}13"),
    ("Break-even ACoS, %", "={c}24/{c}5"),
    ("Цена безубыточности (при тех же % расходах)", "=({c}18+{c}19+{c}13)/(1-{c}6*(1+{c}9)-{c}10-{c}14-{c}15-{c}16)"),
    ("Прибыль в USD (ОАЭ / 3,6725)", None),
]
for lab, f in calc:
    ws.cell(row=r, column=1, value=lab).border = BORDER
    for col in ("B", "C"):
        if f is None:
            val = "=B25" if col == "B" else "=C25/3.6725"
        else:
            val = f.format(c=col)
        c = ws[f"{col}{r}"]; c.value = val; c.border = BORDER
        c.fill = PatternFill("solid", fgColor=OUTF)
        c.number_format = "0.0%" if "%" in lab else "#,##0.00"
        if lab.isupper() or lab.startswith("ЧИСТАЯ"): c.font = B
    r += 1
ws.cell(row=r + 1, column=1, value="Проверка: пример из учебника — США ≈ $8,81 (35%), ОАЭ ≈ 28,16 AED (41%).").font = Font(italic=True, color="5B6675")
ws.conditional_formatting.add("B25:C25", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FDECEB")))

# ---------------- Break_Even ----------------
ws = sheet("Break_Even", "Break-even Calculator — прибыль при разном ACoS и цене",
           "Берёт данные из FBA_Profit_Calculator (США — колонка B). Показывает прибыль на единицу при разных долях рекламы и ценах.")
ws.column_dimensions["A"].width = 26
ws["A4"] = "Цена \\ Реклама (% выручки)"; ws["A4"].font = B
acos = [0, 0.05, 0.10, 0.15, 0.20, 0.30, 0.40]
prices = [14.99, 17.99, 19.99, 22.99, 24.99, 27.99, 29.99, 34.99]
for j, a in enumerate(acos, 2):
    c = ws.cell(row=4, column=j, value=a); c.number_format = "0%"; c.font = H; c.fill = PatternFill("solid", fgColor=BRAND)
    ws.column_dimensions[get_column_letter(j)].width = 11
for i, pr in enumerate(prices, 5):
    c = ws.cell(row=i, column=1, value=pr); c.fill = PatternFill("solid", fgColor=INP); c.number_format = "0.00"
    for j in range(2, 2 + len(acos)):
        col = get_column_letter(j)
        f = (f"=$A{i}-$A{i}*FBA_Profit_Calculator!$B$6-FBA_Profit_Calculator!$B$18-FBA_Profit_Calculator!$B$19"
             f"-FBA_Profit_Calculator!$B$13-$A{i}*({col}$4+FBA_Profit_Calculator!$B$15+FBA_Profit_Calculator!$B$16)")
        cc = ws.cell(row=i, column=j, value=f); cc.number_format = "0.00"; cc.border = BORDER
ws.conditional_formatting.add("B5:H12", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FDECEB")))
ws.conditional_formatting.add("B5:H12", CellIsRule(operator="greaterThanOrEqual", formula=["0"], fill=PatternFill("solid", fgColor=OUTF)))
ws["A14"] = "Примечание: FBA-тариф для цены < $10 ниже; при ценах около $10 используйте правильный тариф из модуля 12."
ws["A14"].font = Font(italic=True, color="5B6675")

# ---------------- PPC_Tracker ----------------
ws = sheet("PPC_Tracker", "PPC Performance Tracker — кампании и ключевые слова",
           "Вводите данные из Search Term / Targeting report за период. Рекомендация строится по правилам модуля 14.8. Target ACoS и цену задайте в ячейках B3 и D3.")
ws["A3"] = "Target ACoS"; ws["B3"] = 0.27; ws["B3"].number_format = "0%"; ws["B3"].fill = PatternFill("solid", fgColor=INP)
ws["C3"] = "Цена"; ws["D3"] = 24.99; ws["D3"].fill = PatternFill("solid", fgColor=INP)
ws["E3"] = "Ожидаемый CVR ниши"; ws["F3"] = 0.12; ws["F3"].number_format = "0%"; ws["F3"].fill = PatternFill("solid", fgColor=INP)
cols = ["Кампания", "Таргет (ключ/ASIN)", "Тип", "Показы", "Клики", "Расход", "Заказы", "Продажи", "Текущая ставка",
        "CTR", "CPC", "CVR", "ACoS", "ROAS", "Max CPC", "Рекомендация"]
header(ws, 5, cols, [20, 30, 8, 10, 8, 9, 8, 10, 10, 8, 8, 8, 8, 8, 9, 40])
ppc = [["SP|SB6|EXACT", "silicone food storage bags", "Exact", 9800, 120, 132, 11, 274.89, 1.10],
       ["SP|SB6|AUTO", "silicone sandwich bags reusable", "Auto", 2100, 18, 12.96, 4, 99.96, 0.72],
       ["SP|SB6|BROAD", "food storage bags", "Broad", 15000, 42, 56.7, 0, 0, 1.35],
       ["SP|SB6|PAT", "B0COMPETITOR1", "PAT", 6400, 60, 33, 9, 224.91, 0.55],
       ["SP|SB6|EXACT", "stand up silicone bags", "Exact", 3200, 25, 20, 4, 99.96, 0.80]]
for i in range(40):
    r = 6 + i
    row = ppc[i] if i < len(ppc) else [None] * 9
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER; c.fill = PatternFill("solid", fgColor=INP)
    F = {
        10: f'=IF(D{r}>0,E{r}/D{r},"")', 11: f'=IF(E{r}>0,F{r}/E{r},"")', 12: f'=IF(E{r}>0,G{r}/E{r},"")',
        13: f'=IF(H{r}>0,F{r}/H{r},IF(F{r}>0,"нет продаж",""))', 14: f'=IF(F{r}>0,H{r}/F{r},"")',
        15: f'=IF(E{r}>0,$D$3*MAX(L{r},IF(E{r}<20,$F$3,0))*$B$3,"")',
        16: (f'=IF(E{r}="","",IF(E{r}<10,"Мало данных — ждать",IF(AND(G{r}=0,E{r}>=1.5/$F$3),"0 заказов: ставка −30–50% или negative",'
             f'IF(M{r}>1.3*$B$3,"ACoS высокий: снизить ставку до Max CPC",IF(M{r}<0.7*$B$3,"ACoS низкий: ставка +10–20% / в EXACT","Держать")))))'),
    }
    for col, f in F.items():
        c = ws.cell(row=r, column=col, value=f); c.border = BORDER; c.fill = PatternFill("solid", fgColor=OUTF)
        c.number_format = "0.00%" if col in (10, 12, 13) else "0.00"
tr = 47
ws.cell(row=tr, column=1, value="ИТОГО").font = B
for col in "DEFGH":
    ws[f"{col}{tr}"] = f"=SUM({col}6:{col}45)"; ws[f"{col}{tr}"].font = B
ws[f"M{tr}"] = f'=IF(H{tr}>0,F{tr}/H{tr},"")'; ws[f"M{tr}"].number_format = "0.0%"
ws[f"A{tr+1}"] = "TACoS = расход / вся выручка (введите всю выручку периода):"; ws[f"H{tr+1}"] = 3500
ws[f"H{tr+1}"].fill = PatternFill("solid", fgColor=INP); ws[f"M{tr+1}"] = f"=F{tr}/H{tr+1}"; ws[f"M{tr+1}"].number_format = "0.0%"

# ---------------- Inventory_Forecast ----------------
ws = sheet("Inventory_Forecast", "Inventory Forecast — точка заказа и объём",
           "Каждая строка — SKU/рынок. Lead time = производство + инспекция + доставка + приёмка.")
cols = ["SKU", "Рынок", "Продано за 30 дн.", "Дней без остатка", "Продажи в день", "Lead time, дней", "Страховой запас, дней",
        "Покрытие заказа, дней", "Available", "Inbound + в производстве", "Safety stock", "Reorder point", "Days of supply",
        "Заказывать сейчас?", "Дата заказа (не позже)", "Рекомендуемый объём"]
header(ws, 4, cols, [18, 7, 10, 9, 9, 9, 10, 10, 9, 11, 9, 10, 9, 11, 13, 12])
inv = [["KH-SB6-GRY-AE", "AE", 90, 0, None, 50, 21, 90, 160, 0],
       ["KH-SB6-GRY-FBA", "US", 300, 2, None, 70, 21, 90, 520, 300]]
for i in range(15):
    r = 5 + i
    row = inv[i] if i < len(inv) else [None] * 10
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER
        if j != 5: c.fill = PatternFill("solid", fgColor=INP)
    F = {5: f'=IF(C{r}="","",C{r}/MAX(1,30-D{r}))', 11: f'=IF(E{r}="","",ROUND(E{r}*G{r},0))',
         12: f'=IF(E{r}="","",ROUND(E{r}*F{r}+K{r},0))', 13: f'=IF(OR(E{r}="",E{r}=0),"",ROUND((I{r}+J{r})/E{r},0))',
         14: f'=IF(E{r}="","",IF(I{r}+J{r}<=L{r},"ДА — заказывать","нет"))',
         15: f'=IF(E{r}="","",TODAY()+MAX(0,ROUND((I{r}+J{r}-L{r})/E{r},0)))',
         16: f'=IF(E{r}="","",MAX(0,ROUND(E{r}*(H{r}+G{r})+L{r}-(I{r}+J{r})-E{r}*G{r},0)))'}
    for col, f in F.items():
        c = ws.cell(row=r, column=col, value=f); c.border = BORDER; c.fill = PatternFill("solid", fgColor=OUTF)
        c.number_format = "dd.mm.yyyy" if col == 15 else "0.0" if col == 5 else "0"

# ---------------- Cash_Flow ----------------
ws = sheet("Cash_Flow", "Cash Flow Calculator — денежный поток на 12 месяцев",
           "Пример: кейс 1 (ОАЭ, AED). Выплаты Amazon считаются с задержкой в 1 месяц (консервативно). Вводите план закупок и продаж.")
ws.column_dimensions["A"].width = 40
ws["A4"] = "Цена (AED)"; ws["B4"] = 69
ws["A5"] = "Удержания Amazon (реф.+FBA+хран.), AED/ед."; ws["B5"] = "=FBA_Profit_Calculator!C17+FBA_Profit_Calculator!C18+FBA_Profit_Calculator!C19"
ws["A6"] = "Реклама, % выручки"; ws["B6"] = 0.18
ws["A7"] = "Landed cost, AED/ед."; ws["B7"] = 11.49
ws["A8"] = "Стартовый капитал, AED"; ws["B8"] = 7345
for a in ("B4", "B6", "B7", "B8"): ws[a].fill = PatternFill("solid", fgColor=INP)
ws["B6"].number_format = "0%"
months = [f"М{m}" for m in range(1, 13)]
header(ws, 10, ["Статья"] + months)
for j in range(2, 14): ws.column_dimensions[get_column_letter(j)].width = 10
labels = ["Продажи, шт. (план)", "Закупка: оплата фабрике, AED", "Логистика, AED", "Разовые (образцы, фото, дизайн), AED",
          "Выручка, AED", "Удержания Amazon, AED", "Реклама, AED", "Выплата Amazon (с лагом 1 мес.), AED",
          "Денежный поток месяца, AED", "Остаток денег на конец месяца, AED"]
plan_units = [0, 0, 0, 45, 75, 105, 105, 120, 120, 135, 150, 150]
purchase = [1030, 2400, 0, 0, 1900, 0, 2100, 0, 2300, 0, 2600, 0]
logist = [0, 0, 900, 0, 0, 1100, 0, 1200, 0, 1300, 0, 1400]
oneoff = [330, 700, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
for i, lab in enumerate(labels):
    r = 11 + i
    ws.cell(row=r, column=1, value=lab).border = BORDER
    for m in range(12):
        col = get_column_letter(m + 2); prev = get_column_letter(m + 1)
        if i == 0: v = plan_units[m]
        elif i == 1: v = purchase[m]
        elif i == 2: v = logist[m]
        elif i == 3: v = oneoff[m]
        elif i == 4: v = f"={col}11*$B$4"
        elif i == 5: v = f"={col}11*$B$5"
        elif i == 6: v = f"={col}15*$B$6"
        elif i == 7: v = 0 if m == 0 else f"={prev}15-{prev}16"
        elif i == 8: v = f"={col}18-{col}12-{col}13-{col}14-{col}17"
        else: v = f"=$B$8+{col}19" if m == 0 else f"={prev}20+{col}19"
        c = ws[f"{col}{r}"]; c.value = v; c.border = BORDER; c.number_format = "#,##0"
        c.fill = PatternFill("solid", fgColor=INP if i < 4 else OUTF)
ws.conditional_formatting.add("B20:M20", CellIsRule(operator="lessThan", formula=["0"], fill=PatternFill("solid", fgColor="FDECEB")))
ws["A22"] = "Если остаток становится отрицательным (красным) — денег на план не хватит: уменьшите партию, отложите закупку или снизьте рекламу."
ws["A22"].font = Font(italic=True, color="B3261E")

# ---------------- Monthly_PnL ----------------
ws = sheet("Monthly_PnL", "Monthly P&L — отчёт о прибылях и убытках",
           "Источник: Payments → Reports Repository → Date Range Report (Summary). Себестоимость = продано шт. × landed cost партии (FIFO).")
header(ws, 4, ["Статья"] + [f"Месяц {m}" for m in range(1, 13)] + ["Итого"])
ws.column_dimensions["A"].width = 40
pnl = ["Продано, шт.", "Выручка (product sales)", "Возмещения и прочие доходы", "Реферальные комиссии", "FBA-комиссии",
       "Хранение и надбавки", "Прочие комиссии Amazon (размещение, возвраты, вывоз)", "Реклама (Campaign Manager)", "Купоны, сделки, Vine",
       "Себестоимость проданного (COGS)", "Подписки и сервисы", "Прочие расходы (фото, бухгалтер, банк)",
       "ВАЛОВАЯ ПРИБЫЛЬ (выручка − Amazon − COGS)", "ОПЕРАЦИОННАЯ ПРИБЫЛЬ", "Маржа, %", "TACoS, %"]
ex = [150, 10350, 0, 1631, 1496, 50, 30, 1035, 0, 1724, 0, 100]
for i, lab in enumerate(pnl):
    r = 5 + i
    ws.cell(row=r, column=1, value=lab).border = BORDER
    for m in range(13):
        col = get_column_letter(m + 2)
        if m == 12:
            v = f"=SUM(B{r}:M{r})" if i < 14 else None
            if i == 14: v = f"=IF(N6=0,\"\",N18/N6)"
            if i == 15: v = f"=IF(N6=0,\"\",N12/N6)"
        elif i < 12: v = ex[i] if m == 0 else None
        elif i == 12: v = f"={col}6+{col}7-{col}8-{col}9-{col}10-{col}11-{col}14"
        elif i == 13: v = f"={col}17-{col}12-{col}13-{col}15-{col}16"
        elif i == 14: v = f'=IF({col}6=0,"",{col}18/{col}6)'
        else: v = f'=IF({col}6=0,"",{col}12/{col}6)'
        c = ws[f"{col}{r}"]; c.value = v; c.border = BORDER
        c.number_format = "0.0%" if i >= 14 else "#,##0"
        c.fill = PatternFill("solid", fgColor=INP if (i < 12 and m < 12) else OUTF)
for j in range(2, 15): ws.column_dimensions[get_column_letter(j)].width = 11

# ---------------- Launch_Budget ----------------
ws = sheet("Launch_Budget", "Launch Budget Planner — бюджет запуска",
           "Пример: $2 000, ОАЭ, 300 единиц (модуль 12.6). Проверка покажет, хватает ли денег и соблюдён ли резерв.")
rows = [
    ("ВВОД", None, "h", None, None),
    ("Капитал, USD", 2000, "in", "#,##0", ""),
    ("Единиц в первой партии", 300, "in", "0", ""),
    ("Landed cost на единицу, USD", 3.13, "in", "0.00", "Из Landed_Cost"),
    ("Образцы (3 поставщика), USD", 90, "in", "#,##0", ""),
    ("Дизайн логотипа и упаковки, USD", 60, "in", "#,##0", ""),
    ("Фото и видео, USD", 200, "in", "#,##0", ""),
    ("Сервисы (1 мес. H10/JS, Keepa), USD", 99, "in", "#,##0", ""),
    ("Товарный знак / GS1, USD", 0, "in", "#,##0", "Для США: USPTO + адвокат ≈ $750"),
    ("Подписка Amazon до продаж, USD", 0, "in", "#,##0", "США $39,99/мес; ОАЭ сейчас 0"),
    ("Реклама на первые 60 дней (собственные деньги), USD", 350, "in", "#,##0", "+ кредиты программ новых продавцов"),
    ("Целевой резерв, % капитала", 0.12, "in", "0%", "Рекомендуется 10–20%"),
    ("РЕЗУЛЬТАТ", None, "h", None, None),
    ("Запасы (партия), USD", "=B6*B7", "out", "#,##0", ""),
    ("Итого расходы, USD", "=B17+B8+B9+B10+B11+B12+B13+B14", "out", "#,##0", ""),
    ("Остаток = фактический резерв, USD", "=B5-B18", "out", "#,##0", ""),
    ("Резерв, % капитала", "=B19/B5", "out", "0%", ""),
    ("ПРОВЕРКА", '=IF(B19<0,"Не хватает денег: уменьшите партию",IF(B20<B15,"Резерв ниже цели","OK — бюджет сбалансирован"))', "out", None, ""),
]
kv(ws, 4, rows)

# ---------------- UAE_vs_USA ----------------
ws = sheet("UAE_vs_USA", "UAE vs USA Comparison — сравнение ниш",
           "Сделайте одинаковый поиск на Amazon.ae и Amazon.com. Пример — реальные данные 26.11.2026 по запросу «silicone spatula set».")
cols = ["Запрос", "AE: результатов", "AE: отзывы #1", "AE: цена #1 (AED)", "AE: bought/month #1", "US: результатов", "US: отзывы #1",
        "US: цена #1 ($)", "US: bought/month #1", "Конкуренция US/AE (по результатам)", "AE цена в USD", "Вывод"]
header(ws, 4, cols, [28, 11, 10, 10, 11, 11, 10, 10, 11, 14, 10, 40])
ex = [["silicone spatula set", 265, 278, 16.07, "300+", 7000, 6799, 7.56, "20K+"]]
for i in range(15):
    r = 5 + i
    row = ex[i] if i < len(ex) else [None] * 9
    for j, v in enumerate(row, 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER; c.fill = PatternFill("solid", fgColor=INP)
    ws.cell(row=r, column=10, value=f'=IF(OR(B{r}="",F{r}=""),"",ROUND(F{r}/B{r},1))')
    ws.cell(row=r, column=11, value=f'=IF(D{r}="","",ROUND(D{r}/3.6725,2))')
    ws.cell(row=r, column=12, value=f'=IF(B{r}="","",IF(K{r}<15,"Цена в ОАЭ слишком низкая для FBA",IF(C{r}<300,"ОАЭ: низкий барьер — анализировать","ОАЭ: сильная конкуренция")))')
    for j in (10, 11, 12):
        ws.cell(row=r, column=j).fill = PatternFill("solid", fgColor=OUTF); ws.cell(row=r, column=j).border = BORDER

# ---------------- Daily_Checklist ----------------
ws = sheet("Daily_Checklist", "Daily Operations Checklist — регламент",
           "Отмечайте «✓» в колонках дней. Блок «Регистрация» — разовый (модуль 4).")
header(ws, 4, ["Частота", "Задача", "Где"] + [str(d) for d in range(1, 32)], [11, 52, 30] + [3.2] * 31)
tasks = [
    ("Разово", "Документы: паспорт, Emirates ID, выписка ≤180 дней, карта — данные совпадают", "Модуль 4.2"),
    ("Разово", "2SV, уведомления, User Permissions, Barcode = Amazon barcode", "Settings"),
    ("Ежедневно", "Account Health и Performance Notifications", "Performance"),
    ("Ежедневно", "Сообщения покупателей (ответ ≤ 24 ч)", "Messages"),
    ("Ежедневно", "Продажи вчера по SKU, Buy Box", "Business Reports"),
    ("Ежедневно", "Расход рекламы, кампании out of budget", "Campaign Manager"),
    ("Ежедневно", "Новые отзывы и вопросы", "Brands → Customer Reviews"),
    ("Ежедневно", "Request a Review (заказы 5–30 дней после доставки)", "Orders"),
    ("Еженедельно", "Search Term Report: harvesting + negatives; ставки", "Advertising → Reports"),
    ("Еженедельно", "Days of supply, reorder point, Stranded/Excess", "FBA Inventory + Inventory_Forecast"),
    ("Еженедельно", "Позиции по 10–20 ключевым словам", "Поиск Amazon / трекер"),
    ("Еженедельно", "Цены и новые конкуренты (Keepa)", "Keepa"),
    ("Еженедельно", "Сверка приёмки и возмещений", "Shipments, Reimbursements"),
    ("Ежемесячно", "P&L по SKU, TACoS, маржа", "Monthly_PnL"),
    ("Ежемесячно", "План закупок 2–3 мес., запросы цен", "Inventory_Forecast"),
    ("Ежемесячно", "Анализ возвратов и отзывов → улучшения", "Return Reports"),
    ("Ежемесячно", "Removal orders для непригодных", "FBA Inventory"),
    ("Ежемесячно", "Налоги (НДС ОАЭ, если зарегистрированы), документы в архив", "EmaraTax"),
    ("Ежемесячно", "Новые идеи товаров (2–4 часа)", "Product_Research"),
]
for i, (f, t, w) in enumerate(tasks):
    r = 5 + i
    for j, v in enumerate((f, t, w), 1):
        c = ws.cell(row=r, column=j, value=v); c.border = BORDER
    for d in range(4, 35):
        ws.cell(row=r, column=d).border = BORDER

# ---------------- Listing_Template ----------------
ws = sheet("Listing_Template", "Listing Template — шаблон листинга со счётчиками",
           "Колонка C — число символов, D — оценка байтов UTF-8 (символы с кодом >127, например арабские, считаются как 2 байта; требуется Excel 2013+ или LibreOffice). Лимиты сверяйте со style guide категории.")
header(ws, 4, ["Поле", "Ваш текст", "Символов", "Байт (UTF-8, оценка)", "Лимит", "Статус"], [22, 90, 10, 12, 10, 22])
fields = [
    ("Title (EN)", "Kivo Home Reusable Silicone Food Storage Bags, 6 Pack Leakproof Double Zip Freezer Bags (2 x 16oz, 2 x 34oz, 2 x 50oz), Stand-Up, BPA-Free, Dishwasher Safe", 200),
    ("Title (AR)", "كيفو هوم أكياس سيليكون قابلة لإعادة الاستخدام لحفظ الطعام، مجموعة من 6 قطع", 200),
    ("Bullet 1", "LEAKPROOF DOUBLE ZIP – Two independent seals keep soups, marinades and liquids inside; every batch is leak-tested for 24 hours upside down.", 250),
    ("Bullet 2", "", 250), ("Bullet 3", "", 250), ("Bullet 4", "", 250), ("Bullet 5", "", 250),
    ("Description", "", 2000),
    ("Search Terms (US, < 250 байт)", "ziplock sandwich snack sous vide marinade lunch kids baggies zero waste eco kitchen freezer meal prep", 249),
]
for i, (f, t, lim) in enumerate(fields):
    r = 5 + i
    ws.cell(row=r, column=1, value=f).border = BORDER
    c = ws.cell(row=r, column=2, value=t); c.fill = PatternFill("solid", fgColor=INP); c.alignment = Alignment(wrap_text=True); c.border = BORDER
    ws.cell(row=r, column=3, value=f"=LEN(B{r})")
    ws.cell(row=r, column=4, value=f'=IF(LEN(B{r})=0,0,LEN(B{r})+SUMPRODUCT(--(_xlfn.UNICODE(MID(B{r},ROW(INDIRECT("1:"&LEN(B{r}))),1))>127)))')
    ws.cell(row=r, column=5, value=lim)
    ref = "D" if "байт" in f else "C"
    ws.cell(row=r, column=6, value=f'=IF({ref}{r}=0,"пусто",IF({ref}{r}>E{r},"ПРЕВЫШЕН ЛИМИТ","OK"))')
    for j in (3, 4, 6):
        ws.cell(row=r, column=j).fill = PatternFill("solid", fgColor=OUTF); ws.cell(row=r, column=j).border = BORDER
    ws.row_dimensions[r].height = 45

# ---------------- Templates ----------------
ws = sheet("Templates", "Библиотека шаблонов писем", "Скопируйте текст из колонки C, замените [поля]. Китайские версии и пояснения — в учебнике (модуль 7.10).")
header(ws, 4, ["Кому", "Назначение", "Текст (EN)"], [16, 30, 140])
T = [
    ("Поставщик", "RFQ — запрос предложения", "Hello [Name], we are a brand selling on Amazon UAE and USA. Please quote [product] (link) — material: [ ], set: [ ], custom logo + printed box; quantities 300/500/1,000; EXW and FOB [port]; lead time; sample cost and delivery to Dubai, UAE; test reports (FDA/LFGB) with report numbers. Are you a manufacturer or a trading company? Thank you, [Name], [Brand], WhatsApp +971 ..."),
    ("Поставщик", "Образцы", "Thank you for the quotation. We would like 2 samples of [model] in [color]. Please send a Trade Assurance payment link including express shipping to Dubai (DHL/FedEx). Can the sample cost be refunded on the first order? Please include packaging photos and carton size/weight."),
    ("Поставщик", "Переговоры о цене", "We compared quotes from several qualified factories. Your quality is our first choice, but your price is ~8% higher for the same specification. For a trial order of 300 sets, could you offer USD [ ]/set FOB? If it sells well we plan 1,000–2,000 sets every 6–8 weeks. We can accept standard colors to reduce setup cost."),
    ("Поставщик", "Инспекция", "Please inform us when 100% of production is finished and at least 80% packed. We will arrange a third-party pre-shipment inspection (AQL 2.5 major / 4.0 minor, ISO 2859-1, level II). Please prepare golden sample, packing list, carton labels. Balance payment after the report is approved."),
    ("Поставщик", "Претензия по браку", "Inspection report No. [ ] shows [ ]% major defects ([defect]) vs agreed AQL 2.5. Per our PO and golden sample, please rework/replace defective units and arrange re-inspection at your cost before shipment. Please confirm corrective action and new shipping date within 24 hours."),
    ("Форвардер", "Запрос стоимости доставки", "Please quote door-to-door to Amazon FBA [UAE/USA]: pickup [address], ready [date]; goods [ ], HS [ ]; value USD [ ]; FOB/EXW; [N] ctns [LxWxH] cm, [kg] each, total [CBM]/[kg]; not DG. Options: air / sea LCL / express. Indicate DDP or DAP, Importer of Record, duties included (rate, HTS), transit time, insurance, Amazon appointment, extra charges. Provide customs entry copy (7501 for USA)."),
    ("Amazon", "Недостача при приёмке", "Shipment FBA15[ ] delivered on [date] (POD attached). Shipped [N] units in [N] cartons; received [N]. Missing [N] units. Attached: POD, packing list, invoice, carton photos. Please investigate and reimburse."),
    ("Amazon", "Неверные габариты", "Catalog shows [dims/weight] for ASIN [ ], placing it in a higher fee tier. Actual packaged dimensions are [ ] (photos with ruler and scale attached). Please re-measure and refund the fee difference."),
    ("Amazon", "Plan of Action", "1) Root cause: [specific]. 2) Immediate actions: [what was done, dates]. 3) Preventive measures: [process changes, checklists, monitoring]. Attached: [documents]."),
    ("Brand Registry", "Продавец на вашем ASIN", "We are the trademark owner of [BRAND] (Reg./Serial No. [ ]). Seller [name/ID] offers products under our brand on ASIN [ ]. We did not manufacture or authorize these units. Test buy order #[ ] received an item that does not match (photos attached). Please remove the offer."),
    ("Дизайнер", "ТЗ на упаковку", "Retail box for [Brand] [product]: dieline [LxWxH] (attached); logo/colors/fonts; front: logo, name, 3 icons, photo; back: contents, sizes, care (EN+AR), material, Made in China, website; bottom: blank 50x25 mm for FNSKU; deliverables: print PDF CMYK 3 mm bleed, outlined fonts, 3D mockup PNG, source files; 2 revisions; budget/time [ ]."),
]
for i, (a, b, c) in enumerate(T):
    r = 5 + i
    for j, v in enumerate((a, b, c), 1):
        cell = ws.cell(row=r, column=j, value=v); cell.border = BORDER; cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[r].height = 75

wb.save(OUT)
print("saved", OUT)

# Amazon FBA Masterclass: UAE & USA

Учебник на русском языке по Amazon FBA для продавца, живущего в Дубае (ОАЭ) и закупающего товары в Китае. Охватывает Amazon.ae и Amazon.com.

**Дата обновления:** 26.11.2026

## Файлы

| Файл | Что это |
|---|---|
| `Amazon_FBA_Masterclass_UAE_USA.pdf` | Учебник: 162 страницы, 17 модулей, 3 кейса, секреты, каталог инструментов, шаблоны, экзамен, план на 30/60/90 дней, персональный план, глоссарий, указатель. Есть закладки, кликабельное оглавление и номера страниц |
| `Amazon_FBA_Toolkit.xlsx` | 15 листов с рабочими формулами: Product Research, Scoring 0–100, Supplier Comparison, Landed Cost, FBA Profit Calculator, Break-even, PPC Tracker, Inventory Forecast, Cash Flow, Monthly P&L, Launch Budget, UAE vs USA, Daily Checklist, Listing Template, Templates |
| `src/` | Исходники: главы в Markdown (`src/chapters`), скриншоты (`src/img`), сборка (`build.py`, `render.js`), генератор Excel (`make_xlsx.py`), модели (`calc_models.py`) |

## Пересборка

```bash
pip install markdown pypdf openpyxl
python3 src/build.py        # PDF (нужны Node.js + Playwright/Chromium)
python3 src/make_xlsx.py    # Excel
```

## Важно

- Скриншоты — это реальные снимки **публичных** страниц, сделанные 26.11.2026. Закрытые интерфейсы (Seller Central, Amazon Ads, Helium 10 и др.) показаны **схемами** и подписаны как схемы.
- Комиссии, налоги и особенно **пошлины США** часто меняются. Сверяйте их по ссылкам в разделе «Контроль качества».
- Учебник не является юридической, налоговой или инвестиционной консультацией. Все финансовые сценарии — моделирование.

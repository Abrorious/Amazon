# Библиотека шаблонов

<span class="module-tag">ШАБЛОНЫ</span>

Шаблоны на английском (рабочий язык с поставщиками и Amazon) с пояснением на русском. Переписка с поставщиками на китайском — в модуле 7.10. Все шаблоны продублированы в листе Excel **Templates**, откуда их удобно копировать.

## 1. Запрос коммерческого предложения (RFQ) — кратко
```
Hi [Name], we sell [product] on Amazon UAE/USA. Please quote
[spec: material, size, color, logo, packaging] for [300/500/1,000] pcs,
EXW and FOB [port], lead time, sample cost to Dubai, test reports
(FDA/LFGB/CE...). Manufacturer or trading company? Thanks, [Name]
```
**RU:** продаём [товар] на Amazon; просим цену по спецификации на 3 объёма, EXW/FOB, сроки, образец в Дубай, сертификаты; уточните, вы фабрика или посредник.

## 2. Запрос образцов — модуль 7.10.2
## 3. Переговоры о снижении цены — модуль 7.10.3
## 4. Запрос инспекции товара — модуль 7.10.4
## 5. Претензия по браку — модуль 7.10.5
## 6. Запрос стоимости логистики — модуль 8.11

## 7. Техническое задание для производителя
См. таблицу 7.10.6. Обязательные разделы: товар, материал (с тестами), размеры и допуски, цвет (Pantone), логотип (размер, метод, позиция), функциональные тесты, упаковка единицы, маркировка (FNSKU, Made in China, предупреждения), мастер-коробка (единиц, размер, вес, маркировка), инспекция (AQL), golden sample, сроки, штрафы.

## 8. Техническое задание для дизайнера упаковки
```
Project: retail box for [Brand] [product]
1. Dieline: [L x W x H] mm, [box type: tuck end / mailer / sleeve] —
   factory dieline attached (AI/PDF).
2. Brand: logo files attached, colors Pantone [ ], fonts [ ].
3. Front: logo, product name "[ ]", 3 icons: [Leakproof] [BPA-free]
   [Dishwasher safe], product photo/illustration.
4. Back: contents ("6 bags + brush"), sizes, care instructions (EN + AR),
   material, "Made in China", website/e-mail, recycling icon.
5. Bottom: blank white area 50 x 25 mm for FNSKU label.
6. Sides: logo + tagline.
7. Style references: [links]. Avoid: [ ].
8. Deliverables: print-ready PDF (CMYK, 3 mm bleed, outlined fonts),
   3D mockup PNG for Amazon images, editable source files.
9. Budget/time: [$ / days], 2 revision rounds.
```
**RU:** проект коробки: развёртка от фабрики, бренд, содержание лицевой и задней сторон (EN + AR), белое поле 50×25 мм для FNSKU, референсы, требования к файлам (печатный PDF, CMYK, вылеты 3 мм, кривые), 3D-мокап, исходники, бюджет и сроки.

## 9. Шаблон создания листинга
| Поле | Ваш текст | Лимит / правило |
|---|---|---|
| Product type | | Проверить комиссию и BSR |
| Brand | | Как в Brand Registry |
| Title (EN) | | ≤ 200 симв. (рекомендация категории), без запрещённых символов, слово ≤ 2 раз |
| Title (AR, для ОАЭ) | | Вычитка носителем языка |
| Bullet 1–5 | | ~≤ 250 симв. каждый, «ШАПКА – выгода – факт» |
| Description | | ≤ 2 000 симв. |
| Search Terms | | < 250 байт (США), без повторов и брендов |
| Атрибуты | | Все, что применимо |
| Images 1–9 | | MAIN — белый фон, ≥ 85%, ≥ 1 000 px |
| Video | | 30–60 сек |
| A+ (5 модулей) | | Brand Registry |
| Price / Coupon | | ≥ break-even при плановом ACoS |

(Лист **Listing_Template** 📊 считает длину и байты автоматически.)

## 10. Обращения в Amazon Seller Support
**10.1. Потерянные единицы при приёмке**, **10.2. Неверные габариты**, **10.3. Продавец на вашем ASIN**, **10.4. Plan of Action** — в модуле 16.

**10.5. Объединение или разделение вариаций:**
```
Subject: Variation request – add child ASIN to parent B0PARENT
Please add ASIN B0CHILD (Color: Sage) to parent B0PARENT with variation
theme "Color". Both ASINs are the same product in different colors,
same brand (Brand Registry), same seller. Flat file attempt returned
error [code]; screenshot attached.
```

**10.6. Неверная категория / product type:**
```
Subject: Incorrect product type/category – ASIN B0XXXXX
Our ASIN B0XXXXX (silicone food storage bags) is classified as [ ],
which is incorrect and causes a referral fee of [ ]% and wrong browse
node. Correct product type: FOOD_STORAGE_BAG, browse path Home &
Kitchen > Kitchen & Dining > Storage & Organization > Food Storage >
Bags. Please reclassify. Thank you.
```

**10.7. Подавленный листинг, причина неясна:**
```
Subject: Listing suppressed – reason unclear – SKU KH-SB6-GRY-FBA
Our listing is search-suppressed since [date]. Fix Your Products shows
no specific error. We have verified title length, main image (white
background), required attributes. Please identify the exact attribute
causing the suppression.
```

**10.8. Запрос на возмещение за повреждения на складе:**
```
Subject: Reimbursement request – units damaged in FC – FNSKU X00XXXXX
Inventory Ledger shows [N] units marked "Damaged at Amazon fulfillment
center" between [dates] (Reference IDs: ...). No reimbursement found in
Reimbursements report. Please investigate and reimburse per FBA policy.
```

## 11. Сообщения покупателям (в рамках правил)
**Ответ на вопрос о товаре (EN):** «Hello [Name], thank you for your question. The 1,500 ml bag measures 25 × 20 cm and fits a whole chicken breast portion or 3 cups of soup. Please let us know if you need anything else. Best regards, Kivo Home Support.»

**Ответ на жалобу (EN):** «Hello [Name], we are sorry the bag did not seal properly. This is not the quality we stand for. You can request a free replacement or a full refund through Your Orders → Return or Replace items. If you prefer, we can also guide you on correct closing (photo attached). Best regards…»

**Запрещено:** просить изменить или удалить отзыв в обмен на выгоду, просить положительный отзыв, переводить общение вне Amazon, отправлять маркетинговые сообщения.

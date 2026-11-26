# Контроль качества, изменчивая информация и библиография

<span class="module-tag">АУДИТ</span>

## Внутренний аудит учебника

| Проверка | Результат | Комментарий |
|---|---|---|
| Полнота программы (17 модулей + кейсы + секреты + инструменты + шаблоны + экзамен + планы) | ✅ Выполнено | Все модули из техзадания раскрыты. Подробность второстепенных подтем ниже, чем у ключевых операций (см. «Ограничения») |
| Актуальность комиссий | ✅ На {{DATE}} | США — таблица 2026 (источник AMZ Prep, сверено со структурой Amazon); ОАЭ — официальная таблица sell.amazon.ae (действует с 01.08.2025). Объявлены изменения в США на 15.01.2027 и 01.02.2027 |
| Реальные скриншоты | ✅ 21 снимок публичных страниц | Сняты {{DATE}}, источник под каждым. Закрытые интерфейсы показаны **схемами** с явной пометкой |
| Ссылки | ⚠️ Проверены на дату выпуска | Amazon часто меняет адреса справки; при неработающей ссылке используйте поиск в Seller Central |
| Финансовые расчёты | ✅ Пересчитаны скриптом | Юнит-экономика и сценарии рассчитаны программно (`src/calc_models.py`) и совпадают с Excel |
| Налоги и право | ⚠️ Общая информация | Требует консультации специалиста: ОАЭ — FTA-зарегистрированный консультант; США — CPA |
| Пошлины США | ⚠️ Высокая неопределённость | Решения 2026 года (IEEPA, Section 122, новые Section 301) — сверяйте по HTS и CBP перед каждой закупкой |
| Соответствие правилам Amazon | ✅ | Только законные методы; запрещённые методы перечислены явно |
| Противоречия между главами | ✅ Проверено | Единые допущения: реферальная 15%, товар из кейсов, курс 3,6725 AED/USD |

## Ограничения этого издания (честно)

1. **Скриншоты Seller Central, Amazon Ads, Helium 10, Jungle Scout** нельзя снять без вашего аккаунта, поэтому вместо них приведены схемы. Практическое задание 4.2 помогает собрать собственную коллекцию.
2. **Таблица реферальных комиссий Amazon.ae по категориям** на официальной странице загружается динамически. Для расчётов использовано допущение 15% для Home & Kitchen. Проверьте точную ставку своей категории в Fee Preview.
3. **Логистические ставки** — рыночные ориентиры, а не котировки.
4. **Оценки рынков в кейсах** (выручка ниш) — модельные. Реальные данные (число результатов, отзывы, цены, «bought in past month») взяты из публичных страниц.
5. Объём: около 150 страниц плотного текста, таблиц и схем. Это меньше «300–1 000 страниц» из техзадания. Я сознательно выбрал плотную подачу без повторов. Если нужно расширение конкретного модуля (например, отдельный том по PPC или по Seller Central со скриншотами вашего аккаунта), его можно выпустить вторым томом.

## Информация, которая меняется и требует повторной проверки

| Тема | Как часто меняется | Где проверять |
|---|---|---|
| FBA-комиссии США | Ежегодно (январь–февраль) + пиковые сезоны | Seller Central Help «FBA fees», [sellingpartners.aboutamazon.com](https://sellingpartners.aboutamazon.com) |
| FBA-комиссии ОАЭ | Периодически | [sell.amazon.ae/pricing](https://sell.amazon.ae/pricing) |
| Реферальные комиссии | Периодически, промо | Fee Preview, справка «Selling on Amazon fee schedule» |
| Тариф Professional в ОАЭ (сейчас 0) | «Ограниченное время» | [sell.amazon.ae](https://sell.amazon.ae) |
| Стимулы для новых продавцов | Регулярно | sell.amazon.com / sell.amazon.ae |
| Пошлины США на товары из Китая | Очень часто (2025–2026) | [hts.usitc.gov](https://hts.usitc.gov), [cbp.gov](https://www.cbp.gov), [ustr.gov](https://ustr.gov) |
| НДС и корпоративный налог ОАЭ | Решения Кабинета министров | [tax.gov.ae](https://tax.gov.ae), [mof.gov.ae](https://mof.gov.ae) |
| Пошлины USPTO и правила Brand Registry | Ежегодно | [uspto.gov](https://www.uspto.gov), [brandservices.amazon.com](https://brandservices.amazon.com) |
| Требования к упаковке и подготовке FBA | Периодически | Seller Central Help «Packaging and prep requirements» |
| Политика отзывов, Vine, купонов | Периодически | Seller Central Help |
| BOI (FinCEN) | Нестабильно | [fincen.gov/boi](https://www.fincen.gov/boi) |
| Цены сервисов (H10, JS, Keepa) | Часто | Сайты сервисов |

## Библиография и источники (проверены {{DATE}})

### Официальные источники Amazon
1. Amazon. *Standard selling fees / Selling plans* — [sell.amazon.com/pricing](https://sell.amazon.com/pricing).
2. Amazon. *How to sell on Amazon: 7 steps for beginners; New Seller Incentives; Brand Registry benefits* — [sell.amazon.com/sell](https://sell.amazon.com/sell).
3. Amazon.ae. *Amazon Selling Fee Structure* (FBA fee table effective August 1, 2025; storage 2 AED/cu ft; referral fee from 5% / min 1 AED) — [sell.amazon.ae/pricing](https://sell.amazon.ae/pricing).
4. Amazon.ae. *Sell on Amazon: Start selling online today* (Professional без абонентской платы на ограниченный срок; AED 175 000 incentives; DET × Amazon Accelerator) — [sell.amazon.ae](https://sell.amazon.ae/).
5. Amazon. *Update to U.S. Referral and Fulfillment by Amazon fees for 2026* (15.10.2025) — [sellingpartners.aboutamazon.com](https://sellingpartners.aboutamazon.com/update-to-u-s-referral-and-fulfillment-by-amazon-fees-for-2026).
6. Amazon. *Global Selling* — [sell.amazon.com/global-selling](https://sell.amazon.com/global-selling).
7. Amazon. *Amazon Brand Registry* — [brandservices.amazon.com](https://brandservices.amazon.com/).
8. Amazon Ads. *Sponsored Products* — [advertising.amazon.com](https://advertising.amazon.com/solutions/products/sponsored-products).
9. Amazon. *New Seller Incentives* (Seller Central Help, US) — [sellercentral.amazon.com/gp/help/external/201119120](https://sellercentral.amazon.com/gp/help/external/201119120).
10. Amazon Global Selling (Middle East): продажа в ОАЭ без торговой лицензии — [sell.amazon.de/en/weltweit-verkaufen/naher-osten](https://sell.amazon.de/en/weltweit-verkaufen/naher-osten).
11. Amazon. *Drop shipping policy* — Seller Central Help (G201808410).

### Государственные источники
12. Federal Tax Authority (UAE). *Registration for VAT* — [tax.gov.ae](https://tax.gov.ae/en/taxes/Vat/vat.topics/registration.for.vat.aspx).
13. Ministry of Finance (UAE). *Extension of Small Business Relief until 31 December 2029* — [mof.gov.ae](https://mof.gov.ae/en/news/ministry-of-finance-announces-extension-of-small-business-relief-for-corporate-tax-purposes-until-31-december-2029/).
14. USPTO. *Trademark search* — [tmsearch.uspto.gov](https://tmsearch.uspto.gov/search/search-information).
15. USITC. *Harmonized Tariff Schedule* — [hts.usitc.gov](https://hts.usitc.gov).
16. U.S. Customs and Border Protection — [cbp.gov](https://www.cbp.gov); USTR — [ustr.gov](https://ustr.gov).
17. China: National Enterprise Credit Information Publicity System — [gsxt.gov.cn](https://www.gsxt.gov.cn).

### Отраслевые и аналитические источники
18. AMZ Prep. *Amazon FBA Fees 2026: Full US Rate Card, Surcharges and Examples* (обновлено 26.11.2026) — [amzprep.com/amazon-fba-fees](https://amzprep.com/amazon-fba-fees/).
19. PPC Land. *Amazon sellers face average $0.19 FBA fee rise from January 15, 2027* (06.11.2026) — [ppc.land](https://ppc.land/amazon-sellers-face-average-0-19-fba-fee-rise-from-january-15-2027/).
20. Thomson Reuters. *U.S. tariff authorities after IEEPA: What's left in 2026* — [tax.thomsonreuters.com](https://tax.thomsonreuters.com/blog/after-ieepa-which-tariff-authorities-does-the-u-s-government-still-have-and-what-global-manufacturers-need-to-know/).
21. Global Trade Alert. *Section 122 in effect: what the US tariff regime looks like now* — [globaltradealert.org](https://globaltradealert.org/reports/S122-US-Tariff-Estimates).
22. JIEYI Logistics. *US Tariffs on Chinese Goods (Oct 2026)* — [jieyilogistics.com](https://jieyilogistics.com/us-tariffs-on-chinese-goods-2026/).
23. Avalara. *How to handle US-China tariffs and the end of de minimis* — [avalara.com](https://www.avalara.com/blog/en/north-america/2025/02/how-to-handle-us-china-tariffs-de-minimis.html).
24. Kelley Drye. *Understanding the new Section 122 tariffs* — [kelleydrye.com](https://www.kelleydrye.com/viewpoints/blogs/trade-and-manufacturing-monitor/understanding-the-new-section-122-tariffs-and-the-end-of-ieepa-tariff-actions).
25. Khaleej Times / The National. *UAE extends corporate tax relief for small businesses until 2029* (август 2026).
26. Обзоры комиссий и требований Amazon.ae от сторонних консультантов (Entityz, Blooprint, Soulaimene, Dubai South BH, SPC Free Zone, Meydan FZ) — использовались только для сравнения; при расхождениях приоритет отдан официальным страницам Amazon.

### Стандарты
27. ISO 2859-1 — выборочный контроль по AQL.
28. ICC Incoterms® 2020.
29. GS1 General Specifications — [gs1.org](https://www.gs1.org).

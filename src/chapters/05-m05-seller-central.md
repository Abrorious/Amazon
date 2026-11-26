# Модуль 5. Полный справочник по Seller Central

<span class="module-tag">МОДУЛЬ 5 · ИНТЕРФЕЙС</span>

!!! info "Как пользоваться модулем"
    Seller Central закрыт паролем, поэтому здесь приведены **схемы интерфейса**, построенные по официальной справке Amazon. Разделы открываются через **меню-«гамбургер» (☰)** в левом верхнем углу. Названия пунктов в США и ОАЭ в основном совпадают (интерфейс ОАЭ можно переключить на английский). Amazon регулярно переименовывает пункты, поэтому если пункта нет на месте, воспользуйтесь **строкой поиска** в шапке Seller Central: она находит и страницы, и справку.

## 5.1. Общая карта интерфейса

<div class="schema"><span class="schema-label">СХЕМА ИНТЕРФЕЙСА — НЕ СКРИНШОТ</span>
<div class="ui"><div class="ui-bar"><span>☰</span><b>amazon</b><span>seller central</span><span>│ Маркетплейс: United States ▾</span><span>│ 🔍 Search</span><span>│ ✉ Messages</span><span>│ ⚙ Settings</span><span>│ Help</span></div>
<div class="ui-body"><div class="ui-menu">
<div><b>Catalog</b><br>Add Products · Complete Your Drafts · View Selling Applications · Upload Images · Upload & Manage Videos</div>
<div><b>Inventory</b><br>Manage All Inventory · Manage FBA Inventory · FBA Inventory (Inventory Planning) · Send to Amazon / Shipments · Add Products via Upload</div>
<div><b>Pricing</b><br>Pricing Health · Manage Pricing · Automate Pricing · Fee Discounts</div>
<div><b>Orders</b><br>Manage Orders · Order Reports · Manage Returns · Manage SAFE-T Claims</div>
<div><b>Advertising</b><br>Campaign Manager · A+ Content Manager · Vine · Deals · Coupons · Prime Exclusive Discounts · Promotions</div>
<div><b>Stores</b><br>Manage Stores (Brand Store)</div>
<div><b>Growth</b><br>Product Opportunity Explorer · Growth Opportunities · Selection Recommendations</div>
<div><b>Reports</b><br>Payments · Amazon Selling Coach · Business Reports · Fulfillment · Advertising Reports · Return Reports · Tax Document Library</div>
<div><b>Performance</b><br>Account Health · Feedback · A-to-z Guarantee Claims · Chargeback Claims · Performance Notifications · Voice of the Customer · Seller University</div>
<div><b>Apps & Services</b><br>Selling Partner Appstore · Manage Your Apps · Service Provider Network</div>
<div><b>Brands</b><br>Brand Dashboard · Brand Analytics · Customer Reviews · Manage Experiments · Brand Registry</div>
<div><b>Learn</b><br>Seller University · Forums · News</div>
</div></div></div>
<p class="small">Названия пунктов приведены по справке Seller Central (США). Набор пунктов зависит от маркетплейса, тарифа, Brand Registry и экспериментов Amazon.</p></div>

## 5.2. Home Dashboard (главная страница)

| Что это | Стартовая страница с настраиваемыми карточками (*widgets*) |
|---|---|
| Где | Логотип Amazon в левом верхнем углу или «Home» |
| Ключевые карточки | Global Snapshot (продажи, открытые заказы, сообщения покупателей, здоровье аккаунта, отзывы, выплаты), Actions (что требует внимания), Recommendations |
| Что делать ежедневно | Проверить **Account Health** (цвет), **Buyer Messages** (ответить в течение 24 ч), предупреждения о запасах, баланс выплат |
| Ошибка новичка | Игнорировать красные уведомления в Actions: там бывают запросы документов с дедлайном |

## 5.3. Catalog (Каталог)

- **Add Products** («Добавить товары») — поиск существующего ASIN или создание нового (модуль 10).
- **Complete Your Drafts** («Завершите черновики») — незавершённые листинги. Если поля не заполнены, листинг не опубликован.
- **View Selling Applications** («Заявки на продажу») — статусы заявок на ограниченные категории и бренды (*ungating*).
- **Upload Images / Upload & Manage Videos** — загрузка фото и видео к ASIN.
- Практический сценарий: перед закупкой нажмите **Add Products** → найдите похожий товар → **Show limitations** («Показать ограничения»). Так вы узнаете, разрешено ли вам продавать в категории.

## 5.4. Inventory (Запасы)

| Страница | Назначение | Важные кнопки и колонки |
|---|---|---|
| **Manage All Inventory** | Все SKU: статус, цена, остаток | Edit (редактировать), Status: Active / Inactive / Suppressed («подавлен»), меню действий справа (Change to Fulfilled by Amazon, Print item labels, Send/Replenish inventory) |
| **FBA Inventory** (Inventory Planning) | Здоровье FBA-запасов | Available, Inbound, Reserved, Unfulfillable; Days of supply; рекомендации по пополнению; **Aged inventory**; **Stranded**; **Excess** |
| **Send to Amazon** | Создание поставок на склады FBA | Новая поставка, выбор SKU, упаковка, размещение, этикетки (модуль 11) |
| **Shipments** | Список поставок | Статусы Working / Shipped / Receiving / Closed, Reconcile |
| **Add Products via Upload** | Массовая загрузка через Excel-шаблоны (*flat files*) | Download template, Upload, Processing report |

**Колонки, которые нужно понимать:**
- **Available** («Доступно») — можно продать прямо сейчас.
- **Inbound** («В пути») — отправлено, но ещё не принято.
- **Reserved** («Зарезервировано») — в заказах клиентов, в перемещении между складами (*FC transfer*) или в обработке.
- **Unfulfillable** («Непригодно к продаже») — повреждено, возвращено покупателем в плохом состоянии и т.д. Создайте **Removal Order** (заказ на вывоз или утилизацию).

## 5.5. Pricing (Цены)

- **Pricing Health** («Здоровье цен») — где ваша цена выше «Competitive price» и почему вы теряете Featured Offer.
- **Automate Pricing** («Автоматическое ценообразование») — бесплатный репрайсер Amazon с правилами (минимальная и максимальная цена). Для Private Label чаще не нужен, для Wholesale полезен.
- **Fee Discounts** («Скидки на комиссии») — действующие программы снижения комиссий (New Selection и т.п.).

!!! warning "Fair Pricing Policy"
    Резкий подъём цены (например, «в 2 раза в период ажиотажа») или цена, значительно выше недавних цен, может привести к отключению Featured Offer или деактивации листинга по политике справедливого ценообразования. Меняйте цену постепенно.

## 5.6. Orders (Заказы)

- **Manage Orders** («Управление заказами») — для FBA в основном только просмотр, Amazon отправляет сам.
- **Manage Returns** («Управление возвратами») — причины возвратов. **Читайте каждую причину**: это бесплатное исследование качества.
- **SAFE-T Claims** — претензии по FBM-заказам (для FBA обычно не используются).

## 5.7. Advertising (Реклама)

- **Campaign Manager** («Менеджер кампаний») — Sponsored Products, Sponsored Brands, Sponsored Display (модуль 14). Открывается в Seller Central или на [advertising.amazon.com](https://advertising.amazon.com).
- **A+ Content Manager** — расширенное описание (только для Brand Registry).
- **Vine** — программа отзывов от проверенных рецензентов (модуль 13).
- **Coupons, Deals, Prime Exclusive Discounts, Promotions** («Купоны, сделки, скидки для Prime, промоакции») — инструменты скидок (модуль 13).

## 5.8. Stores (Brand Store)
Конструктор фирменного магазина бренда на Amazon (бесплатно, требует Brand Registry). Нужен как точка для трафика из Sponsored Brands и внешней рекламы (модуль 10).

## 5.9. Growth (Рост)
- **Product Opportunity Explorer** («Исследователь продуктовых возможностей») — **бесплатный** инструмент Amazon для анализа ниш: объём поиска, число кликов, рост, средняя цена, число товаров в нише, отзывы. Подробно в модуле 6. Доступность на Amazon.ae уточните в своём аккаунте.
- **Selection Recommendations / Growth Opportunities** — рекомендации Amazon, что добавить и как улучшить листинги.

## 5.10. Reports (Отчёты)

| Отчёт | Где | Для чего |
|---|---|---|
| **Payments → Statement view / Transaction view** | Reports → Payments | Выплаты, удержания, разбивка каждого заказа |
| **Date Range Reports** | Payments → Reports Repository | Ежемесячная сводка для P&L |
| **Business Reports** | Reports → Business Reports | Sessions (сессии), Page Views, **Unit Session Percentage** (конверсия), Buy Box % по ASIN |
| **Fulfillment Reports** | Reports → Fulfillment | Inventory Ledger, Customer Returns, Reimbursements, Storage fees, Inbound performance |
| **Advertising Reports** | Advertising → Reports | **Search term report** — ключевой отчёт для PPC |
| **Tax Document Library** | Reports | Счета Amazon на комиссии (важно для НДС ОАЭ) |

## 5.11. Performance (Показатели)

- **Account Health** («Здоровье аккаунта») — главная страница рисков: Account Health Rating (AHR), Customer Service Performance (ODR), Policy Compliance, Shipping Performance (для FBM). Подробно в модуле 16.
- **Feedback** — отзывы о продавце (не о товаре).
- **A-to-z Guarantee Claims** — претензии покупателей.
- **Performance Notifications** («Уведомления о показателях») — **читать все**. Здесь приходят предупреждения о нарушениях, запросы документов и деактивации.
- **Voice of the Customer** — жалобы покупателей на товар (NCX). Ранний индикатор проблем с качеством.

## 5.12. Brands (Бренды; при Brand Registry)

- **Brand Analytics** — Top Search Terms (популярные поисковые запросы и топ-3 ASIN по кликам), Search Query Performance (ваша доля по запросам), Market Basket, Repeat Purchase. **Бесплатная замена** части платных инструментов.
- **Customer Reviews** — отзывы на ваши товары с возможностью связаться с автором негативного отзыва (Contact Buyer) в рамках правил.
- **Manage Experiments** — A/B-тесты заголовков, главных фото, A+.
- **Brand Dashboard** — рекомендации по бренду.

## 5.13. Settings (Настройки, ⚙)

| Пункт | Что настраивать |
|---|---|
| **Account Info** | Тариф (Your Services), Deposit Methods, Charge Methods, Tax Information, Business Information, Legal Entity |
| **Notification Preferences** | См. модуль 4.6 |
| **Login Settings** | Пароль, 2SV |
| **User Permissions** | Доступы сотрудников |
| **Fulfillment by Amazon** | Настройки FBA: Inbound settings (упаковка, **Inventory placement** — выбор вариантов размещения), Product Support, Prep settings, Barcode preference (**Amazon barcode / Manufacturer barcode**), Unfulfillable inventory automatic removal (автоматический вывоз непригодного товара) |
| **Return Settings** | Адрес возвратов (для FBM), автоматическое одобрение |
| **Gift Options**, **Shipping Settings** | Для FBM |

!!! tip "Сразу после регистрации"
    **Settings → Fulfillment by Amazon:** 1) **Barcode preference → Amazon barcode** (FNSKU), чтобы ваши единицы не смешивались с чужими (модуль 9). 2) Включите **automatic removal** для непригодного товара, чтобы не платить хранение за брак (решите: возврат вам в ОАЭ или утилизация).

## 5.14. Help и Seller Support (Помощь и поддержка)

- **Help** → поиск по справке. **Самые точные правила** находятся в справке Seller Central вашего маркетплейса.
- **Contact Seller Support / Get support** («Связаться с поддержкой»): Help → Get support → выбор темы → описание → e-mail, чат или звонок. Номер обращения (**Case ID**) сохраняйте в журнал.
- **Account Health Support** — отдельная команда для вопросов о блокировках и нарушениях (доступна со страницы Account Health).
- **Seller Forums** — форумы продавцов. Полезны, но это не официальная позиция Amazon.

## 5.15. Amazon Seller App (мобильное приложение)
Приложение **Amazon Seller** (iOS/Android): продажи, сообщения, сканирование штрихкода для проверки ограничений и прибыли (*Product search by camera*), фото товара для листинга, уведомления. Удобно для ежедневной проверки на ходу. Вход с тем же 2SV.

## 5.16. Различия интерфейса ОАЭ и США

| Аспект | Amazon.ae | Amazon.com |
|---|---|---|
| Язык Seller Central | Английский / арабский | Английский / испанский / китайский и др. |
| Тариф | Professional бесплатно (акция) | $39,99 в месяц |
| Easy Ship | Есть | Нет (есть Buy Shipping для FBM) |
| Налоговые настройки | VAT (TRN), счета с НДС | Tax Interview (W-8BEN), sales tax собирает Amazon |
| Арабские атрибуты листинга | Поля на арабском (Language: Arabic) | Нет |
| Набор инструментов Brands/Growth | Часть инструментов может отсутствовать или появляться позже | Полный набор |

!!! task "Задание 5.1. Экскурсия"
    Откройте в своём аккаунте каждый раздел из 5.2–5.14 и отметьте в чек-листе. Найдите через поиск Seller Central: «Product Opportunity Explorer», «Inventory placement», «Account Health».

### Тест
1. Где искать запросы документов от Amazon? 2. Что означает статус Suppressed? 3. Какой отчёт показывает конверсию по ASIN? 4. Какую настройку штрихкода выбрать для Private Label и почему? 5. Чем Account Health Support отличается от обычного Seller Support?
<div class="ans">1 — Performance → Performance Notifications и Account Health, плюс Actions на главной. 2 — листинг скрыт из поиска из-за ошибки (нет фото, нарушение и т.п.). 3 — Business Reports (Unit Session Percentage). 4 — Amazon barcode (FNSKU), чтобы единицы не смешивались с чужими. 5 — специализированная команда по нарушениям и рискам аккаунта.</div>

!!! check "Чек-лист навыков модуля 5"
    - [ ] Я нахожу любой раздел Seller Central через меню или поиск.
    - [ ] Я понимаю колонки Available / Inbound / Reserved / Unfulfillable.
    - [ ] Я знаю, какие отчёты нужны для P&L, PPC и анализа конверсии.
    - [ ] Настроены Barcode preference и automatic removal.

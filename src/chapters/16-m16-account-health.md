# Модуль 16. Account Health и решение проблем

<span class="module-tag">МОДУЛЬ 16 · ЗАЩИТА АККАУНТА</span>

## 16.1. Account Health: что отслеживать

**Performance → Account Health** — главный экран рисков.

| Показатель | Что это | Цель Amazon |
|---|---|---|
| **Account Health Rating (AHR)** | Сводная оценка соблюдения политик (0–1 000; цвета: зелёный, жёлтый, красный) | **≥ 200** («Healthy»); ниже — риск деактивации |
| **Order Defect Rate (ODR)** | Доля заказов с негативным отзывом о продавце, A-to-z претензией или chargeback | **< 1%** |
| **Policy Compliance** | Нарушения: IP, подлинность, безопасность, листинги, отзывы, ограниченные товары | Ноль нерешённых |
| **Shipping Performance** | Для FBM: опоздания, отмены, трекинг | Для FBA отвечает Amazon |
| **Customer Service Dissatisfaction** | Ответы на сообщения | Ответ ≤ 24 ч |

## 16.2. Типы проблем и пошаговые решения

| Проблема | Признак | Что делать |
|---|---|---|
| **Performance Notification** (уведомление) | Сообщение в Performance Notifications | Прочитать полностью, определить: информационное оно или требует действий; сроки; ответить через указанную кнопку |
| **Policy Violation** (нарушение политики) | Account Health → Policy Compliance | Устранить причину (исправить листинг или удалить товар), при необходимости подать апелляцию с доказательствами |
| **Intellectual Property Complaint** (жалоба на IP) | «Received intellectual property complaints» | 1) Проверить, правомерна ли жалоба. 2) Если вы нарушили — удалить листинг, **не спорить**, планировать не повторять. 3) Если жалоба ложная — связаться с заявителем (контакт в уведомлении) для отзыва жалобы, подать апелляцию с доказательствами (ваш товарный знак, дизайн, инвойсы) |
| **Product Authenticity Complaint** (подлинность) | «Inauthentic» | Предоставить **инвойсы поставщика** (с вашими данными, количеством ≥ проданного за 365 дней, контактами поставщика), Letter of Authorization (если перепродаёте), фото товара и упаковки |
| **Restricted Products** (ограниченные товары) | Нарушение политики ограниченных товаров | Удалить листинг, проверить претензии (медицинские, пестицидные), подать апелляцию с исправлениями |
| **Suppressed Listings** (скрытые) | Manage All Inventory → Suppressed | Исправить ошибку (модуль 10.12) |
| **Stranded Inventory** | FBA Inventory → Stranded | Relist / исправить / вывезти (модуль 15) |
| **Customer Complaints / NCX** | Voice of the Customer | Прочитать жалобы; если проблема в качестве — исправить товар; если описание — исправить листинг; NCX выше нормы может привести к снятию листинга |
| **Product Safety Issues** (безопасность) | Деактивация по безопасности | Предоставить тест-репорты, исправить предупреждения; при реальной опасности — прекратить продажу |
| **Listing Hijackers** («захватчики» листинга) | Другой продавец на вашем ASIN | Тест-покупка (*test buy*) для доказательства; жалоба через Brand Registry (Report a Violation) на нарушение товарного знака; бренд на товаре и Transparency для профилактики |
| **Counterfeit Claims** (подделка) | Жалоба покупателя или бренда | Документы цепочки поставки; если вы бренд — доказательства прав |
| **Deactivated Listings** | Листинг неактивен по политике | Исправить причину, апелляция |
| **Account Suspension** (блокировка аккаунта) | Аккаунт деактивирован, продажи остановлены | Подать **Plan of Action** (16.3); не создавать новый аккаунт |
| **Identity Reverification** (повторная верификация) | Запрос документов, выплаты на паузе | Предоставить документы быстро и точно, совпадающие с данными аккаунта |
| **Payment Holds** (задержка выплат) | Резерв на балансе, «account level reserve» | Новый аккаунт, рост продаж, претензии — обычно временно; проверьте Account Health и Payments → Reserve |
| **FBA Reimbursements** (возмещения) | Потери и повреждения на складе | Еженедельная сверка, претензии в установленные сроки |

## 16.3. Апелляции и Plan of Action

**Plan of Action (POA)** — план действий для восстановления листинга или аккаунта. Amazon оценивает его по трём вопросам:

1. **Root cause** («первопричина»): что именно пошло не так — конкретно, без оправданий и без обвинений Amazon или покупателей.
2. **Immediate actions** («немедленные действия»): что вы **уже** сделали — удалили листинг, проверили запасы, вернули деньги, исправили описание.
3. **Preventive measures** («профилактика»): что изменили в процессах — проверка IP до запуска, ежедневный мониторинг, обучение, новые поставщики, чек-листы.

**Структура POA (на английском, кратко, по пунктам):**
```
Subject: Plan of Action – [ASIN / account], [violation type]

Dear Seller Performance Team,
Thank you for the opportunity to address this issue. We take full
responsibility and have investigated it thoroughly.

1) Root cause
- Our product page for ASIN B0XXXXX stated "antibacterial" without
  supporting registration, which violates the Restricted Products policy.

2) Immediate actions taken
- Removed the claim from the title, bullets, A+ and images on [date].
- Reviewed all 6 of our listings for similar claims; corrected 2 more.
- ...

3) Preventive measures
- Every new or edited listing is checked against the Restricted Products
  and Product Claims policies using a written checklist before publishing.
- Weekly review of Account Health and Performance Notifications.
- ...

Attached: [documents]. We appreciate your review.
Best regards, [Name], [Store name], [Merchant token]
```

**Где подавать:** Account Health → нарушение → **Appeal** («Апелляция»). Для аккаунта — по ссылке в уведомлении о деактивации. **Account Health Support** — отдельная линия для консультаций по Account Health (кнопка на странице Account Health).

!!! warning "Ошибки в апелляциях"
    Эмоции, обвинения в адрес Amazon, «копипаст» шаблонов из интернета, общие фразы («мы будем внимательнее»), подделанные или изменённые документы (**это мгновенный бан**), многократная подача одного и того же текста.

## 16.4. Шаблоны обращений

### В Seller Support: потерянные единицы при приёмке
```
Subject: Inbound shipment FBA15XXXXXX – units not received

Hello, shipment FBA15XXXXXX (SKU KH-SB6-GRY-FBA) was delivered on
[date] (POD attached). We shipped 520 units in 13 cartons of 40.
Received: 480 units. 40 units (1 carton) are missing.
Attached: POD, packing list, commercial invoice, carton photos.
Please investigate and reimburse the missing units. Thank you.
```
**RU:** Поставка доставлена [дата] (подтверждение доставки приложено). Отправлено 520 единиц в 13 коробках по 40, принято 480. Не хватает 40 единиц (1 коробка). Приложены POD, упаковочный лист, инвойс, фото. Просим провести расследование и возместить.

### В Seller Support: неверные размеры и вес (переплата FBA)
```
Subject: Incorrect product dimensions – ASIN B0XXXXX

Hello, Amazon's catalog shows dimensions 30x22x8 cm / 0.9 kg for ASIN
B0XXXXX, which places it in a higher fee tier. Actual packaged
dimensions are 20x15x5 cm / 0.36 kg (photos with ruler and scale
attached). Please re-measure the product and refund the fee difference.
```
**RU:** Каталог показывает 30×22×8 см / 0,9 кг (более дорогой тариф), фактически 20×15×5 см / 0,36 кг (фото с линейкой и весами приложены). Просим перемерить и вернуть разницу.

### В Brand Registry: продавец на вашем ASIN
```
Subject: Trademark infringement – unauthorized seller on ASIN B0XXXXX

We are the trademark owner of KIVO HOME (Reg./Serial No. ____).
Seller [name, ID] is offering products under our brand on ASIN
B0XXXXX. We did not manufacture or authorize these units. A test
buy (order # ____) received an item that does not match our product
(photos attached: no logo, different material).
Please remove the offer.
```

### Поставщику: задержка производства
```
Hello [Name], according to our PO dated [date], production should be
completed on [date]. Please send today: (1) current production status
with photos/video, (2) confirmed completion date, (3) reason for delay.
If the new date is later than [date], we will need a discount of X%
per the PO terms to cover lost sales.
```

### Логисту: повреждённый груз
```
Hello, shipment [ref] arrived at [FC/warehouse] on [date] with 3 damaged
cartons (photos and FC receiving report attached). Please open an
insurance claim for the declared value USD ___ and confirm next steps.
```

## 16.5. Как документировать закупки и защищать аккаунт

1. **Инвойсы** от поставщика: ваше имя или компания, адрес, дата, описание товара, количество, цена, данные поставщика (название, адрес, телефон, e-mail, сайт). **Proforma Invoice — не инвойс.** Требуйте **Commercial Invoice**.
2. Храните: PI, CI, PL, подтверждения оплаты, B/L/AWB, таможенные декларации, тест-репорты, отчёты инспекций, фото товара и упаковки, переписку.
3. Для Wholesale — **Letter of Authorization** от бренда или дистрибьютора.
4. Документы в облаке, папки по партиям, срок хранения — **не менее 7 лет** (совпадает с требованиями корпоративного налога ОАЭ).
5. **Никогда** не редактируйте и не «улучшайте» инвойсы.

## 16.6. Справочник: «что делать, если…»

| Если… | Сделайте |
|---|---|
| Пришло письмо «Your account has been deactivated» | Не паникуйте, не создавайте новый аккаунт. Прочитайте причину, соберите документы, напишите POA, подайте один раз качественно |
| Выплаты остановлены | Проверьте Account Health и запросы на верификацию; ответьте на все запросы документов |
| Конкурент оставил ложный отзыв | Report abuse через карточку отзыва или Brand Registry → Customer Reviews; без доказательств шансы невелики |
| Листинг изменён без вас | Brand Registry Support; без Brand Registry — Seller Support с доказательствами |
| Покупатель угрожает плохим отзывом | Помогите в рамках правил (замена или возврат через Amazon). **Не предлагайте** выгоду за удаление или изменение отзыва |
| Пришла жалоба на безопасность | Немедленно проверьте партию; при реальном риске прекратите продажи и сообщите Amazon |

## 16.7. Итоги модуля 16

!!! task "Задание 16.1. Пакет защиты"
    Создайте в облаке структуру папок: Бренд / Партии (по номеру PO) / Документы / Тесты / Переписка. Подготовьте шаблон POA и шаблоны обращений в своём документе.

### Тест
1. Какой ODR допустим? 2. Из каких трёх частей состоит POA? 3. Что приложить при жалобе на подлинность? 4. Можно ли создать новый аккаунт после блокировки? 5. Почему Proforma Invoice недостаточно?
<div class="ans">1 — меньше 1%. 2 — первопричина, немедленные действия, профилактика. 3 — инвойсы поставщика (за 365 дней, с контактами), при необходимости LOA, фото. 4 — нет, это нарушение правил и ведёт к блокировке связанных аккаунтов. 5 — это предварительный счёт, а не подтверждение покупки.</div>

!!! check "Чек-лист навыков модуля 16"
    - [ ] Я ежедневно проверяю Account Health и уведомления.
    - [ ] Я знаю алгоритм действий для 15+ типов проблем.
    - [ ] Я умею писать POA и обращения в поддержку.
    - [ ] Документы по закупкам хранятся систематически.

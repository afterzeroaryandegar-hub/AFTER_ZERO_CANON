# AFTER ZERO — Open Questions & Pending Decisions

## هدف و قاعده استفاده

این سند فقط مواردی را نگه می‌دارد که هنوز واقعاً حل نشده‌اند یا برای تصمیم‌گیری به شواهد و پیشنهاد مشخص نیاز دارند. جزئیات اجراییِ قابل‌تفویض، به‌خودی‌خود پرسش از مالک محصول نیستند؛ آن‌ها باید طبق بخش ۱۹ **GDD.md** توسط تیم‌های تخصصی آماده شوند.

- مالک محصول مرجع نهایی تصمیم‌های محصولی و تغییر هویت یا دامنه بازی است.
- ChatGPT مدیر پروژه و مسئول همگام‌سازی اسناد و ارزیابی پیشنهادهاست.
- تیم‌های طراحی، روایت، هنر، فنی و QA جزئیات اجرایی را در محدوده تصمیم‌های مصوب تکمیل می‌کنند.
- هیچ پیشنهاد یا جزئیات اجرایی تا پیش از تأیید لازم نباید به‌عنوان تصمیم قطعی ثبت شود.
- تصمیم‌های قطعی در **DECISIONS.md** و مشخصات پایدار در سند مرجع مربوط نگهداری می‌شوند.

## 1. تصمیم‌های فوری موردنیاز مالک محصول

در زمان آخرین بازبینی، **هیچ پرسش فوری و مسدودکننده‌ای برای مالک محصول شناسایی نشده است.**

اگر در طراحی تفصیلی گزینه‌ای مطرح شود که یکی از تصمیم‌های مصوب را تغییر دهد، دامنه MVP را گسترش دهد یا تجربه و هویت اصلی بازی را به‌طور معنادار عوض کند، باید پیش از اجرا به مالک محصول ارجاع شود.

## 2. کارهای طراحی و تولیدِ باز — تفویض‌شده به تیم

این موارد کارهای باز تولیدی هستند، نه سؤال‌هایی که مالک محصول باید اکنون شخصاً پاسخ دهد:
**وضعیت فعلی GDD:** پوشش طراحی مستند 99/100 است؛ W4.2 و W7.1 بسته شده‌اند و W7.5 هنوز باز است. بسته‌شدن W7.5 فقط به «بازبینی مستقل» محدود نیست: تکمیل طبقه‌بندی معنایی occurrence/use-site شناسه‌های پایدار، تطبیق ارجاعات و endpointهای بخش‌ها در موجودی فعلی 77 فایل Markdown و چهار Proposed JSON، ثبت اجرای بازتولیدپذیر checker ایستای مستندات، و نتیجه یک بازبین مستقل لازم است. اسکن lexical اولیه روی snapshot قبلی (64 Markdown + چهار JSON) تعداد 4,021 تطبیق منتخب پیدا کرده و در W7 ثبت شده، اما این شمارش جایگزین طبقه‌بندی معنایی نیست. این موارد گیت‌های بستن مستندات‌اند؛ اجرای Godot، تست‌های gameplay/runtime، تست‌های Python محصول، بالانس، benchmark و آماده‌سازی production همچنان خارج از دامنه فعلی‌اند. Checker مستندات یک کنترل ایستای read-only جدا از تست‌های بازی است.


### روایت و محتوا
- تکمیل جزئیات تولیدی صحنه افتتاحیه، شخصیت‌های کلیدی، گروه‌ها، مأموریت‌ها و پایان‌ها در اسناد تخصصی؛ ساختار چهارمرحله‌ای روایت، چهار خانواده پایان‌بندی و شرایط آغازین مشترک 12 Mehr 1405 / 4 October 2026 به‌صورت Proposed ثبت شده‌اند.
- Narrative & Content Bible تدوین شده است؛ کار باز، تکمیل جزئیات تولیدی، یکپارچه‌سازی با Truth Ledger/Dialogue/Quest و آماده‌سازی بسته بازبینی تجمیعی مالک محصول است.

### جهان و شهر
- تکمیل چیدمان تألیفی شهر خیالی و جمع‌وجور، مسیرهای اصلی، نقاط شاخص و فهرست محدود ساختمان‌ها با نمونه قابل‌بازی و ارزیابی عملکرد؛ نام شهر، کشور یا بازسازی جغرافیای واقعی لازم نیست.
- تبدیل [کاتالوگ ساختمان‌ها، Landmarkها و Level Briefs](BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md) به roster مکانی مشخص پس از تعیین جغرافیا و ظرفیت تولید.
- تبدیل [کاتالوگ آیتم و منابع](ITEM_RESOURCE_CONTENT_CATALOG.md) و [چارچوب داده‌ای آن](ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md) به roster تأییدشده برای هر milestone؛ شناسه‌ها و نمونه‌های فعلی Proposed هستند.
- قاعده دسترسی تضمین‌شده به داروی خاص در سند Survival/Medical تعریف شده است: انتخاب deterministic یک منبع اصلی و نگهداری fallback؛ پیاده‌سازی و آزمون پوشش همه Seedهای معتبر هنوز نیازمند شواهد است.

### سیستم‌ها و بالانس
- تنظیم نهایی اعداد و منحنی‌های بقا، جراحت، درمان، عفونت، زامبی‌ها، مبارزه، Inventory، اقتصاد و Crafting با نمونه‌سازی و آزمون؛ بازه‌های اولیه Proposed در GDD 1.1 ثبت شده‌اند.
- Inventory بر پایه وزن و ظرفیت حمل تصویب شده است؛ بازطراحی آن به مدل Slotمحور یا شبکه‌ای بدون تأیید مالک محصول مجاز نیست.
- گونه اصلی زامبی، هویت کلاسیک و غریزی دارد؛ گونه‌های ویژه با توانایی‌های فانتزی جزو جهت مصوب نیستند.
- جزئیات باید با prototype، آزمون بازی و داده‌های قابل‌بررسی تنظیم شوند.

### جامعه و میراث
- تکمیل قواعد اجرایی جذب، مهارت‌ها، نیازها، وظایف، روابط، اعتماد، خودمختاری و شبیه‌سازی جمعیت؛ [سند Progression/Skills/Knowledge](PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md) تدوین شده اما هنوز Proposed است.
- بازبینی معیارهای Proposed واجدشرایط‌بودن جانشین و انتقال نقش‌ها/دارایی‌های شخصی؛ اصل جانشینی و انتقال گزینشی میراث در GDD حفظ شده است.

### ارائه، انتشار و کیفیت
- اسناد پیشنهادی [UX/UI و دسترس‌پذیری](UX_UI_ACCESSIBILITY_LOCALIZATION_SPEC.md)، [Audio Bible](AUDIO_MUSIC_SOUNDscape_BIBLE.md)، [برنامه QA](QA_TEST_STRATEGY_PERFORMANCE_VALIDATION_PLAN.md) و [برنامه انتشار](PRODUCTION_RELEASE_AND_LAUNCH_PLAN.md) تدوین و در مخزن ثبت شده‌اند؛ جزئیات آن‌ها هنوز Proposed هستند و نیازمند نمونه‌سازی، آزمون و بازبینی‌اند.
- اولویت زبان‌های انتشار، ترجمه نهایی، انتخاب فونت و QA کامل زبان‌ها همچنان باز است.
- جزئیات Demo، معیارهای آمادگی Early Access و نسخه 1.0 باید با build واقعی و شواهد QA تعیین شوند؛ سند برنامه انتشار مجوز انتشار نیست.
- benchmark واقعی MVP روی سخت‌افزار هدف هنوز اجرا/تأیید نهایی نشده است.

### خروجی‌های تخصصی تدوین‌شده و ثبت‌شده
- روایت و جهان: Narrative & Content Bible، Timeline/Truth Ledger، District Bible، Faction Dossiers، Character Bible، Narrative Outline، Quest Catalogs و Dialogue Bible.
- سیستم‌ها: Survival/Medical، Zombie AI، Combat، Economy/Trade، Crafting/Construction، Community/Faction، Regional Simulation، Environment/Weather و Vehicle.
- تولید و یکپارچه‌سازی: [Building/Interior/Destruction](BUILDING_INTERIOR_ACCESS_DESTRUCTION_DESIGN.md)، [Building/Interior/Landmark Level Briefs](BUILDING_INTERIOR_LANDMARK_CATALOG_AND_LEVEL_DESIGN_BRIEFS.md)، [MVP Vertical Slice Level Brief](MVP_VERTICAL_SLICE_LEVEL_DESIGN_BRIEF.md)، [Item/Resource Catalog](ITEM_RESOURCE_CONTENT_CATALOG.md)، [Agriculture/Food Production](AGRICULTURE_FOOD_PRODUCTION_ANIMAL_HUSBANDRY_DESIGN.md)، [Progression/Skills/Knowledge](PLAYER_PROGRESSION_SKILLS_KNOWLEDGE_DESIGN.md)، [Save/Load/Persistence](SAVE_LOAD_PERSISTENCE_CONTENT_VERSIONING_DESIGN.md)، UX/UI، Audio، Art/Animation، QA و Production/Release.
- فهرست و بررسی وابستگی‌های میان اسناد در [Specialist Document Register](SPECIALIST_DOCUMENT_REGISTER_AND_CONSISTENCY_REVIEW.md) و [Cross-System State Ownership & Compatibility Matrix](CROSS_SYSTEM_STATE_OWNERSHIP_COMPATIBILITY_MATRIX.md) نگهداری می‌شود.
- [چارچوب Item/Resource Catalog](ITEM_RESOURCE_CONTENT_CATALOG_FRAMEWORK.md) قرارداد داده و اعتبارسنجی را پوشش می‌دهد؛ کاتالوگ تفصیلی، نمونه‌های محتوا را به‌صورت Proposed ثبت می‌کند.

این اسناد خروجی طراحی Proposed هستند؛ ثبت آن‌ها به معنی تأیید Canon، پیاده‌سازی یا اعتبارسنجی نیست. مرجع تفصیلی دامنه همچنان **GDD.md، بخش ۱۹** است.

## 3. موارد فنی و عملیاتی باز

- ارزیابی و انتخاب روش رایگان و قابل‌اتکا برای Agency Agents و orchestration، متناسب با محدودیت سخت‌افزار و دسترسی GitHub/Claude Code Web. در checkpoint فعلی کاربر به لپ‌تاپ دسترسی ندارد و دیگر از Termux استفاده نمی‌کند؛ دسترسی مستقیم مخزن به Claude Code Web نیز قابل اعطا نیست، بنابراین بازبینی آینده باید با پرامپت/خروجی‌های مرحله‌ای و واسطه‌گری کاربر انجام شود.
- اعتبارسنجی عملکرد بازی روی سخت‌افزار هدف واقعی؛ هدف 40 FPS حداقل و 50 FPS ترجیحی است و تا زمان benchmark تضمین‌شده محسوب نمی‌شود.
- هر محدودیت فنی تازه‌ای که بر دامنه، کیفیت یا تجربه مصوب اثر بگذارد باید همراه با شواهد و گزینه‌های جایگزین گزارش شود.

## 4. تصمیم‌ها و وضعیت‌های حل‌شده — برای جلوگیری از طرح مجدد

- شخصیت اصلی بازمانده‌ای عادی و بدون پیشینه قهرمانانه اجباری است.
- زمان آغاز، چند ماه پس از فروپاشی تمدن است.
- جهان ترکیبی از مناطق تحت نفوذ گروه‌های انسانی و مناطق ناشناخته، متروکه یا تحت تهدید زامبی‌هاست.
- شهر اصلی کاملاً خیالی و جمع‌وجور است؛ نام، کشور، مختصات یا بازسازی یک شهر واقعی لازم نیست (D-014).
- فشارهای بقا باید متعادل و معنادار باشند و از ریزمدیریت فرساینده پرهیز شود.
- تجربه بلندمدت ترکیبی از ماجراجویی بقامحور و ساختن آینده، جامعه و میراث نسلی است.
- Inventory وزن‌محور است؛ شبکه فیزیکی پیچیده و مدل Slotمحور، مبنای طراحی نیست.
- بازی یک گونه اصلی زامبی کلاسیک و غریزی با تفاوت‌های محدود دارد.
- مبارزه، مخفی‌کاری و فرار مسیرهای معتبر مواجهه با تهدید هستند.
- معیارهای پایه پیشنهادی جانشینی (بالغ‌بودن، پیوند اجتماعی معتبر، دسترس‌پذیری و نبود دشمنی فعال) و قواعد انتقال دارایی جمعی/شخصی در GDD 1.1 آمده‌اند؛ این جزئیات همچنان Proposed هستند و باید در اسناد Character/Community یکپارچه شوند.
- MVP نسخه 0.1 تصویب شده و محدوده آن در **MVP.md** ثبت است.
- فناوری MVP/P0: Godot 4.8 Stable، Compatibility Renderer و GDScript طبق D-013.
- معماری فنی P0 در **TECHNICAL_ARCHITECTURE.md** ثبت شده است. تصویب معماری به‌تنهایی مدرک پیاده‌سازی یا اعتبارسنجی نیست.
- وضعیت مراحل اجرایی و شواهد تکمیل باید از **ROADMAP.md** و **P0_EXECUTION_PLAN.md** خوانده شود؛ این سند جایگزین گزارش وضعیت فنی نیست.

## 5. گام بعدی

گزارش اجرایی و وابستگی‌های کار در [گزارش آمادگی تولید و کارهای باقی‌مانده](PRODUCTION_READINESS_AND_REMAINING_WORK_REPORT.md) ثبت شده است.

1. ممیزی مستقل W7.5 را روی اسناد مرجع، ثبت شکاف‌ها، وضعیت امتیازها و ارجاع‌های نهایی انجام بده؛ فقط در صورت بسته‌شدن واقعی معیار، امتیاز 100/100 ثبت شود.
2. هر تعارض باقی‌مانده میان GDD، اسناد تخصصی، ثبت کاتالوگ و گزارش‌های وضعیت را با کوچک‌ترین اصلاح مستند برطرف کن؛ تصمیم‌های Proposed را بدون تأیید مالک محصول به Canon تبدیل نکن.
3. موارد باقی‌مانده مربوط به ترجمه، دارایی‌ها، هندسه واقعی، نمونه‌سازی، تست و عملکرد را فقط به‌عنوان دروازه‌های تولید/اعتبارسنجی جداگانه نگه دار؛ در مرحله فعلی آن‌ها را اجرا نکن.
4. پس از رسیدن به 100/100 طراحی مستند، بسته نهایی GDD و فهرست تصمیم‌های Proposed برای بازبینی مالک محصول آماده شود.


## 6. W7.5 final closeout requirements — refreshed 2027-01-02

Current documented coverage remains **99/100**: W7.1 = 3/3, W4.2 = 3/3, W7.5 remains OPEN. W7 §§194–195 record the current 63-Markdown inventory, corrections and validator evidence.

1. **Stable-ID occurrence/use-site completion — PARTIAL.** `STABLE_ID_OCCURRENCE_AND_USE_SITE_LEDGER.md` consolidates owner, principal consumer, roster bounds, alias/sentinel/history and local-test namespace dispositions. It is not yet a complete per-line semantic classification of every occurrence across all 63 Markdown files and four Proposed JSON exports.
2. **Current-inventory section-endpoint reconciliation — PARTIAL.** The current-inventory scan fetched all 63 Markdown blobs and corrected known stale GDD targets. The current navigation links resolve: README 57/57, GDD Reading Summary 5/5, this document 19/19, and Roadmap 1/1. This is not yet an exhaustive semantic reconciliation of every numbered-section endpoint across every document. The historic W7.1 464-endpoint result remains scoped to its original 56-file snapshot.
3. **Focused static checker — PASS.** On validator-tested HEAD `a1908db5219c6b267da470220aea5d7bc1fff672`, GitHub Actions run `53264066711`, job `164949402335`, executed `python validate_gdd_content_crosswalks.py` with Python 3.12.16. Standard error: no output reported. Exit status: 0. Final result: `PASS — selected ID/count/reference crosswalks are internally consistent.` The checker covers 18 Markdown inputs and four Proposed JSON exports only; it is not a gameplay/runtime test.
4. **Independent reviewer conclusion — NOT DONE.** A reviewer separate from the author must assess the W7 §190 evidence and record PASS/FAIL/deferred findings with immutable refs. The authoring assistant cannot self-certify independence.

A subsequent confirmation run on documentation checkpoint HEAD `116f9ce56d1a9b72ef4b09c1fb36fed777ec2686` also passed (run `53264615717`, job `164951128495`, exit status 0). The latest W7 matrix refresh HEAD `1f236800faefa7f96b8b956b87cd2cf841ebd202` passed again (run `53264902560`, job `164952030110`, exit status 0). The first checker run exposed stale checker expectations and a sentinel-counting defect. The checker now excludes sample-only `DE-000`, validates the Item Catalog §6.15 separation of typed category and functional tags, and checks Crafting §4.2.4's `NORMALIZED_TO_ITEM_CATALOG` unit status. The 50-record Proposed item export was aligned so `tags[]` contains only `functional_tags[]`; no item roster or gameplay design was changed.

W7.5 remains OPEN and documented design coverage remains 99/100 until the remaining semantic occurrence/endpoint work and separate independent review are evidenced. Do not run Godot, GDScript, gameplay, simulation, balance, geometry, save/load, playtest or performance tests in this documentation closeout. Proposed content remains Proposed; no Canon or MVP scope changes are authorized by these corrections.

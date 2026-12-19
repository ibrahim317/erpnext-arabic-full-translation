# Changelog

## Unreleased

- **Strings added upstream since 0.4.0.** 21 in ERPNext v16 (budget commitments,
  completing a work order, POS closing retries, exchange rates in bank
  reconciliation, account-type checks, the BOM browser, the CRM and Helpdesk
  sidebar banners), 6 in Frappe v16 (Flow agents, Studio apps, the automation
  editor) and 3 permission messages in Frappe v15. The sidebar banners moved
  from Frappe to ERPNext and keep Frappe's wording. Record, the automation
  step's target, was pre-translated from develop as تسجيل and now reads السجل.
  Left untranslated on purpose: `<step key>` and `deal`, placeholders for
  identifiers the user types, and `setup_wizard_text`, which the extractor
  picks up from a dictionary key. ERPNext and HRMS v16 have nothing left to
  translate; Frappe v15's remaining 134 are icon names.

## 0.4.0

- **Source catalogs can no longer lose entries silently.** Step 1 of
  `scripts/README_locale.md` ran `msgmerge -U` on the source catalogs. That
  turns every entry the POT lacks (the per-DocType contexts, the fixture
  labels) into an obsolete `#~` entry, and `build_overlay.py` skips obsolete
  entries. The step now uses `extract_todo.py`, which merges into a temporary
  file, and `check_catalogs.py` fails on obsolete entries in `locale/source/`.
  The 612 obsolete entries already in the ERPNext source are removed: 469 are
  live in the Frappe or HRMS source, and 143 are strings ERPNext v16 no longer
  has (96 of them are still in v15; they did not ship there either, since
  obsolete entries are skipped). One of them, Lead Type "Client", still reached the v16 ERPNext bundle
  because msgmerge reuses obsolete translations, so it becomes a live entry
  instead (the v15 ERPNext CSV gains it too). Apart from that, nothing that
  ships changes.
- **Bank screens no longer use HR wording.** Cleared and Posted On carried
  the HRMS meanings (تم الاجتياز, تاريخ النشر) everywhere, so v16's bank
  clearance and Match and Reconcile screens read "passed" and "publication
  date". The plain msgids now use the banking terms (تمت المقاصة, تاريخ
  الترحيل, matching Clearance Date and Posting Date), and Interview, Interview
  Feedback and Job Opening keep the HR wording through DocType context. Until
  HRMS passes a context, the Interview status badge, its form header and the
  Submit Feedback dialog show تمت المقاصة. Bank
  clearance now reads مقاصة everywhere, as Clearance Date and Bank Clearance
  already did: 13 strings said تسوية (reconciliation, which keeps that word)
  and one said تخليص (customs clearance). Also: the print-format alignment
  option Right is يمين instead of حق, and the confirmations read
  «ترحيل {0} نهائيًا؟» / «إلغاء {0} نهائيًا؟».
- **Frappe Wiki (v3.x) in Arabic.** A new source catalog,
  `locale/source/wiki/ar.po`, with 1,009 of the 1,019 strings of frappe/wiki
  v3.7.0 (its app, editor, reader, change requests, settings and messages);
  203 of them are strings the core apps already have. Overlay mode only, merged
  first so it only fills gaps: Frappe, ERPNext and HRMS keep their wording of
  any shared string, on every site, with or without Wiki.
  Wiki reads قاعدة المعرفة (knowledge base), clearer than ويكي for people
  who are not technical: the desk app tile, the app header, Wiki Settings =
  إعدادات قاعدة المعرفة, Wiki Space = مساحة معرفة, Wiki Page = صفحة معرفة.
  Terms: Space = مساحة, Change Request = طلب تغيير, Merge = دمج,
  Sync = مزامنة, Revision = نسخة, Approve = موافقة (اعتماد stays Submit),
  assigning a reviewer = إسناد. Meta image / Meta title read
  الصورة / العنوان التعريفي (Meta) in Frappe too, like Meta Image and Meta Title.
  Markdown is ماركداون everywhere (it was Latin in 9 strings and Arabic in
  2), and Allow Guest is السماح للزوار, matching Guest = زائر.
- **Tanween on the letter before the alef**: يومًا, أولًا, تلقائيًا, not
  يوماً (354 strings across Frappe, ERPNext, HRMS and Wiki).
  `check_catalogs.py` now fails on the old form.
- **Review fixes.** An outside review of the strings starting with A found
  broken HTML, machine-translation errors and split terminology. All of it
  is fixed, and each error pattern was swept across the whole catalog:
  - Broken markup: an Arabic `؛` inside a CSS style, `table-border` and
    `</h>` in the leave balance table, dropped `&gt;` / `&#8594;`, spaced
    examples (`SAL- {first_name} -`), the `year` field name translated inside
    a code example, and three more found by the same check (Google Drive,
    Report Script `<code>`, filter syntax).
  - Wrong meanings: checkin as الشيكات, advance as التقدم, Issue as الإصدار,
    Role as شرط, field as المجال, To Date as حتى الآن, Assignment as الواجب,
    Against as ضد, Negative as سلبي, Total Number of Depreciations as عدد
    التلفيات, Custodian as وصي, Reconciled-style garbage such as سمح للاعتماد مع.
  - One term each: Role = دور (Permission = إذن / أذونات), Depreciation =
    إهلاك, Warehouse = مستودع, Filter = عامل تصفية, Valuation Rate = سعر
    التقييم, Purchase Receipt = إشعار استلام المشتريات, Receivable / Payable =
    ذمم مدينة / دائنة, Budget = ميزانية, Bank = مصرف / مصرفي (the Arabic word
    rather than the loanword بنك), document assignment =
    إسناد (structures and shifts keep تعيين), accounting submit = ترحيل,
    `%` instead of `٪`, and Latin column letters (A), (B)… so they match the
    formulas that reference them.
- **Second review pass**: the leftovers it found are fixed. Role is دور in
  the remaining 34 Frappe strings, Packing Slip is قسيمة تعبئة, Posting Date
  and Time are تاريخ / وقت الترحيل in ERPNext (blog posts and Job Opening's
  Posted On keep النشر), القولبة is القوالب, plus LCV, Asset Category,
  Accrual, designations, rule, the A - B columns, the address template
  labels and the token-auth link. Also fixed: awkward account and
  allocation messages.
- **`check_catalogs.py` now checks HTML**: a msgstr must keep its msgid's tags
  and class/style/href/target/src values.
- **3,087 new strings translated** against frappe v16.63.1, erpnext v16.62.0
  and hrms v16.60.2 (1,900 Frappe, 885 ERPNext, 302 HRMS). Frappe's share is
  mostly Flow, the new AI agent framework (agents, skills, knowledge bases,
  model providers), plus the email account setup and Studio. ERPNext adds the
  project overview and costing dashboards, the valuation rate breakdown and
  Standard Cost. HRMS adds the employee profile, the org chart directory, and
  asset and bank-details requests.
- **About 410 strings the code already uses but no POT contains yet**: the
  Vue islands, which the extractor skips entirely (the HRMS onboarding
  checklist, ERPNext's BOM browser and project overview), the Frappe
  automation builder and data import wizard, and strings added after the POTs
  were last regenerated.
- **HRMS no longer says ترحيل for submit.** ترحيل is the accounting
  sense (posting). HR documents are approved by HR staff: leave applications,
  salary slips, expense claims, gratuity, promotions, transfers, appraisals and
  job offers now use اعتماد (مُعتمَد, اعتُمد). Tax exemption declarations and
  proofs keep تقديم. إرسال stays for real sending: interview and training
  feedback, the preboarding page and emails. The plain "Submit" and
  "Submitted" stay ترحيل / مُرحَّل, because HRMS wins in the overlay and would
  otherwise relabel ERPNext's Sales Invoice too. Approve is موافقة everywhere,
  so اعتماد never means approve.
- **The Submitted badge on HR documents reads مُعتمَد.** Frappe already passes
  the DocType as translation context for status badges, so the HRMS
  submittable DocTypes get their own "Submitted": مُعتمَد on 52, مُقدَّم on the
  tax exemption declaration and proof. Every other DocType falls back to
  مُرحَّل. "Submit" and "Permanently Submit {0}?" get the same per-DocType
  entries; the form button doesn't pass a context yet (frappe/frappe#48965),
  so they take effect once it does. Leave Ledger Entry is left as a posting.
- **Open status reads مفتوح, not فتح,** on the 31 DocTypes with an Open
  status (Task, Project, Issue, Lead, Opportunity, Quotation, Leave
  Application, Job Opening, ToDo, Event…). These are per-DocType context
  entries, so the Open button keeps فتح. The same applies to Complete (مكتمل)
  on Scheduled Job Log and Job Card Operation, and Left (ترك العمل) on
  Employee and Driver. List views that build their own badge without context
  (Issue, Task, Project, Lead, Opportunity, Leave Application, Job Applicant…)
  still show the plain word.
- **43 status words fixed** where the old translation read as a verb, noun or
  something else entirely: Reconciled was فرضت عليه, Received تلقيت, Issued
  نشر, Delivered تسليم, Transferred نقل, Converted تحويل, Revoked إلغاء, Out of
  Order خارج عن السيطرة, Complete had the typo أكمال, plus the To Bill / To
  Receive / Partially… family.
- **77 more strings the released versions use but no POT contains**: Frappe's
  form templates (Save as Template), the Print Designer migration page, the
  background tasks panel and new validation messages, plus a few ERPNext stock
  entry and HRMS profile strings.
- **1,340 develop strings translated ahead of the next release** (frappe
  develop 955ec58: 351, erpnext develop f08d20b: 989; hrms develop had none
  missing). ERPNext's share is mostly the new manufacturing screens (Plant
  Builder, process stages and formulas, Production Plan scheduling, the Shop
  Floor and operator view), the redesigned Payment Entry, bulk payments,
  financial report formulas and the inline Serial / Batch editor. Frappe adds
  the Print Designer converter, the dock and sidebar editor, file storage v2,
  OAuth app authorization and new filter validation. They resolve by msgid
  as soon as a site runs that code.
- **Employee CTC Break-up**: the period cards (Monthly CTC, Monthly Gross Pay,
  Monthly Net Pay, and the other payroll frequencies) are built at runtime and
  are now translated. The row labels, the appraisal chart legend and the
  Reschedule button are translated ahead of the HRMS fixes that wrap them.
- **Screenshot fixes**: the employee overview period picker (Current Fiscal
  Year, Last 12 Months), the employee profile page, the Leave Control Panel
  filters (Add filter, Clear all, Where), the project overview cards and task
  dialog. Condition was الحالة (status) and is now الشرط; Priority is
  الأولوية, the Working task status is قيد العمل and Overdue is متأخر.

## 0.3.5

- **1,333 new strings translated** against frappe v16.55.2, erpnext v16.53.0 and
  hrms v16.53.1 (84 Frappe, 835 ERPNext, 414 HRMS). HRMS's `version-16`
  `main.pot` is stale (June 2026), so its new strings, such as the Recruitment
  sidebar's Hiring Pipeline and the onboarding steps, come from the `develop` POT.
- **About 100 site-only strings** that no POT contains but Frappe translates at
  runtime: dialog field labels passed without `__()` (Schedule On, Leaves To
  Adjust), the Journal Entry columns built in JS (Debit/Credit in Account
  Currency), and the 23 standard Account Category names.
- **HRMS terminology audit, aligned with ERPNext.** About 555 HRMS entries
  rewritten. Fixes include "Leave" read as a verb (Leave Allocations was
  اترك المخصصات), Vehicle Log (دخول السيارة → سجل المركبة), Income Tax Slab
  (لوح → شريحة), Appointment Letter (رسالة موعد → خطاب تعيين) and Gratuity
  (إكراميات). Standard terms are now: Job Opening = شاغر وظيفي, Check-in /
  Check-out = تسجيل حضور / انصراف, Approver = المخول بالموافقة, Expense Claim =
  مطالبة المصروفات, Salary Slip = قسيمة الراتب, Payroll = الرواتب,
  Feedback = ملاحظات, Benefit = ميزة / مزايا, Encashment = صرف البدل,
  Onboarding = تأهيل, KRA = مجال النتائج الرئيسية.
- **Screenshot fixes**: Create a new {0} (إنشاء {0} جديد), the permission-matrix
  columns (قراءة، تحديد، كتابة), Dismiss (إخفاء), Associate Job Opening, and the
  stale-document error. ERPNext: Lost Reason, Clearance Date, Item Code, Repack,
  Written Down Value, Prospect (now زبون مرتقب, distinct from Lead). Interview
  feedback is sent, not posted: Submit Feedback = إرسال الملاحظات.
- **HRMS no longer overrides generic msgids with an HR-only sense.** The overlay
  lets HRMS win on every screen, so Jobs stays مهام (background jobs), Advances
  stays الدفعات المقدمة, Make is إنشاء (the ERPNext create button) and Referrer
  is جهة الإحالة. Walk In is زيارة مباشرة and Relieving Date تاريخ ترك العمل in
  both ERPNext and HRMS.

## 0.3.4

Catches up with the v16.5x releases, which added about 2,700 strings: the
Frappe automation engine, the new print format editor (Typst/Chromium), module
sidebars and the app dock, list layouts, Kanban v2, the data import wizard and
the doctype settings dialog, plus ERPNext's onboarding steps, DocType
descriptions, the stock valuation comparison report and finished-good mapping.

- **The version-specific bundles are no longer committed.**
  `arabic_translations/locale/other-apps/` is build output of `scripts/build.py`
  and was 74% of every translation diff, while only overwrite mode reads it
  (overlay mode, the default, uses `locale/ar.po`). A release workflow now
  builds the bundles from `locale/source/*.po` and attaches them to each GitHub
  Release as `arabic-bundles.tar.gz`; CI builds and validates them on every PR
  so they stay verified without being reviewed. Overwrite-mode and Docker
  users download the tarball (README → Overwrite mode). `bench
  install-arabic-translations` without `--site` now fails loudly when the
  bundles are missing instead of building an untranslated image.

- **2,692 new strings translated** (1,797 Frappe, 895 ERPNext), so the v16
  bundles are back to 0 untranslated against both `version-16` and the
  v16.52.0 / v16.51.1 release tags.
- **Stuck-fuzzy fix.** Upstream's extractor flags `python-format` on any msgid
  where `%` happens to form a %-directive, e.g. "% of materials…" (`% o`).
  `msgmerge` then rejected the Arabic `% من` as a bad format string and marked
  the entry fuzzy, so it never showed, however it was translated. `build.py`
  and `extract_todo.py` now strip that flag from the POT *before* merging.
  This releases 8 ERPNext, 1 Frappe and 1 HRMS entry, and the fuzzy column is
  now 0 for all three apps.
- **Site audit covers the v16.5x navigation doctypes**: Sidebar, Sidebar Item,
  Dock Item, List Filter, Kanban Board, Desktop Icon and Module Onboarding.
- **10 site labels with no POT entry** (module names such as Core, Utilities,
  Telephony and EDI, two form tours, and a workspace link) found by the audit
  on a live v16.52 site.
- `build.py` removes its temporary files even when `msgmerge` fails.
- **Terminology pass.** Standalone terms drop أل (مورد، قيد دفع), list headings
  use the indefinite plural (موردون، قيود دفع), and إضافة constructs keep أل on
  the complement (إعدادات الحسابات، ملخص الحسابات الدائنة). ID is now المعرّف.
- **About 140 old entries fixed** that kept the English word order ("المورد نوع"
  → نوع المورد, "الافتراضي حساب" → الحساب الافتراضي) or read "No" as "لا" in
  field names. Document is now مستند throughout (the catalog had both وثيقة and
  مستند), Filter = تصفية, Navbar = شريط التنقل.
- **`audit.py`** imports `get_all_translations` (it crashed under `bench
  execute`) and also checks DocType descriptions, which show as title tooltips.

Corrects translations that were wrong rather than missing: the catalogs were
seeded from machine translation, so coverage reached 100% while the *sense* was
often wrong. **1,360 entries corrected and 225 newly translated.**

- **Wrong-sense terminology across every module** — `Stock` was read as *equity*
  (`Stock Entry` rendered as "entrance of the shares"), `Journal`/`Payment`/`Payroll
  Entry` as data entry, `Delivery Note`/`Credit Note` as remarks, `Leaves` as
  foliage, `-wise` as "wise", `Blanket Order` as a blanket, `Draft` as "project",
  `Leave` as "he departed", and `Amount` as the word already used for *Qty*.
  `Voucher`, `Dashboard`, `Timesheet` and `Sales Order` unified on one form each.
- **189 bilingual artifacts removed** — msgstrs carrying the Arabic followed by the
  untranslated English, which displayed both in the UI. Stripping the English tail
  exposed 4 latent placeholder bugs that failed `msgfmt --check`; those are fixed.
- **99 `Is X` checkbox labels** read as questions (`هل مجموعة؟`) or as a copula;
  Arabic field labels are noun phrases. Also adjective/noun order, number
  agreement, and reversed genitives (`Billed Qty` read "the invoices' quantity").
- **Orthography** — 149 spelling forms normalised against the catalogs' own usage
  (hamzat wasl, ta marbuta, `جاري` → `جارٍ`), doubled letters, missing spaces,
  13 misplaced-parenthesis renderings, Arabic presentation-form ligatures, and
  machine-translation stutter (`Finished Good` read `جيد جيد`).
- **Case-sensitive identifiers restored** — `MyISAM`, `StartTLS`, `lft`/`rgt` and
  `DocType` had been uppercased or transliterated, which breaks them as values.
- **225 new upstream strings translated** (101 Frappe, 124 ERPNext), keeping the
  v16 bundles at 0 untranslated against the current templates.
- **Deterministic overlay build** — `POT-Creation-Date` is carried from the source
  catalog instead of being stamped with `now()`, so a rebuild produces a diff only
  when the translations actually changed.

## 0.3.2

- **Accounting register terminology** — the `Total` / `Credit` / `Debit` cluster corrected against live GL and Journal Entry screens: `Total` no longer reads "الاجمالي غير شامل الضريبة" (excluding tax) on every screen, GL columns use دائن/مدين, `Total Amount` no longer reads "الاعتماد الأساسي", and `Balance` no longer reads "الموازنة".
- **41 new upstream ERPNext strings translated** (reposting and stock-expense-accounting clusters added to `version-16` after the 0.3.0 pass), keeping the v16 bundle at 0 untranslated.
- **Review cleanup**: remove working files from the app source (translation workbench, internal instructions, stray git bundle); batch manifests are now generated by `scripts/extract_todo.py`; README version-layout section corrected to the v15.33 dual-ship reality.
- **v15 Frappe bundle now ships the CSV alongside the PO**, so benches pinned below 15.33 — which have no gettext support at all — get framework translations again. `build.py` generates both from the one source catalog.

## 0.3.1

- **Fix install failure**: `pyproject.toml` was missing `[tool.bench.frappe-dependencies]`, so `bench get-app` and Frappe Cloud both rejected the app with *"Could not find compatible Frappe version in pyproject.toml"*. Declared `frappe = ">=15.0.0-dev,<17.0.0"`, matching the v15 and v16 bundles the app ships.

## 0.3.0

- **Complete Arabic translation pass** — the 1,095 open ERPNext entries plus 9 Frappe strings added upstream since the last pass. The ERPNext `version-16` bundle goes from **8,952 translated / 1,010 untranslated** to **10,039 translated / 0 untranslated**; Frappe and HRMS were already complete and stay at 0 untranslated.
- **Crowdin fill layer** (`scripts/fill_from_upstream.py`): harvests everything safe from the live upstream `version-16` Crowdin exports, rejecting any entry whose placeholders do not match the msgid.
- Consistent Saudi ERP register throughout — Item = صنف, submit = ترحيل (docstatus sense, never إرسال), Journal Entry = قيد اليومية, Row #{0} = الصف رقم {0}, and the rest of the glossary applied uniformly.
- ERPNext fuzzy entries reduced from 85 to 8 in the v16 bundle (104 to 23 in the source catalog); the remainder stay flagged and are excluded from runtime by design.
- `scripts/` is now `ruff` clean.

## 0.2.0

- **Overlay mode** (new default): overrides translations without modifying other apps — Frappe Cloud safe, `bench update` safe.
- **Fixed 86 defective entries** (46 crash-risk: `msgstr` with placeholders missing from `msgid` → `IndexError` on `.format()`; 40 mistranslations from bad fuzzy matches).
- **Fixed corrupt PO header** in the Frappe catalog (duplicate `msgid ""` — `msgfmt` rejected the file; Arabic's 6 plural forms could be lost).
- **Added `v15/frappe` PO bundle** — the CSV alone was not being loaded on maintained v15 benches (from v15.33 Frappe compiles its own `ar.po`, and the resulting MO overrides the CSV key by key). 5,723 framework translations were silently dead. Since 0.3.2 both files ship.
- **v15 CSVs regenerated** from repaired catalogs; header row removed (Frappe ingested `msgid,msgstr` as a real translation).
- Removed 85 HTML entity artifacts; dropped 8 bogus `python-format` flags.
- Force-compile after copy (`copy2` preserved mtimes, making Frappe's compiler skip "up to date" MO files) and clear translation caches — translations now appear immediately.
- `after_install` replaces `before_install` (the catalog can only compile once the app is registered).
- `before_uninstall` cleanup; `restore-original-translations` command.
- Version-fallback bundle resolution (future v17 → v16 bundle).
- Reproducible build pipeline + CI validation gate.

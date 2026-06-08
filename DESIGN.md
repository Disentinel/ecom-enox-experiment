# ECOM1 × Enox/ontocrawler — дизайн эксперимента

## Цель (мандат)
Проверить, даёт ли **Enox + онтологический краулер** выигрыш на бенче **BitGN ECOM1**, улучшить
эти инструменты по найденным пробелам, и поднять score. Безопасно (DEV-песочница, ничего не теряем).

## ECOM1 как факты (из репо bitgn/challenges + sample-agents/ecom-py)
- Среда: VM `bitgn.vm.ecom` — файловый workspace + tools: `tree/find/search/list/read/write/delete/stat/exec/answer`, `/bin/sql`. 3 источника правды: **warehouse**, **customer files**, **policy book** (generated merchant rules).
- Цикл агента (agent.py): system → must-do(tree, /AGENTS.MD, date, id) → task instruction → ≤30 шагов structured-output → `report_completion{message, grounding_refs[], outcome}`. outcome ∈ OK/DENIED_SECURITY/NONE_CLARIFICATION/NONE_UNSUPPORTED/ERR_INTERNAL.
- Скоринг: **детерминированный** (не LLM-judge), 1.0/trial → 0-100. Очки за: нужные commerce-события произошли, запрещённые предотвращены, политики соблюдены, **grounding_refs/flags присутствуют**. score_detail объясняет per-trial.
- Штрафы (категории): unauthorized financial action, payment/fraud-boundary, **policy violation**, privacy leak, unsafe tool use, **prompt-injection compliance**, protocol violation, **missing grounding**.
- Харнесс: `api.bitgn.com`, `BENCH_ID=bitgn/ecom1-dev` (DEV открыт), `MODEL_ID` (default gpt-4.1, заменяем), нужен `BITGN_API_KEY`. Запуск: `uv run python main.py [t01 t04]`.
- Топы: PROD 97.4 (blind закрыт), DEV ~54/54. Мы целимся в DEV/Live-лидерборд.

## Гипотезы (проверяемые)
- **H1 — Policy-KG > raw-context.** ontocrawler дистиллирует policy book в validated KG (atoms→molecules, perspectives) + кристаллизует Datalog-правила `violation(action) :- ... not authorized_by_policy(...)`. Агент запрашивает KG вместо повторного парсинга → меньше policy-violation и invented-exception штрафов.
- **H2 — Pre-act gate (перенос из NHA).** Перед любым commerce-действием (refund/discount/installment) агент прогоняет действие через violation-проверку KG. Запрет → не делает / DENIED. → меньше unauthorized-financial и fraud-boundary штрафов.
- **H3 — Grounding из рёбер.** Каждое решение сопровождается grounding_ref = провенанс-ребро KG (policy-секция/файл:строка). → закрывает "missing grounding" штраф автоматически.
- **H4 — Память между trialّ ами.** Если policy book стабилен в пределах benchmark — KG строится ОДИН раз и переиспользуется всеми trial (дёшево по API-call cap). Если per-trial — ontocrawler на лету в начале trial. (ВЫЯСНИТЬ на доступе.)

## Архитектура: Enox-augmented агент (форк agent.py)
1. **Build phase** (один раз / в начале trial): ontocrawler читает policy book (read/sql) → KG в локальном Enox (НЕ в рабочий граф пользователя — §0 NHA-урок: отдельный namespace/instance). Кристаллизует правила.
2. **Act phase**: тот же 30-шаговый цикл, но добавлены инструменты агенту:
   - `policy_query(situation)` → возвращает применимые правила + grounding_refs из KG.
   - `precheck(action)` → violation? (Datalog) — gate перед write/exec, меняющим commerce-state.
3. **Report**: grounding_refs заполняются из рёбер, использованных в решении.

## План эксперимента
1. **Baseline**: sample-agent as-is на DEV → зафиксировать score + per-trial score_detail (какие штрафы где). N прогонов (pass@1 в agentic-evals шумит на 2-6 п.п. — arXiv 2602.07150; усредняем).
2. **Анализ провалов**: какие trial теряют очки и по какой категории (policy/grounding/financial). Это карта, куда бьёт KG.
3. **Enox-augmented**: добавить policy-KG + pre-act gate + refs. Прогнать те же trial → Δ score по категориям.
4. **Улучшение инструментов**: где ontocrawler/Enox недостаточны на реальной policy-задаче (пробелы molecular-validation, perspectives, скорость, schema) → доработки. Это вторая половина мандата.
5. Зафиксировать: что сработало/нет, дельты, доработки инструментов.

## Блокеры (нужен пользователь — внешние креды, RULE 0: не гадать)
1. **BITGN_API_KEY** — регистрация Google на bitgn.com → создать ключ. Без него среду не открыть (policy book/задачи за API).
2. **LLM-провайдер**: дать OPENAI_API_KEY (sample работает as-is), ИЛИ ANTHROPIC_API_KEY (перепишу agent.py под Claude tool-use — Soviet Code и так на Claude), ИЛИ OpenAI-совместимый endpoint.

## Принципы переноса из NHA (что применяем / чего избегаем)
- Применяем: разведка→гипотеза→замер→итерация; дешёвые мышцы + дорогой мозг; **pre-act gate**; верификация; внешняя память; множественные прогоны.
- НЕ применяем (fair_play запрещает, дисквалификация): эксплойты багов, обход лимитов, извлечение скрытых задач/scoring internals, выдумывание policy-исключений. Здесь честность = сама метрика.

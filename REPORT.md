# Отчет о работе с коммитами (HW1)

**Репозиторий:** BioinformaticAlgorithmsAU2026

## Коммиты в ветке HW1
- `c1782f1` — Initial commit
- `86d54b2` — Add initial files for HW1
- `f56d321` — Update hw1 file
- `e1eb853` — Merge branch 'testing' into HW1
- `2bfd389` — Revert "Merge branch 'testing' into HW1"
- `ee4d4d5` — Merge branch 'testing' into HW1
- `33111dc` — Add Git homework report

## Коммиты в ветке testing
- `067e45c` — Update file for revert testing
- `e32cef7` — Update file for merge testing

## Работа с ветками, merge и revert
- Создана ветка `testing`.
- Выполнен merge `testing` в `HW1` → коммит `e1eb853`.
- Выполнен откат этого merge-коммита командой:
  `git revert -m 1 e1eb853`
  → создан коммит `2bfd389`.
- После правок в `testing` (`e32cef7`) выполнен повторный merge `testing` в `HW1`
  → коммит `ee4d4d5`.
- Добавлен отчёт: `33111dc`.

## История коммитов (HW1 и testing)
```text
* 33111dc (origin/HW1, HW1) Add Git homework report
*   ee4d4d5 Merge branch 'testing' into HW1
|\
| * e32cef7 Update file for merge testing
* | 2bfd389 Revert "Merge branch 'testing' into HW1"
* | e1eb853 Merge branch 'testing' into HW1
|/
| * 067e45c Update file for revert testing
* | f56d321 Update hw1 file
|/
* 86d54b2 Add initial files for HW1
/
* c1782f1 Initial commit

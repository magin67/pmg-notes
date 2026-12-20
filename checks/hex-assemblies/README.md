# Гексагональные сборки · Hexagonal Assemblies

[Русская серия](https://magin67.github.io/pmg-notes/ru/преобразования-и-сочленения-графов/гексагональные-сборки/) · [English series](https://magin67.github.io/pmg-notes/en/graph-transformations-and-gluing/hexagonal-assemblies/)

Сохраните все восемь файлов Python в одной папке или откройте этот каталог в локальной копии ветки `v5`. Запускайте команды здесь на Python 3.10 или новее. Используйте обычный режим с включёнными проверками `assert`. Параметры `-O`, `-OO` и переменная среды `PYTHONOPTIMIZE` могут отключать проверки.

Keep all eight Python files together or open this directory in a checkout of branch `v5`. Run the commands here with Python 3.10 or later and assertions enabled. Avoid `-O`, `-OO` and the `PYTHONOPTIMIZE` environment variable.

Только `verify_bicyclic.py` требует сторонних пакетов. Проверено на Python 3.12.1 со следующими версиями. / Only `verify_bicyclic.py` needs third-party packages. Tested with Python 3.12.1 and the following versions.

```sh
python -m pip install sympy==1.14.0 networkx==3.6.1
```

Для этих версий пакетов используйте Python 3.12.1, как при проверке. На Python 3.10 установите совместимые версии через `python -m pip install sympy networkx`. / The pinned packages were tested on Python 3.12.1. On Python 3.10 let `python -m pip install sympy networkx` select compatible versions.

## Два независимых цикла · Two independent cycles

```sh
python -B recover_bicyclic.py 6 648 1620
python -B recover_bicyclic.py 6 648 2872
python -B verify_bicyclic.py
python -B verify_profiles.py
python -B audit_bicyclic.py
python -B audit_bicyclic_compare.py
```

Аргументы восстановления включают число ядер N и величины B, C из заметки. Вместо них можно передать один аргумент с массивом коэффициентов F_G в JSON от младшего к старшему. Алгоритм предполагает принадлежность входа модели и ранг два. / Supply the core count N and the quantities B and C defined in the note, or one JSON array of coefficients of F_G in ascending degree. The input is assumed to belong to the rank-two model.

| Программа / Program | Проверяемый результат | Expected check |
|---|---|---|
| [recover_bicyclic.py](recover_bicyclic.py) | Два треугольника с мостом, затем три пути длин 1, 2, 2 | D gives 9 trees, T gives 8 |
| [verify_bicyclic.py](verify_bicyclic.py) | Символьные тождества и прямой подсчёт | Four controls and 236 other assemblies |
| [verify_profiles.py](verify_profiles.py) | Отделение всех списков длин с одним исключением | Only (1, 2, 4) and (2, 2, 3) coincide after reduction |
| [audit_bicyclic.py](audit_bicyclic.py) | Вторая реализация арифметики и расчёт через разбиения границы | Same exception, minimum gap 114 in C before bridges |
| [audit_bicyclic_compare.py](audit_bicyclic_compare.py) | Сравнение двух реализаций | 1,218 correction logarithms and 432 path cases |

## Три независимых цикла · Three independent cycles

```sh
python -B verify_three_cycles.py --crosscheck --full
python -B check_rank3_minimum.py
python -B check_rank3_derivatives.py --samples
python -B check_rank3_derivatives.py
```

| Программа / Program | Проверяемый результат | Expected check |
|---|---|---|
| [verify_three_cycles.py](verify_three_cycles.py) | Склейки двух сборок на десяти гексах и четыре удлинения перемычки | Equal data through order two, 55 and 56 trees |
| [check_rank3_minimum.py](check_rank3_minimum.py) | Минимальность по числу ядер | No such pair on fewer than ten cores |
| [check_rank3_derivatives.py](check_rank3_derivatives.py) | Проверка достаточности при числе рёбер на циклах до 24 включительно | No mixed groups after order three in general or order one without twists |

Флаг `--samples` выполняет только контрольные примеры. Полный запуск включает их и перебор 1 108 020 записей длин и знаков. Ограничение относится к различным рёбрам графа ядер на циклах. Количество мостов произвольно. Обоснование полноты и переход к неограниченным деревьям даны в заметках.

The `--samples` flag runs only control examples. The full run includes these and enumerates 1,108,020 records of lengths and signs. The bound counts distinct core graph edges on cycles. The number of bridges is unrestricted. The notes justify coverage and the reduction for trees of arbitrary size.

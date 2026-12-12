# Шаблоны заметок и навигаторов PMG

Скопировать только необходимый блок в соответствующую языковую папку. Подставить данные вместо угловых скобок, выбрать свободный номер в серии и сверить [поля ревизий](Рабочие%20процедуры%20PMG.md#ревизии-и-переводы). Даты ниже иллюстрируют формат. Указывать фактическую дату работы, согласованный статус и того, кто подготовил текст. Имена в wikilinks задаются от корня `pmg-library` без расширения `.md`.

## Новая русская заметка

```markdown
---
title: "<Название заметки>"
date: 2026-12-12
updated: 2026-12-12
revision: 1
status: draft
text_prepared_by: ChatGPT
translation_key: "<ключ-пары>"
lang: ru
description: "<Какая задача решена и при каких условиях>"
order: 1
---

<Поставить вопрос и привести самый короткий пример, поясняющий его смысл.>

[[en/<путь к переводу>|English]] · [[ru/<путь к навигатору>|К серии]]

## Постановка задачи

<Модель, область действия, соглашения о знаках и нормировках. Ссылка на используемое определение.>

## <Название результата>

> [!info] <Краткий вывод>
> **Утверждение.** <Условия и заключение.>
>
> $$
> <формула>
> $$

<Источник известного результата или связь с предыдущим выводом, если применимо.>

> [!note]- Доказательство
> **Доказательство.** <Последовательность переходов и обоснование каждого шага.> $\square$

## Проверка на примере

<Вершины, веса, исходные данные, независимый расчёт и сравнение.>

## Область применимости

<Что меняется при снятии условия. Как продолжить чтение.>
```

## English companion

```markdown
---
title: "<Note title>"
date: 2026-12-12
updated: 2026-12-12
revision: 1
translated_revision: 1
status: draft
text_prepared_by: ChatGPT
translation_key: "<same-key-as-in-Russian>"
lang: en
description: "<The problem, result and scope>"
order: 1
---

<State the question and introduce the same example as in the Russian note.>

[[ru/<path to the Russian note>|Русский]] · [[en/<path to the navigator>|Series guide]]

## Problem

<Specify the model, sign and normalization conventions. Link to the definition.>

## <Result>

> [!info] <Main conclusion>
> **Proposition.** <Assumptions and conclusion.>
>
> $$
> <formula>
> $$

<Give the source of the result or the link to the earlier argument where applicable.>

> [!note]- Proof
> **Proof.** <Justify each step, including any inversions and boundary cases.> $\square$

## Worked example

<Use the same vertices, weights, independent calculation and comparison.>

## Scope

<State what changes when a condition is removed and suggest further reading.>
```

## Выбор формы изложения

| Жанр | Русская метка | English label | Содержание |
| --- | --- | --- | --- |
| Определение | **Определение.** | **Definition.** | Тип объекта, допустимые аргументы, один пример и один случай за пределами определения |
| Теорема | **Теорема.** | **Theorem.** | Все предпосылки, точный вывод и свёрнутое доказательство или точная ссылка на него |
| Вычисление | **Вычислительный пример.** | **Worked example.** | Вход, метод, число случаев, точность, результат, воспроизводимый скрипт. Использовать блок `[!example]` |
| Исследовательский вопрос | **Гипотеза.** | **Conjecture.** | Формулировка, проверенный диапазон, возможный контрпример и открытый шаг. Вычисления вынести отдельно |

Опустить неприменимые разделы шаблона. Для программной заметки дополнительно использовать правила именования «Пример» и «Example», ссылку на установку, закреплённую версию пакета и соответствующий блокнот.

## Навигатор на русском языке

```markdown
---
title: "<Название серии>"
date: 2026-12-12
updated: 2026-12-12
revision: 1
status: draft
text_prepared_by: ChatGPT
translation_key: "<ключ-серии>"
lang: ru
description: "<Главный вопрос и маршрут>"
order: 0
tags: [разбиения, леса-и-остовы]
---

<Главный вопрос серии и основной результат.>

[[en/<путь к английскому навигатору>|English]] · [[ru/<путь к разделу>|К разделу]]

## Перед чтением

<Соглашения и обязательные предпосылки со ссылками.>

## Порядок чтения

1. [[ru/<путь к первой заметке>|<Название>]]. <Что устанавливается.>
2. [[ru/<путь ко второй заметке>|<Название>]]. <Как используется первый результат.>

## Продолжения

<Отдельно указать доказанные результаты, программные примеры и открытые вопросы.>
```

## English series guide

```markdown
---
title: "<Series title>"
date: 2026-12-12
updated: 2026-12-12
revision: 1
translated_revision: 1
status: draft
text_prepared_by: ChatGPT
translation_key: "<same-series-key>"
lang: en
description: "<Central question and reading path>"
order: 0
tags: [partitions, forests-and-spanning-trees]
---

<Central question and main result.>

[[ru/<path to Russian guide>|Русский]] · [[en/<path to section>|Section]]

## Before reading

<Conventions and prerequisites with links.>

## Reading order

1. [[en/<path to first note>|<Title>]]. <What the note establishes.>
2. [[en/<path to second note>|<Title>]]. <How the first result is used.>

## Further work

<Separate proved results, code examples and open questions.>
```

Приведённые теги годятся для серии о разбиениях и лесах. Заменить их парами из [тематического указателя](../pmg-library/ru/Начало%20работы%20и%20основания/Навигация/Тематический%20указатель.md#поиск-по-тегам). Поле `folder_order` требуется, если страница задаёт порядок папки. При создании серии обновить оба тематических указателя, страницы разделов и карту.

## Проверка перед сохранением

- Сопоставить ключи, порядок, термины и источники. Русская и английская страницы должны ссылаться друг на друга.
- Убедиться, что в итоговом тексте не осталось подсказок шаблона и ссылок на отсутствующие страницы.
- Сверить файлы рисунков. После записи проверить `python -B -m checks --changed`. Для новой серии или изменённых заголовков также проверить собранный HTML.

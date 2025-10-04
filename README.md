# BisectSortedContainers

## Описание
Этот проект демонстрирует эффективное использование библиотеки `sortedcontainers` для реализации быстрого поиска по диапазону значений с помощью бинарного поиска (bisect).

## Основные классы

### Club
Класс для управления коллекцией людей с возможностью:
- Добавления людей
- Сортировки по ID и по возрасту+ID
- **Быстрого поиска людей по возрастному диапазону** (новый метод)

### Dictionary
Класс словаря с функциями:
- Добавления слов с проверкой дубликатов (регистронезависимо)
- Поиска слов по префиксу (регистронезависимо)
- Сохранения оригинального регистра слов

## Особенности реализации

### getPersonsByAge - эффективный поиск по возрасту
```python
def getPersonsByAge(self, minAge: int, maxAge: int) -> list[Person]:
    if minAge > maxAge:
        return []
    
    left_index = self.__sortedKeyList.bisect_key_left((minAge, -float('inf')))
    right_index = self.__sortedKeyList.bisect_key_left((maxAge + 1, -float('inf')))
    
    return list(self.__sortedKeyList[left_index:right_index])
```

**Ключевые моменты:**
- Использует `bisect_key_left` для O(log n) поиска
- `SortedKeyList` отсортирован по ключу `(age, id)`
- `-float('inf')` в ID обеспечивает захват всех элементов с нужным возрастом
- Возвращает срез `[left_index:right_index]` для получения диапазона

### Dictionary - регистронезависимые операции
```python
def addWord(self, word: str) -> None:
    word_lower = word.lower()
    if word_lower not in self.__word_set:
        self.__word_set.add(word_lower)
        self.__words.append(word)
```

**Особенности:**
- `set` для быстрой проверки дубликатов
- `list` для сохранения порядка и регистра
- Сравнение через `.lower()` для регистронезависимости

## Тестирование
Проект включает 18 unit-тестов, покрывающих все методы и граничные случаи.

## Запуск
```bash
python3 main.py
```

## Требования
- Python 3.6+
- sortedcontainers: `pip install sortedcontainers`
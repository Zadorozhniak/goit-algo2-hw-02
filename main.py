from typing import List, Dict, Tuple
from dataclasses import dataclass

#1. Пошук мінімуму та максимуму 

def find_min_max(arr: List[float]) -> Tuple[float, float]:

    if not arr:
        raise ValueError("Масив не може бути порожнім")
    
    # Базовий випадок: один елемент
    if len(arr) == 1:
        return arr[0], arr[0]
    
    # Базовий випадок: два елементи
    if len(arr) == 2:
        return (min(arr[0], arr[1]), max(arr[0], arr[1]))
    
    # Розділяємо масив на дві половини
    mid = len(arr) // 2
    left_min, left_max = find_min_max(arr[:mid])
    right_min, right_max = find_min_max(arr[mid:])
    
    # Володарюємо: об'єднуємо результати
    return (min(left_min, right_min), max(left_max, right_max))


#2. Оптимізація черги 3D-принтера (жадібний алгоритм)

@dataclass
class PrintJob:
    id: str
    volume: float
    priority: int   # 1 – найвищий, 3 – найнижчий
    print_time: int

@dataclass
class PrinterConstraints:
    max_volume: float
    max_items: int

def optimize_printing(print_jobs: List[Dict], constraints: Dict) -> Dict:

    # Перетворюємо словники в об'єкти PrintJob
    jobs = [PrintJob(**job) for job in print_jobs]
    max_vol = constraints["max_volume"]
    max_items = constraints["max_items"]
    
    # Сортуємо: спочатку вищий пріоритет (менше число), стабільне сортування
    # зберігає початковий порядок для однакових пріоритетів
    jobs.sort(key=lambda j: j.priority)
    
    print_order = []
    total_time = 0
    
    # Поточна група (для одночасного друку)
    current_group = []   # список id
    current_volume = 0.0
    current_max_time = 0
    
    for job in jobs:
        # Перевіряємо, чи можна додати завдання до поточної групи
        if (current_volume + job.volume <= max_vol and
            len(current_group) + 1 <= max_items):
            current_group.append(job.id)
            current_volume += job.volume
            current_max_time = max(current_max_time, job.print_time)
        else:
            # Завершуємо поточну групу (якщо вона не порожня)
            if current_group:
                total_time += current_max_time
                print_order.extend(current_group)
            # Починаємо нову групу з поточним завданням
            current_group = [job.id]
            current_volume = job.volume
            current_max_time = job.print_time
    
    # Додаємо останню групу
    if current_group:
        total_time += current_max_time
        print_order.extend(current_group)
    
    return {
        "print_order": print_order,
        "total_time": total_time
    }


# Тестування (наведене в завданні)

def test_printing_optimization():
    # Тест 1: Моделі однакового пріоритету
    test1_jobs = [
        {"id": "M1", "volume": 100, "priority": 1, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 1, "print_time": 150}
    ]

    # Тест 2: Моделі різних пріоритетів
    test2_jobs = [
        {"id": "M1", "volume": 100, "priority": 2, "print_time": 120},
        {"id": "M2", "volume": 150, "priority": 1, "print_time": 90},
        {"id": "M3", "volume": 120, "priority": 3, "print_time": 150}
    ]

    # Тест 3: Перевищення обмежень об'єму
    test3_jobs = [
        {"id": "M1", "volume": 250, "priority": 1, "print_time": 180},
        {"id": "M2", "volume": 200, "priority": 1, "print_time": 150},
        {"id": "M3", "volume": 180, "priority": 2, "print_time": 120}
    ]

    constraints = {
        "max_volume": 300,
        "max_items": 2
    }

    print("Тест 1 (однаковий пріоритет):")
    result1 = optimize_printing(test1_jobs, constraints)
    print(f"Порядок друку: {result1['print_order']}")
    print(f"Загальний час: {result1['total_time']} хвилин")

    print("\nТест 2 (різні пріоритети):")
    result2 = optimize_printing(test2_jobs, constraints)
    print(f"Порядок друку: {result2['print_order']}")
    print(f"Загальний час: {result2['total_time']} хвилин")

    print("\nТест 3 (перевищення обмежень):")
    result3 = optimize_printing(test3_jobs, constraints)
    print(f"Порядок друку: {result3['print_order']}")
    print(f"Загальний час: {result3['total_time']} хвилин")

if __name__ == "__main__":
    # Демонстрація роботи завдання 1
    example_array = [3.5, 1.2, 8.9, -2.3, 5.0, 7.1]
    min_val, max_val = find_min_max(example_array)
    print("Завдання 1:")
    print(f"Масив: {example_array}")
    print(f"Мінімум: {min_val}, Максимум: {max_val}\n")
    
    # Завдання 2
    test_printing_optimization()
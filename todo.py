def add_task(tasks, text):
    tasks.append({"text": text, "done": False})
    return tasks


def list_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return

    for i, task in enumerate(tasks, start=1):
        status = "[x]" if task["done"] else "[ ]"
        print(f"{i}. {status} {task['text']}")


def done_task(tasks, index):
    if 1 <= index <= len(tasks):
        tasks[index - 1]["done"] = True
        print(f"Задача №{index} помечена как выполненная.")
    else:
        print(f"Ошибка: задачи с номером {index} не существует.")
    return tasks

        

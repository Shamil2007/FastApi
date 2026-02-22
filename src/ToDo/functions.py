def reindex_tasks(tasks: list, deleted_id: int) -> list:
    for task in tasks:
        if task["id"] > deleted_id:
            task["id"] -= 1
    return tasks
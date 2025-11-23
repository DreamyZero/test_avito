def test_create_task(page, base_url):
    page.goto(f"{base_url}/projects/1/tasks")
    page.click("button#createTask")

    page.fill("#taskTitle", "Автотест: новая задача")
    page.fill("#taskDescription", "Создано через автоматизированный тест")

    page.click("button#submitTask")

    # Проверка появления задачи
    page.wait_for_selector("text=Автотест: новая задача")
    assert page.is_visible("text=Автотест: новая задача")


def test_open_task_card(page, base_url):
    page.goto(f"{base_url}/projects/1/tasks")

    # Открываем первую задачу
    page.click(".task-item:first-child")

    # Проверяем наличие полей
    assert page.is_visible("#taskId")
    assert page.is_visible("#taskTitle")
    assert page.is_visible("#taskStatus")


def test_search_task(page, base_url):
    page.goto(f"{base_url}/projects/1/tasks")

    page.fill("#search", "Автотест")
    page.press("#search", "Enter")

    page.wait_for_selector("text=Автотест")
    assert page.is_visible("text=Автотест")


def test_open_project_board(page, base_url):
    page.goto(f"{base_url}/projects/1")

    page.click("a#openBoard")

    assert page.is_visible("text=To Do")
    assert page.is_visible("text=In Progress")
    assert page.is_visible("text=Done")

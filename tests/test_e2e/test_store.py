import pytest
import allure
from api.contracts import ByCatContract

@allure.feature("Фільтрація за категоріями")
class TestCategoryFilter:

    @allure.title("Перевірка відповідності UI та API для категорії: {category_name}")
    @pytest.mark.parametrize(
        "category_name",
        [
            "Phones",
            "Laptops",
            "Monitors"
        ],
        ids=["phones_cat", "laptops_cat", "monitors_cat"]
    )
    def test_category_data_integrity(self, store_page, sniff, api_check, category_name):

        with allure.step(f"1. Скидаємо лічильник запитів (Network Snap)"):
            sniff.snap()

        with allure.step(f"2. У UI обираємо категорію: {category_name}"):
            store_page.select_category(category_name)

        with allure.step(f"3. Перехоплюємо API запит до /bycat та отримуємо JSON"):
            # Використовуємо імпортований контракт замість локального класу!
            backend_response = api_check.resp(ByCatContract)

            # Витягуємо назви товарів, які бекенд відправив на фронтенд
            expected_titles = [item.get("title") for item in backend_response.get("Items", [])]

        with allure.step(f"4. Збираємо назви товарів, які реально відобразилися в браузері"):
            actual_titles = store_page.get_displayed_product_titles()

        with allure.step(f"5. Порівнюємо списки (API vs UI)"):
            assert sorted(actual_titles) == sorted(expected_titles), (
                f"Невідповідність даних для категорії {category_name}!\n"
                f"Бекенд віддав: {expected_titles}\n"
                f"Фронтенд показав: {actual_titles}"
            )
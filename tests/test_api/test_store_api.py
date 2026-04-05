import pytest
import allure
from api.contracts import ByCatContract
from api.response_verifier import ResponseVerifier


@allure.feature("API: Фільтрація каталогу")
class TestStoreApi:

    @allure.title("API: Перевірка отримання товарів для категорії: {category_name}")
    @pytest.mark.parametrize(
        "category_id, category_name",
        [
            ("phone", "Phones"),
            ("notebook", "Laptops"),
            ("monitor", "Monitors")
        ]
    )
    def test_api_category_filter(self, api_client, category_id, category_name):

        payload = {"cat": category_id}

        response = api_client.post(ByCatContract.path, payload=payload)

        # 1. Базові API перевірки
        ResponseVerifier.assert_status(response, ByCatContract.expected_status)
        ResponseVerifier.assert_response_time(response, max_time_ms=1500)

        # 2. Перевірка структури даних
        data = response.json()
        assert "Items" in data, f"Бекенд не повернув список 'Items' для категорії {category_name}"
        assert len(data["Items"]) > 0, f"Категорія {category_name} порожня в API!"

        allure.attach(f"Кількість товарів: {len(data['Items'])}", name="API Stats")
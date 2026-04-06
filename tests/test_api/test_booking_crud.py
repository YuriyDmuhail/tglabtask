import allure
from api.response_verifier import ResponseVerifier

@allure.feature("API: Booker CRUD")
class TestBookerLifecycle:

    @allure.title("CRUD: Створення -> Перевірка -> Оновлення -> Видалення")
    def test_booking_crud_chain(self, booker_auth, booker_api):
        # 1. AUTH
        token = booker_auth.get_token()

        # 2. CREATE
        payload = {
            "firstname": "Jim", "lastname": "Brown", "totalprice": 111,
            "depositpaid": True, "bookingdates": {"checkin": "2026-01-01", "checkout": "2026-01-02"},
            "additionalneeds": "Breakfast"
        }
        res_create = booker_api.create(payload)
        booking_id = res_create.json()["bookingid"]

        # 3. READ (Пункт ТЗ: Перевірка що ресурс з'явився)
        res_read = booker_api.get_by_id(booking_id)
        ResponseVerifier.assert_status(res_read, 200)
        ResponseVerifier.assert_response_time(res_read, max_time_ms=2500)
        assert res_read.json()["firstname"] == "Jim"

        # 4. UPDATE
        payload["firstname"] = "James"
        res_update = booker_api.update(booking_id, payload, token)
        assert res_update.json()["firstname"] == "James"

        # 5. DELETE
        res_delete = booker_api.delete(booking_id, token)
        ResponseVerifier.assert_status(res_delete, 201)
        ResponseVerifier.assert_response_time(res_update, max_time_ms=2500)

        # 6. VERIFY DELETION
        res_final = booker_api.get_by_id(booking_id)
        ResponseVerifier.assert_status(res_final, 404)
        ResponseVerifier.assert_response_time(res_final, max_time_ms=2500)
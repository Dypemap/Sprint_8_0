import random
import string

import requests

from config import API_URL


class StellarApi:
    @staticmethod
    def _random_email() -> str:
        suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=8))
        return f"test_{suffix}@test.com"

    def register_user(
        self,
        email: str | None = None,
        password: str = "123456",
        name: str = "Test User",
    ) -> dict:
        user_email = email or self._random_email()
        response = requests.post(
            f"{API_URL}/auth/register",
            json={"email": user_email, "password": password, "name": name},
        )
        response.raise_for_status()
        data = response.json()
        return {
            "email": user_email,
            "password": password,
            "name": name,
            "access_token": data["accessToken"],
        }

    def delete_user(self, access_token: str) -> None:
        requests.delete(
            f"{API_URL}/auth/user",
            headers={"Authorization": access_token},
        )

    def get_bun_id(self) -> str:
        response = requests.get(f"{API_URL}/ingredients")
        response.raise_for_status()
        ingredients = response.json()["data"]
        return next(item["_id"] for item in ingredients if item["type"] == "bun")

    def create_order(self, access_token: str, bun_id: str | None = None) -> dict:
        ingredient_id = bun_id or self.get_bun_id()
        response = requests.post(
            f"{API_URL}/orders",
            headers={"Authorization": access_token},
            json={"ingredients": [ingredient_id, ingredient_id]},
        )
        response.raise_for_status()
        return response.json()["order"]

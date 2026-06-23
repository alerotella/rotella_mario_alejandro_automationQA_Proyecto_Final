import pytest

from pages.users_api_page import UsersAPI
from utils.logger import logger
import pytest_check as check

api = UsersAPI()

def test_get_one_user():
    logger.info("Obteniendo un usuario")

    response = api.get_one_user(1)

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    body = response.json()

    check.equal(
        body["id"],
        1,
        "El ID no coincide"
    )

def test_users():
    logger.info("Obteniendo todos los usuarios")

    response = api.get_users()

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    users = response.json()

    check.is_true(
        len(users) > 0,
        "No se obtuvieron resultados"
    )

    check.is_true(
        isinstance(users, list),
        "LA RESPUESTA NO ES UNA LISTA"
    )

def test_create_user(users_data): # sale del conftest
    logger.info("CREANDO UN USUARIO")

    response = api.create_users(
        users_data["name"],
        users_data["username"],
        users_data["email"]
    )

    check.equal(
        response.status_code,
        201,
        "NO SE CREO EL USUARIO"
    )
    
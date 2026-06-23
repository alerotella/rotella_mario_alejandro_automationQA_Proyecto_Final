import pytest

from pages.post_api_page import PostsAPI
from utils.logger import logger
import pytest_check as check

api = PostsAPI()

def test_get_one_posts():
    #logger.info("Se inicia llamado a un post a la URL: ")
    #logger.info(f"") #agregar la URL
    #posts_id = 2

    #res = api.get_post(posts_id)

    logger.info("Obteniendo un posts")

    response = api.get_one_post(1)

    # assert response.status_code == 200 # se reemplaza por check

    # esto me reporta un listado con los status
    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    # el body va a venir como una lista, adentro un diccionario (así es el json)
    body = response.json()
    
    # en el equal, me traigo lo que necesito del diccionario
    check.equal(
        body["id"], # trae el ID del json para hacer el check
        1,
        "El ID no coincide"
    )

def test_posts():
    logger.info("Obteniendo un post")
    response = api.get_posts()

    check.equal(
        response.status_code,
        200,
        "STATUS INCORRECTO"
    )

    posts = response.json()

    check.is_true(
        len(posts) > 0, # tiene que ser un booleano
        "No se obtuvieron posts"
    )

    check.is_true(
        isinstance(posts,list), # recibe el valor de un objeto y del tipo de dato que quiero averiguar si es el objeto
        "LA RESPUESTA NO ES UNA LISTA"
    )

def test_create_post(posts_data): # lo sacamos de mi conftest donde puedo ir cargando y modificando la data
    logger.info("CREANDO UN POSTS")
    response = api.create_posts(
        posts_data["title"],
        posts_data["body"],
        posts_data["userId"]
    )

    check.equal(
        response.status_code,
        201,
        "NO SE CREO EL POST"
    )


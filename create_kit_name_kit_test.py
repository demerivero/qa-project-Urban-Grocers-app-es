import data
import sender_stand_request



# Funciones auxiliares


def create_kit(kit_body):
    # Crear usuario y obtener token
    auth_token = sender_stand_request.get_new_user_token()

    # Crear kit usando el token
    response = sender_stand_request.post_new_kit(kit_body, auth_token)

    return response


def positive_assert(kit_body):
    response = create_kit(kit_body)
    assert response.status_code == 201
    assert response.json()["name"] == kit_body["name"]


def negative_assert(kit_body):
    response = create_kit(kit_body)
    assert response.status_code == 400



# Puebas del campo name


# 1. name con 1 carácter → válido
def test_create_kit_name_1_symbol_success():
    positive_assert(data.kit_body_1_symbol)


# 2. name con 511 caracteres → válido
def test_create_kit_name_511_symbols_success():
    positive_assert(data.kit_body_511_symbols)


# 3. name vacío → inválido
def test_create_kit_name_empty_error():
    negative_assert(data.kit_body_empty)


# 4. name con 512 caracteres → inválido
def test_create_kit_name_512_symbols_error():
    negative_assert(data.kit_body_512_symbols)


# 5. name con caracteres especiales → válido
def test_create_kit_name_special_chars_success():
    positive_assert(data.kit_body_special_chars)


# 6. name con solo espacios → valido
def test_create_kit_name_spaces_success():
    positive_assert(data.kit_body_spaces)


# 7. name con números → valido
def test_create_kit_name_numbers_success():
    positive_assert(data.kit_body_numbers)


# 8. name ausente → inválido
def test_create_kit_no_name_error():
    negative_assert(data.kit_body_no_name)


# 9. name con tipo incorrecto (int) → inválido
def test_create_kit_name_wrong_type_error():
    negative_assert(data.kit_body_wrong_type)


# 10. name normal válido
def test_create_kit_valid_name_success():
    positive_assert(data.kit_body_valid)
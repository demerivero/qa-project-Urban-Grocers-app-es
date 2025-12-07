headers = {
    "Content-Type": "application/json"
}

user_body = {
    "firstName": "Andrea",
    "phone": "+11234567890",
    "address": "123 Elm Street, Hilltop"
}
product_ids = {
    "ids": [1, 2, 3]
}

# Cuerpos para las pruebas del campo name al crear un kit

# 1. Nombre con 1 caracter (válido)
kit_body_1_symbol = {
    "name": "a"
}

# 2. Nombre con 511 caracteres (válido)
kit_body_511_symbols = {
    "name": "a" * 511
}

# 3. Nombre vacío (0 caracteres) - inválido
kit_body_empty = {
    "name": ""
}

# 4. Nombre de 512 caracteres - inválido
kit_body_512_symbols = {
    "name": "a" * 512
}

# 5. Caracteres especiales - invalido
kit_body_special_chars = {
    'name': '"№%@",'
}

# 6. Solo espacios - inválido
kit_body_spaces = {
    "name": " A Aaa "
}

# 7. Solo números - valido
kit_body_numbers = {
    "name": "12345"
}

# 8. Sin el campo name - invalido
kit_body_no_name = {
}

# 9. Tipo incorrecto (número en vez de string) - invalido
kit_body_wrong_type = {
    "name": 123
}

# 10. Cuerpo base para casos positivos
kit_body_valid = {
    "name": "Mi kit"
}
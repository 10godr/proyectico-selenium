"""Llena automáticamente el formulario de index.html con Selenium."""
from pathlib import Path
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

CARPETA = Path(__file__).parent
FORMULARIO = (CARPETA / "index.html").as_uri()
IMAGEN = CARPETA / "foto.png"

DATOS = {
    "nombre": "Diego",
    "apellido": "Rodríguez",
    "correo": "diegorm1919@gmail.com",
    "genero": "masculino",          # id del radio
    "telefono": "8091234567",
    "nacimiento": "19102006",       # DDMMAAAA, como pide Chrome en español
    "materias": "Programación",
    "hobbies": ["deportes"],        # ids de los checkbox
    "direccion": "Calle 10, Guachupita, Distrito Nacional",
    "estado": "Santo Domingo",
    "ciudad": "Distrito Nacional",
}


def main():
    driver = webdriver.Chrome()  # Selenium 4 descarga el driver solo
    driver.maximize_window()

    try:
        driver.get(FORMULARIO)

        # 1-3 TextBox y Email (nombre y correo)
        driver.find_element(By.ID, "nombre").send_keys(DATOS["nombre"])
        driver.find_element(By.ID, "apellido").send_keys(DATOS["apellido"])
        driver.find_element(By.ID, "correo").send_keys(DATOS["correo"])

        # 4 RadioButton (genero)
        driver.find_element(By.ID, DATOS["genero"]).click()

        # 5 Number (numero de telefono)
        driver.find_element(By.ID, "telefono").send_keys(DATOS["telefono"])

        # 6 DatePicker (fecha de nacimiento)
        driver.find_element(By.ID, "nacimiento").send_keys(DATOS["nacimiento"])

        # 7 AutoComplete (materias )
        driver.find_element(By.ID, "materias").send_keys(DATOS["materias"])

        # 8 CheckBox (hobbies)
        for hobby in DATOS["hobbies"]:
            driver.find_element(By.ID, hobby).click()

        # 9 Upload File: se manda la ruta completa al input
        driver.find_element(By.ID, "imagen").send_keys(str(IMAGEN))

        # 10 TextArea (direccion)
        driver.find_element(By.ID, "direccion").send_keys(DATOS["direccion"])

        # 11 DropDown Estado (Estado)
        Select(driver.find_element(By.ID, "estado")).select_by_visible_text(DATOS["estado"])

        # 12  DropDown Ciudad (hay que elegir estado primero)
        Select(driver.find_element(By.ID, "ciudad")).select_by_visible_text(DATOS["ciudad"])

        # 13  Button (el boton de enviar)
        driver.find_element(By.ID, "enviar").click()

        # Verificación: aparece el resumen con los datos enviados
        resultado = driver.find_element(By.ID, "resultado")
        print("Formulario enviado correctamente:\n")
        campos = resultado.find_elements(By.TAG_NAME, "dt")
        respuestas = resultado.find_elements(By.TAG_NAME, "dd")
        for campo, respuesta in zip(campos, respuestas):
            print(f"{campo.text}: {respuesta.text}")

        time.sleep(5)  # tiempo para verlo en pantalla
    finally:
        driver.quit()


main()

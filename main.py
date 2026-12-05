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
    "genero": "Masculino",      
    "telefono": "8091234567",
    "nacimiento": "19102006",    
    "materias": "Programación",
    "hobbies": ["Deportes"],        # value de los checkbox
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
        driver.find_element(By.ID, "nombre").send_keys(DATOS["nombre"])           # por id
        driver.find_element(By.NAME, "apellido").send_keys(DATOS["apellido"])     # por name
        driver.find_element(By.CSS_SELECTOR, "input[type='email']").send_keys(DATOS["correo"])  # por selector CSS

        # 4 RadioButton (genero)
        # por XPath: busca la etiqueta que dice "Masculino" y le hace clic
        driver.find_element(By.XPATH, f"//label[text()='{DATOS['genero']}']").click()

        # 5 Number (numero de telefono)
        driver.find_element(By.CSS_SELECTOR, "#telefono").send_keys(DATOS["telefono"])  # por CSS (# = id)

        # 6 DatePicker (fecha de nacimiento)
        driver.find_element(By.NAME, "nacimiento").send_keys(DATOS["nacimiento"])  # por name

        # 7 AutoComplete (materias )
        # por XPath: el input conectado a la lista de materias
        driver.find_element(By.XPATH, "//input[@list='lista-materias']").send_keys(DATOS["materias"])

        # 8 CheckBox (hobbies)
        for hobby in DATOS["hobbies"]:
            driver.find_element(By.CSS_SELECTOR, f"input[value='{hobby}']").click()  # por CSS selector

        # 9 Upload File: se manda la ruta completa al input
        driver.find_element(By.CSS_SELECTOR, "input[type='file']").send_keys(str(IMAGEN))  # por CSS selector

        # 10 TextArea (direccion)
        driver.find_element(By.TAG_NAME, "textarea").send_keys(DATOS["direccion"])  # por etiqueta

        # 11 DropDown Estado (Estado)
        Select(driver.find_element(By.NAME, "estado")).select_by_visible_text(DATOS["estado"])  # por name

        # 12  DropDown Ciudad (hay que elegir estado primero)
        # por XPath
        Select(driver.find_element(By.XPATH, "//select[@name='ciudad']")).select_by_visible_text(DATOS["ciudad"])

        # 13  Button (el boton de enviar)
        driver.find_element(By.XPATH, "//button[text()='Enviar']").click()  # por XPath

        resultado = driver.find_element(By.CLASS_NAME, "visible")
        print("Formulario enviado correctamente:\n")
        campos = resultado.find_elements(By.TAG_NAME, "dt")
        respuestas = resultado.find_elements(By.TAG_NAME, "dd")
        for campo, respuesta in zip(campos, respuestas):
            print(f"{campo.text}: {respuesta.text}")

        time.sleep(5)  # tiempo para verlo en pantalla
    finally:
        driver.quit()


main()

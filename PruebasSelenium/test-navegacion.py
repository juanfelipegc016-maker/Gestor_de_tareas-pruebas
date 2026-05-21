import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException


# Imports para manejar ChromeDriver automáticamente
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager


# URL base del servidor local
BASE_URL = "http://localhost:8000/"


# --- Definición de las Funciones de Prueba (test_04 ACTUALIZADA OTRA VEZ) ---


def test_01_titulo_pagina_login(driver):
    """Prueba que la página de login cargue y tenga el título correcto."""
    print("Ejecutando: test_01_titulo_pagina_login")
    try:
        driver.get(BASE_URL + "inicio_sesion.html")
        # Título exacto de tu HTML
        expected_title = "Gestor de tareas - Inicio"
        WebDriverWait(driver, 10).until(EC.title_is(expected_title))
        print(f"-> Éxito: Título de página '{driver.title}' correcto.")
        return True
    except TimeoutException:
        print(f"-> Fallo: El título esperado '{expected_title}' no apareció a tiempo o es incorrecto. Título actual: '{driver.title}'")
    except Exception as e:
        print(f"-> Fallo: Ocurrió un error al cargar la página o verificar el título: {e}")
    return False


def test_02_elementos_presentes_login(driver):
    """Prueba que los campos de correo, contraseña y el botón de inicio de sesión existan."""
    print("\nEjecutando: test_02_elementos_presentes_login")
    try:
        driver.get(BASE_URL + "inicio_sesion.html")
        # Selectores basados en los IDs y atributos de tu HTML
        correo_input = driver.find_element(By.ID, "correo")
        password_input = driver.find_element(By.ID, "password")
        login_button = driver.find_element(By.CSS_SELECTOR, "input[type='submit'][value='Iniciar sesion']")


        # Espera a que sean visibles
        WebDriverWait(driver, 10).until(EC.visibility_of(correo_input))
        WebDriverWait(driver, 10).until(EC.visibility_of(password_input))
        WebDriverWait(driver, 10).until(EC.visibility_of(login_button))


        print("-> Éxito: Campos de correo, contraseña y botón de Iniciar sesion están presentes y visibles.")
        return True
    except NoSuchElementException as e:
        print(f"-> Fallo: No se encontró un elemento esencial del formulario de login. Revisa los IDs ('correo', 'password') o el selector del botón: {e}")
    except TimeoutException:
        print(f"-> Fallo: Uno de los elementos esperados no se hizo visible a tiempo.")
    except Exception as e:
        print(f"-> Fallo: Ocurrió un error: {e}")
    return False


def test_03_interaccion_campos_login(driver):
    """Prueba escribir y borrar texto en el campo de correo."""
    print("\nEjecutando: test_03_interaccion_campos_login")
    try:
        driver.get(BASE_URL + "inicio_sesion.html")
        # Selector para el campo de correo
        correo_input = driver.find_element(By.ID, "correo")
        texto_prueba = "prueba@ejemplo.com"


        WebDriverWait(driver, 10).until(EC.visibility_of(correo_input))


        correo_input.clear()
        correo_input.send_keys(texto_prueba)
        assert correo_input.get_attribute("value") == texto_prueba
        print(f"-> Info: Se escribió '{texto_prueba}' correctamente.")
        time.sleep(0.5)


        correo_input.clear()
        assert correo_input.get_attribute("value") == ""
        print(f"-> Info: Se limpió el campo correctamente.")
        print("-> Éxito: Interacción con campo de correo funciona.")
        return True
    except Exception as e:
        print(f"-> Fallo: Error durante la interacción con el campo de correo: {e}")
    return False


# --- ¡NUEVA ACTUALIZACIÓN test_04: Añadido clic en icono de menú! ---
def test_04_navegacion_menu_DOCENTE_a_crear_tarea(driver):
    """Prueba hacer clic en icono de menú y luego en 'Crear Tarea' desde menú DOCENTE."""
    print("\nEjecutando: test_04_navegacion_menu_DOCENTE_a_crear_tarea")
    screenshot_path = "error_test_04_screenshot.png"
    try:
        # Navega al menú del DOCENTE
        menu_docente_url = BASE_URL + "menu_docente.html"
        driver.get(menu_docente_url)
        print(f"-> Info: Navegado a {driver.current_url}")


        # --- PASO 1: Encontrar y hacer clic en el icono de menú hamburguesa ---
        # Usamos la clase CSS 'menu-icono' que tenía la imagen en tu HTML
        icono_menu_selector = ".menu-icono"
        print(f"-> Info: Esperando que el icono del menú ({icono_menu_selector}) sea clickeable...")
        icono_menu = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, icono_menu_selector))
        )
        print("-> Info: Icono de menú encontrado y clickeable.")
        icono_menu.click()
        print("-> Info: Clic realizado en el icono del menú.")
        # Pequeña pausa opcional para dar tiempo a que la animación del menú termine
        time.sleep(0.5)


        # --- PASO 2: Ahora buscar y hacer clic en el enlace 'Crear Tarea' (que debería estar visible) ---
        selector_css_enlace = "a[href='CrearTarea/Crear_Tarea.html']"
        print(f"-> Info: Esperando que el enlace 'Crear Tarea' sea clickeable (selector: {selector_css_enlace})...")
        link_crear_tarea = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, selector_css_enlace))
        )
        print("-> Info: Enlace 'Crear Tarea' encontrado y clickeable.")


        # --- Haz clic en el enlace ---
        link_crear_tarea.click()
        print("-> Info: Clic realizado en el enlace 'Crear Tarea'.")


        # --- PASO 3: Espera que la URL cambie a la página de Crear Tarea ---
        expected_url_part = "CrearTarea/Crear_Tarea.html"
        print(f"-> Info: Esperando que la URL contenga '{expected_url_part}'...")
        WebDriverWait(driver, 10).until(
            EC.url_contains(expected_url_part)
        )


        print(f"-> Éxito: Navegación a Crear Tarea desde menú docente parece exitosa. URL actual: {driver.current_url}")
        return True


    except TimeoutException as e:
         # Este error puede ocurrir si no se encuentra el icono, el enlace, o si la URL no cambia
         print(f"-> Fallo: Timeout esperando el icono del menú, el enlace 'Crear Tarea', o esperando el cambio de URL.")
         print(f"-> URL actual: {driver.current_url}")
         try:
             driver.save_screenshot(screenshot_path)
             print(f"-> INFO: Captura de pantalla guardada en: {screenshot_path}")
         except Exception as screenshot_error:
             print(f"-> ERROR: No se pudo guardar la captura de pantalla: {screenshot_error}")
         return False
    except Exception as e:
        print(f"-> Fallo: Ocurrió un error inesperado durante la navegación del docente: {e}")
        try:
             driver.save_screenshot(screenshot_path)
             print(f"-> INFO: Captura de pantalla guardada en: {screenshot_path}")
        except Exception as screenshot_error:
             print(f"-> ERROR: No se pudo guardar la captura de pantalla: {screenshot_error}")
        return False
# --- Fin de la función test_04 actualizada ---




def test_05_elementos_presentes_crear_tarea(driver):
    """Verifica la presencia de campos clave en el formulario de Crear Tarea."""
    print("\nEjecutando: test_05_elementos_presentes_crear_tarea")
    try:
        # Asegúrate que esta página sea accesible directamente o tras la navegación de test_04
        driver.get(BASE_URL + "CrearTarea/Crear_Tarea.html")
        # Selectores para campos clave del formulario Crear Tarea
        titulo_input = driver.find_element(By.ID, "titulo")
        descripcion_textarea = driver.find_element(By.ID, "descripcion")
        guardar_button = driver.find_element(By.CLASS_NAME, "btn-guardar") # Busca por clase CSS


        # Espera a que sean visibles
        WebDriverWait(driver, 10).until(EC.visibility_of(titulo_input))
        WebDriverWait(driver, 10).until(EC.visibility_of(descripcion_textarea))
        WebDriverWait(driver, 10).until(EC.visibility_of(guardar_button))


        print(f"-> Éxito: Campos 'Título', 'Descripción' y botón 'Guardar Tarea' están presentes y visibles.")
        return True
    except NoSuchElementException as e:
        print(f"-> Fallo: No se encontró un elemento esperado en el formulario Crear Tarea. Revisa los IDs ('titulo', 'descripcion') o la clase del botón ('btn-guardar'): {e}")
    except TimeoutException:
        print(f"-> Fallo: Uno de los elementos esperados no se hizo visible a tiempo.")
    except Exception as e:
         print(f"-> Fallo: Ocurrió un error: {e}")
    return False




# --- Bloque Principal para Ejecutar las Pruebas ---
if __name__ == "__main__":
    driver = None
    try:
        print("Iniciando WebDriver y gestionando ChromeDriver...")
        # Inicializa Chrome usando webdriver-manager
        service = Service(ChromeDriverManager().install())
        driver = webdriver.Chrome(service=service)
        driver.implicitly_wait(5) # Espera implícita básica
        print("WebDriver iniciado correctamente.")


        print("\n--- Ejecutando Suite de Pruebas ---")
        # Llama a las pruebas
        test_01_titulo_pagina_login(driver)
        test_02_elementos_presentes_login(driver)
        test_03_interaccion_campos_login(driver)


        # Llama a la función ACTUALIZADA que ahora hace clic en el icono de menú primero
        test_04_navegacion_menu_DOCENTE_a_crear_tarea(driver)


        test_05_elementos_presentes_crear_tarea(driver)
        print("\n--- Suite de Pruebas Finalizada ---")


    except Exception as main_error:
        print(f"\nERROR GENERAL EN LA EJECUCIÓN DEL SCRIPT: {main_error}")


    finally:
        if driver:
            print("\nCerrando el navegador...")
            time.sleep(2)
            driver.quit()
            print("Navegador cerrado.")
        else:
            print("\nNo se pudo iniciar el WebDriver, no hay navegador que cerrar.")



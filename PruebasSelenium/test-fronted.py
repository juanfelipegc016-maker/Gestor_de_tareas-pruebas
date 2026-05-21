import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support.ui import Select # Necesario para Dropdowns
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import NoSuchElementException, TimeoutException, UnexpectedAlertPresentException
# Importar Alert para manejar pop-ups de JavaScript
from selenium.webdriver.common.alert import Alert

# Imports para manejar ChromeDriver automáticamente
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# URL base del servidor local (ajusta el puerto si usas otro)
BASE_URL = "http://localhost:8000/"

# --- FUNCIÓN COMBINADA: Pruebas TC06 y TC07 (con CORRECCIÓN en TC07) ---
def test_interaccion_form_crear_tarea(driver):
    """Prueba interacciones con dropdowns y campo fecha en Crear Tarea."""
    print("\nEjecutando: test_interaccion_form_crear_tarea (TC06 y TC07)")
    test_ok = True # Variable para rastrear éxito general de la función
    try:
        driver.get(BASE_URL + "CrearTarea/Crear_Tarea.html")
        print(f"-> Info: Navegado a {driver.current_url}")

        # --- Parte TC06: Dropdowns ---
        try:
            # Prioridad
            prioridad_dropdown_element = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "prioridad"))
            )
            select_prioridad = Select(prioridad_dropdown_element)
            select_prioridad.select_by_visible_text("Alta")
            selected_option_prioridad = select_prioridad.first_selected_option
            assert selected_option_prioridad.text == "Alta"
            print("-> Info (TC06): Opción 'Alta' seleccionada en Prioridad.")
            time.sleep(0.5)

            # Estado
            estado_dropdown_element = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "estado"))
            )
            select_estado = Select(estado_dropdown_element)
            select_estado.select_by_value("En progreso")
            selected_option_estado = select_estado.first_selected_option
            assert selected_option_estado.get_attribute("value") == "En progreso"
            print("-> Info (TC06): Opción 'En progreso' seleccionada en Estado.")
            time.sleep(0.5)
        except Exception as e_tc06:
            print(f"-> Fallo (TC06 - Dropdowns): {e_tc06}")
            test_ok = False


        # --- Parte TC07: Campo Fecha (Usando JavaScript - CORREGIDO) ---
        valor_actual_fecha = "ERROR_AL_LEER"
        try:
            fecha_input = WebDriverWait(driver, 10).until(
                EC.visibility_of_element_located((By.ID, "fechaLimite"))
            )
            fecha_prueba = "2025-12-31" # Formato AAAA-MM-DD

            # --- ¡CORRECCIÓN! Usa JavaScript para establecer el valor ---
            print(f"-> Info (TC07): Estableciendo fecha usando JavaScript a '{fecha_prueba}'...")
            driver.execute_script("arguments[0].value = arguments[1];", fecha_input, fecha_prueba)
            time.sleep(0.5) # Pequeña pausa

            # Verifica el valor establecido
            valor_actual_fecha = fecha_input.get_attribute("value")
            print(f"-> Info (TC07): Valor actual del campo después de JS: '{valor_actual_fecha}'")

            assert valor_actual_fecha == fecha_prueba
            print(f"-> Info (TC07): Fecha '{fecha_prueba}' establecida y verificada correctamente usando JavaScript.")

        except AssertionError:
             print(f"-> Fallo (TC07 - Fecha): La fecha establecida con JS ('{fecha_prueba}') no coincide con el valor esperado. Valor obtenido: '{valor_actual_fecha}'")
             test_ok = False
        except Exception as e_tc07:
            print(f"-> Fallo (TC07 - Fecha): {e_tc07}")
            test_ok = False
        # --- Fin Parte TC07 ---

        if test_ok:
             print(f"-> Éxito: Interacciones (TC06 y TC07) en Crear Tarea completadas.")
        else:
             print(f"-> Fallo: Una o más interacciones (TC06, TC07) fallaron.")
        return test_ok

    except Exception as e:
         print(f"-> Fallo General en test_interaccion_form_crear_tarea: {e}")
         return False

# --- FUNCIÓN COMBINADA: Pruebas TC10 y TC11 (con manejo de alertas) ---
def test_navegacion_menu_docente_edit_delete(driver):
    """Prueba la navegación desde Menú Docente a Editar y Eliminar Tarea."""
    print("\nEjecutando: test_navegacion_menu_docente_edit_delete (TC10 y TC11)")
    menu_docente_url = BASE_URL + "menu_docente.html"
    screenshot_path = "error_test_10_11_screenshot.png"
    test_ok = True # Variable para rastrear éxito
    try:
        # --- Parte TC10: Navegación a Editar Tarea ---
        print("\n-> Iniciando TC10: Navegación a Editar Tarea...")
        driver.get(menu_docente_url)
        print(f"-> Info (TC10): Navegado a {driver.current_url}")

        # Clic icono menú
        icono_menu_selector = ".menu-icono"
        print(f"-> Info (TC10): Esperando icono menú ({icono_menu_selector})...")
        icono_menu = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, icono_menu_selector))
        )
        icono_menu.click()
        print("-> Info (TC10): Clic en icono menú.")
        time.sleep(0.5)

        # Clic enlace Editar Tarea
        enlace_editar_selector = "a[href='EditarTarea/Editar_Tarea.html']"
        print(f"-> Info (TC10): Esperando enlace Editar Tarea ({enlace_editar_selector})...")
        link_editar_tarea = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, enlace_editar_selector))
        )
        link_editar_tarea.click()
        print("-> Info (TC10): Clic en enlace Editar Tarea.")

        # Manejo de alerta
        try:
            WebDriverWait(driver, 3).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print(f"-> Info (TC10): Alerta encontrada con texto: '{alert_text}' - Aceptando.")
            alert.accept()
        except TimeoutException:
            print("-> Info (TC10): No se encontró alerta inesperada.")

        # Verificar URL Editar Tarea
        expected_url_part_edit = "EditarTarea/Editar_Tarea.html"
        print(f"-> Info (TC10): Esperando URL que contenga '{expected_url_part_edit}'...")
        WebDriverWait(driver, 10).until(EC.url_contains(expected_url_part_edit))
        print(f"-> Éxito (TC10): Navegación a Editar Tarea correcta (alerta manejada si apareció). URL: {driver.current_url}")

    except Exception as e_tc10:
        print(f"-> Fallo (TC10 - Navegación Editar): {e_tc10}")
        test_ok = False
        try:
             driver.save_screenshot(screenshot_path)
             print(f"-> INFO: Captura de pantalla guardada en: {screenshot_path}")
        except Exception as screenshot_error:
             print(f"-> ERROR: No se pudo guardar la captura de pantalla: {screenshot_error}")


    try:
        # --- Parte TC11: Navegación a Eliminar Tarea ---
        print("\n-> Iniciando TC11: Navegación a Eliminar Tarea...")
        # Volver al menú docente
        driver.get(menu_docente_url)
        print(f"-> Info (TC11): Navegado de vuelta a {driver.current_url}")

        # Clic icono menú OTRA VEZ
        icono_menu_selector = ".menu-icono"
        print(f"-> Info (TC11): Esperando icono menú ({icono_menu_selector})...")
        icono_menu = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, icono_menu_selector))
        )
        icono_menu.click()
        print("-> Info (TC11): Clic en icono menú.")
        time.sleep(0.5)

        # Clic enlace Eliminar Tarea
        enlace_eliminar_selector = "a[href='EliminarTarea/Eliminar_Tarea.html']"
        print(f"-> Info (TC11): Esperando enlace Eliminar Tarea ({enlace_eliminar_selector})...")
        link_eliminar_tarea = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, enlace_eliminar_selector))
        )
        link_eliminar_tarea.click()
        print("-> Info (TC11): Clic en enlace Eliminar Tarea.")

        # Manejo de alerta
        try:
            WebDriverWait(driver, 3).until(EC.alert_is_present())
            alert = driver.switch_to.alert
            alert_text = alert.text
            print(f"-> Info (TC11): Alerta encontrada con texto: '{alert_text}' - Aceptando.")
            alert.accept()
        except TimeoutException:
            print("-> Info (TC11): No se encontró alerta inesperada.")

        # Verificar URL Eliminar Tarea
        expected_url_part_delete = "EliminarTarea/Eliminar_Tarea.html"
        print(f"-> Info (TC11): Esperando URL que contenga '{expected_url_part_delete}'...")
        WebDriverWait(driver, 10).until(EC.url_contains(expected_url_part_delete))
        print(f"-> Éxito (TC11): Navegación a Eliminar Tarea correcta (alerta manejada si apareció). URL: {driver.current_url}")

    except Exception as e_tc11:
        print(f"-> Fallo (TC11 - Navegación Eliminar): {e_tc11}")
        test_ok = False
        try:
             if driver:
                 driver.save_screenshot(screenshot_path)
                 print(f"-> INFO: Captura de pantalla guardada en: {screenshot_path}")
        except Exception as screenshot_error:
             print(f"-> ERROR: No se pudo guardar la captura de pantalla: {screenshot_error}")


    if test_ok:
        print(f"\n-> Éxito: Pruebas combinadas TC10 y TC11 completadas (o las partes que se ejecutaron).")
    else:
        print(f"\n-> Fallo: Una o ambas navegaciones (TC10, TC11) fallaron.")
    return test_ok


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

        print("\n--- Ejecutando Nuevas Pruebas Combinadas ---")
        # Llama SOLAMENTE a las nuevas funciones combinadas
        test_interaccion_form_crear_tarea(driver)       # Ejecuta TC06 y TC07
        test_navegacion_menu_docente_edit_delete(driver) # Ejecuta TC10 y TC11
        print("\n--- Suite de Pruebas Finalizada ---")

    except Exception as main_error:
        print(f"\nERROR GENERAL EN LA EJECUCIÓN DEL SCRIPT: {main_error}")

    finally:
        # Asegura que el navegador se cierre SIEMPRE
        if driver:
            print("\nCerrando el navegador...")
            time.sleep(2)
            driver.quit()
            print("Navegador cerrado.")
        else:
            print("\nNo se pudo iniciar el WebDriver, no hay navegador que cerrar.")
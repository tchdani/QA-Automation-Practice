from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

# --- SETUP (Configuración del entorno) ---
# Usamos ChromeDriverManager para que baje el driver compatible con tu Chrome automáticamente.
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

try:
    print("1. Navegando a la web...")
    driver.get("https://www.saucedemo.com/")
    
    # --- LOCALIZACIÓN (El puente entre código y DOM) ---
    # Buscamos elementos por su ID (Estrategia más rápida y estable)
    user_element = driver.find_element(By.ID, "user-name")
    pass_element = driver.find_element(By.ID, "password")
    btn_element  = driver.find_element(By.ID, "login-button")

    # --- ACCIÓN (Simulando al usuario) ---
    print("2. Ingresando credenciales...")
    user_element.send_keys("standard_user")
    pass_element.send_keys("secret_sauce")
    
    print("3. Haciendo click...")
    btn_element.click()

    add_cart_element = driver.find_element(By.ID, "add-to-cart-sauce-labs-backpack")

    print("4. Agregando al carrito...")
    add_cart_element.click()


    # --- ASERCIÓN (La prueba de verdad) ---
    # Si no verificamos dónde estamos, no es un test, es solo una automatización.
    # Verificamos si la URL actual contiene "inventory", que es la página de adentro.
    time.sleep(5) # Pausa pequeña para que veas el resultado visualmente
    
    if "inventory.html" in driver.current_url:
        print("✅ TEST PASSED: Login exitoso. Estamos en el inventario.")
    else:
        print(f"❌ TEST FAILED: URL inesperada -> {driver.current_url}")

except Exception as e:
    print(f"💥 ERROR DE EJECUCIÓN: {e}")

finally:
    # --- TEARDOWN (Limpieza) ---
    print("Cerrando navegador...")
    driver.quit()
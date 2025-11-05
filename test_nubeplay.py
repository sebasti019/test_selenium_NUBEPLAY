from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import random

class TestNubePlay:
    def __init__(self):
        self.driver = webdriver.Chrome()
        self.base_url = "https://nubeplay.vercel.app"
        self.wait = WebDriverWait(self.driver, 10)
        
        # Generar usuario único
        self.test_user = {
            'nombre': f"Test User {random.randint(1000, 9999)}",
            'correo': f"test{random.randint(10000, 99999)}@gmail.com",
            'password': "password123"
        }
    
    def test_registro(self):
        """Test de registro"""
        print(" probando registro...")
        
        self.driver.get(f"{self.base_url}/registro")
        time.sleep(2)
        
        # llena form
        self.driver.find_element(By.ID, "nombre").send_keys(self.test_user['nombre'])
        self.driver.find_element(By.ID, "correo").send_keys(self.test_user['correo'])
        self.driver.find_element(By.ID, "password").send_keys(self.test_user['password'])
        self.driver.find_element(By.ID, "confirmar").send_keys(self.test_user['password'])
        
        # envia form
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(3)
        
        
        if "/login" in self.driver.current_url:
            print(" registro exitoso - redirigido a login")
            return True
        else:
            print(" registro fallo")
            return False
    
    def test_login(self):
        """Test de login"""
        print(" probando login...")
        
        # llena form del login
        self.driver.find_element(By.ID, "correo").send_keys(self.test_user['correo'])
        self.driver.find_element(By.ID, "password").send_keys(self.test_user['password'])
        
        # logea
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        time.sleep(3)
        
        
        if self.driver.current_url == f"{self.base_url}/":
            print("login exitoso - Redirigido a home")
            return True
        else:
            print(" login fallo")
            return False
    
    def test_completo(self):
        """test completo registro + login"""
        try:
            print("iniciando test...")
            print(f" Usuario: {self.test_user['correo']}")
            
            
            if not self.test_registro():
                return False
            
           
            if not self.test_login():
                return False
            
            print(" test complletado exitosamente")
            return True
            
        except Exception as e:
            print(f" Error: {e}")
            return False
        finally:
            self.driver.quit()

# Ejecutar test
if __name__ == "__main__":
    test = TestNubePlay()
    success = test.test_completo()
    
    if success:
        print("\ntest paso correctamente!")
    else:
        print("\ntest fallo")
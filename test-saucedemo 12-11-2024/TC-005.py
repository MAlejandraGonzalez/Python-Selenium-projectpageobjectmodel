import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import Select

#abro el navegador
driver = webdriver.Chrome()

#maximiza la pantalla
driver.maximize_window()

#abre el site requerido
driver.get("https://www.saucedemo.com/")
time.sleep(1)
#Seleccionar los cuadros de texto y boton Login
#txt_usuario = driver.find_element(By.CSS_SELECTOR,'[data-test="username"]')
txt_usuario = driver.find_element(By.ID,'user-name')
txt_clave = driver.find_element(By.CSS_SELECTOR,'[data-test="password"]')
btn_login= driver.find_element(By.CSS_SELECTOR,'[data-test="login-button"]')

# Incorporo los datos e ingreso en la ecommerce
txt_usuario.send_keys('standard_user')
txt_clave.send_keys('secret_sauce')
btn_login.click()
time.sleep(4)

####### Aserción del encabezado
lbl_encabezado = driver.find_element(By.CSS_SELECTOR,'#header_container > div.primary_header > div.header_label > div')
assert lbl_encabezado.text == 'Swag Labs',"Falló la aserción del encabezado"
assert driver.title == 'Swag Labs',"Falló la aserción del Título de la pestaña"


########## Selección del producto a adquirir
btn_producto1 = driver.find_element(By.ID,'add-to-cart-sauce-labs-backpack')
btn_carrito = driver.find_element(By.CSS_SELECTOR,'#shopping_cart_container > a')
btn_producto1.click()
time.sleep(2)
btn_carrito.click()
time.sleep(2)

################   Hago el checkout
btn_checkout = driver.find_element(By.ID,'checkout')
btn_checkout.click()

################# Ingreso los datos personales 
txt_nombre = driver.find_element(By.ID,'first-name')
txt_apellido = driver.find_element(By.ID,'last-name')
txt_zip = driver.find_element(By.ID,'postal-code')
btn_continue = driver.find_element(By.ID,'continue')

###################################   Envío de datos para el checkout
txt_nombre.send_keys('NombreComprador')
txt_apellido.send_keys('ApellidoComprador')
txt_zip.send_keys('1414')
btn_continue.click()

################## Click en el botón para ir a "pagar"

# Aserciones de los importe y de el/los productos que están en el carrito
time.sleep(4)
lbl_precio_producto = driver.find_element(By.CSS_SELECTOR,"#checkout_summary_container > div > div.summary_info > div.summary_subtotal_label")
val_importe = lbl_precio_producto.text # Item total: $29.99
importe_valor = val_importe.replace("Item total: $","")  # elimino todo lo que sobra del importe
importe_valor = float(importe_valor) # convierto en numero 
importe_tax = importe_valor *8 /100 # obtengo el 8% del impuesto tax
importe_total = importe_valor + importe_tax


#print(importe_valor)
#print(importe_tax)
#print(importe_total)

#lbl_tax = driver.find_element(By.XPATH,'//*[@id="checkout_summary_container"]/div/div[2]/div[7]/text()[2]')
#print(lbl_tax.value)
############# Abrir el menú
time.sleep(4)
btn_menu = driver.find_element(By.ID,'react-burger-menu-btn')
btn_menu.click()

time.sleep(4)

btn_logout = driver.find_element(By.ID,'logout_sidebar_link')
btn_logout.click()
time.sleep(4)
driver.quit() # cierra el navegador 

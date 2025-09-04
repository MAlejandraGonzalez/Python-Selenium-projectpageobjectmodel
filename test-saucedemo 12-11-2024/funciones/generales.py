import time
#reemplaza al click
def mi_click(elemento):
    elemento.click()

#reemplaza el send.keys
def escribir(selector,dato_a_escribir):
    selector.send_keys(dato_a_escribir)
    #time.sleep(1)

#reemplaza al sleep de python
def espera(segundos):
    time.sleep(segundos)

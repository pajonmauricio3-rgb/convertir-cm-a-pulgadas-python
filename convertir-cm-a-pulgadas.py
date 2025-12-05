# Paso 1: Pedir al usuario las medidas de la pieza del mueble en cms.
medida_en_cms = float(input("Por favor, ingrese las medidas de la pieza en cms: "))

# Paso 2: Convertir la medida de cms a pulgadas.
medidas_en_pulgadas = medida_en_cms / 2.54

# Paso 3: Mostrar el mensaje de las medidas de las piezas en pulgadas.
print("Las medidas de las piezas en pulgadas son: ", medidas_en_pulgadas)
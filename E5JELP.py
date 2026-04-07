# Jonathan Emanuel López Pernillo
# Calculo del salario mensual con descuentos
# Ejercicio 5

# datos
salario_diario = 500
dias_trabajados = 22

# Calcuylo del salario bruto
salario_bruto = salario_diario * dias_trabajados

# Descuentos
descuento_seguro = salario_bruto * 0.10
descuneto_ahorro = salario_bruto * 0.05

# Salario neto
salario_neto = salario_bruto - (descuento_seguro + descuneto_ahorro)

# muestra los datos en la terminal
print("Salario bruto: ", salario_bruto)
print("Decuento por seguro: ", descuento_seguro)
print("Decuento por ahorro: ", descuneto_ahorro)
print("Salario neto: ", salario_neto)
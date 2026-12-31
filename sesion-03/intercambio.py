a = 5
b = 9

temporal = a   # guardo el 5 en el vaso vacío
a = b          # a ya puede recibir el 9
b = temporal   # b recibe el 5 que había guardado

print('a:', a, 'b:', b)
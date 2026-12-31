anio = 2063

miles    = anio // 1000
centenas = (anio // 100) % 10
decenas  = (anio // 10) % 10
unidades = anio % 10

print(miles, centenas, decenas, unidades)
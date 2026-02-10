valores = [104, 111, 108, 97, 32, 109, 117, 110, 100, 111]

resultado = ""
indice = 0

while indice < len(valores):
    resultado = resultado + chr(valores[indice])
    indice += 1

print(resultado)
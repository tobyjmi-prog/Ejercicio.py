# Parámetros formales:
# temperaturas, umbral

def temperatura_media_alta(temperaturas, umbral):

    suma = 0

    for temp in temperaturas:
        suma = suma + temp

    promedio = suma / len(temperaturas)

    if promedio > umbral:
        return True
    else:
        return False


# Parámetros actuales:
# [18, 22, 25, 20, 21], 20

# Invocación:
resultado = temperatura_media_alta([18, 22, 25, 20, 21], 20)

print(resultado)

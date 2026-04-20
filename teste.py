frase = input('Escreva seu nome completo')
quantidade = len(frase.replace(" ", ""))
letras = frase.split()
x1 = letras[0]
print('Maisucúla', frase.upper())
print('Minúscula', frase.lower())
print('têm {} letras'.format(quantidade))
print('Seu primeiro nome é:', letras[0] )



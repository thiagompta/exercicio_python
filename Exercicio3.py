def contadordecvagais(texto):
    vogal = "aeiouáéíóúàèìòùãõâêîôû"
    numdevogal = 0
    for letras in texto.lower():
        if letras in vogal:
            numdevogal +=1
    return numdevogal

texto = input("Digite um texto: ")
print(f"O numero de vogais é {contadordecvagais(texto)}")

def contadordepalavras(texto):
    lista = []
    for palavra in texto:
        if len(palavra.strip(".,!?"))>10:
            lista.append(palavra)
    if not lista :
        print("Nenhuma palavra longa foi encontrada no texto.")
    return lista
    
texto = input("Digite um texto: \n").split()
resultado = contadordepalavras(texto)
if resultado:
    print(f"Palavras longas encontradas: {resultado}")

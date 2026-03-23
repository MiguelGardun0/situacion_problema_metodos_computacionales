import re #libreria que identifica patrones en cadenas de texto 

def tipo_tokens (token):
    #comentarios 
    if token.startswith("//"):
        return "Comentario"
    
    #operadores
    operadores = {
        "=": "Asignación",
        "+": "Suma",
        "-": "Resta",
        "*": "Multiplicación",
        "/": "División",
        "^": "Potencia",
        "(": "Paréntesis que abre",
        ")": "Paréntesis que cierra"
    } 

    if token in operadores:
        return operadores[token]
    
    #flotantes(reales o con exponenciales)
    if re.fullmatch(r'[+-]?(\d+\.\d*|\.\d+)([eE][+-]?\d+)?', token): #expresion regular para ver los numeros flotantes
        return "Flotante"
    
    #enteros
    if re.fullmatch(r'[+-]?\d+', token):
        return "Entero"
    
    
    #identificadores
    if re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_]*', token): #lo mismo de arriba pero para los identificadores
        return "Identificador"
    
    return "Desconocido"



def tokenizar(linea): 
    #expresion regular para dividir la linea en tokens, considerando operadores, paréntesis y comentarios
    tokens = re.findall(r'//.*|[a-zA-Z][a-zA-Z0-9_]*|[+-]?\d+\.\d*|[+-]?\.\d+|[+-]?\d+|[=+\-*/^()]', linea)

    #devuelve tupla, y recorremos una por una para identificar su tipo con la funcion tipo_tokens
    resultados = []
    for token in tokens:
      if token:
       resultados.append((token, tipo_tokens(token)))
    return resultados
            

def lexerAritmetico():
    with open("test.txt", 'r') as f:
        for linea in f:
            tokens = tokenizar(linea)
            for token, tipo in tokens:
                print(token, "->", tipo)



if __name__ == "__main__":
    lexerAritmetico()



    


 




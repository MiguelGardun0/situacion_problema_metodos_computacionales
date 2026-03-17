
import re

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
    
    #enteros
    if re.fullmatch(r'[+-]?\d+', token):
        return "Entero"
    
    #flotantes(reales o con exponenciales)
    if re.fullmatch(r'[+-]?(\d+\.\d*|\.\d+)([eE][+-]?\d+)?', token):
        return "Flotante"
    
    #identificadores
    if re.fullmatch(r'[a-zA-Z][a-zA-Z0-9_]*', token):
        return "Identificador"
    
    return "Desconocido"





    


 




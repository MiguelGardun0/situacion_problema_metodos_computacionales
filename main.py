def lexerAritmetico(archivo):
    """
    Miguel Angel Garduño Manrique A01668481
    Atl Andrés Torres A01668629
    Max Dirmau Pozos 
    Analizador léxico basado en un AFD.
    Lee un archivo de texto y tokeniza su contenido
    """
    
    # Clases de Caracteres
    def obtener_clase(c):
        if c == '\n': return 'NL'
        if c.isspace(): return 'WS'
        if c in 'eE': return 'E'
        if c.isalpha(): return 'LET'
        if c.isdigit(): return 'DIG'
        if c == '_': return 'US'
        if c == '.': return 'DOT'
        if c in '+-': return 'SIGN'
        if c in '=*^': return 'OP'
        if c == '/': return 'SLASH'
        if c == '(': return 'LPAR'
        if c == ')': return 'RPAR'
        return 'OTHER'

    # Tabla de Transiciones
    # Mapea (estado_actual, clase_caracter) -> siguiente_estado
    transiciones = {
        #q0 (Initial Statel)
        ('q0', 'LET'): 'q_var', ('q0', 'E'): 'q_var',
        ('q0', 'DIG'): 'q_int',
        ('q0', 'DOT'): 'q_dot_start',
        ('q0', 'SIGN'): 'q_op', ('q0', 'OP'): 'q_op',
        ('q0', 'SLASH'): 'q_slash',
        ('q0', 'LPAR'): 'q_lparen', ('q0', 'RPAR'): 'q_rparen',
        ('q0', 'WS'): 'q_ws', ('q0', 'NL'): 'q_ws',

        # q_variables
        ('q_var', 'LET'): 'q_var', ('q_var', 'E'): 'q_var',
        ('q_var', 'DIG'): 'q_var', ('q_var', 'US'): 'q_var',

        # q_integers
        ('q_int', 'DIG'): 'q_int',
        ('q_int', 'DOT'): 'q_real',
        ('q_int', 'E'): 'q_exp',

        # q_reales (Flotantes)
        ('q_dot_start', 'DIG'): 'q_real', # Empezó con punto
        ('q_real', 'DIG'): 'q_real',
        ('q_real', 'E'): 'q_exp',

        # q_exponential (Notación Científica)
        ('q_exp', 'DIG'): 'q_exp_val',
        ('q_exp', 'SIGN'): 'q_exp_sign',
        ('q_exp_sign', 'DIG'): 'q_exp_val',
        ('q_exp_val', 'DIG'): 'q_exp_val',

        # q_slash
        ('q_slash', 'SLASH'): 'q_comm',
        
        # q_commentary
        ('q_comm', 'LET'): 'q_comm', ('q_comm', 'E'): 'q_comm',
        ('q_comm', 'DIG'): 'q_comm', ('q_comm', 'US'): 'q_comm',
        ('q_comm', 'DOT'): 'q_comm', ('q_comm', 'SIGN'): 'q_comm',
        ('q_comm', 'OP'): 'q_comm', ('q_comm', 'SLASH'): 'q_comm',
        ('q_comm', 'LPAR'): 'q_comm', ('q_comm', 'RPAR'): 'q_comm',
        ('q_comm', 'WS'): 'q_comm', ('q_comm', 'OTHER'): 'q_comm',
        # El salto de línea termina el comentario
        ('q_comm', 'NL'): 'q0' 
    }

    #Clasificación de Estados de Aceptación
    estados_aceptacion = {
        'q_var': 'Variable',
        'q_int': 'Entero',
        'q_real': 'Real',
        'q_exp_val': 'Real (Notación Científica)',
        'q_op': 'Operador',
        'q_slash': 'Operador', 
        'q_lparen': 'Símbolo Especial',
        'q_rparen': 'Símbolo Especial',
        'q_ws': 'Espacio',
        'q_comm': 'Comentario'
    }

    # Lectura de Archivo y Bucle Principal
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            contenido = f.read()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo {archivo}")
        return

    # forzamos el vaciado (flush) del último token añadiendo un espacio final 

    contenido += ' ' 
    
    i = 0
    estado_actual = 'q0'
    lexema_actual = ""
    tokens_encontrados = []

    while i < len(contenido):
        c = contenido[i]
        clase = obtener_clase(c)
        siguiente_estado = transiciones.get((estado_actual, clase))

        if siguiente_estado is not None:
            # Transicion valida
            estado_actual = siguiente_estado
            lexema_actual += c
            i += 1
        else:
            # Transicioon invalida:  verificamos si estamos en estado de aceptación.
            if estado_actual in estados_aceptacion:
                tipo_token = estados_aceptacion[estado_actual]
                
                # Ignoramos los espacios en blanco para la salida final
                if tipo_token != 'Espacio':
                    tokens_encontrados.append((lexema_actual.strip(), tipo_token))
                
                # Reiniciamos
                estado_actual = 'q0'
                lexema_actual = ""
            else:
                # Estado de Error Léxico 
                lexema_actual += c
                tokens_encontrados.append((lexema_actual.strip(), "Error Léxico"))
                estado_actual = 'q0'
                lexema_actual = ""
                i += 1

    # Print de Resultados
    print(f"{'Token':<25} | {'Tipo'}")
    print("-" * 50)
    for token, tipo in tokens_encontrados:
        if token: 
            print(f"{token:<25} | {tipo}")

if __name__ == "__main__":
    lexerAritmetico("expresiones.txt")

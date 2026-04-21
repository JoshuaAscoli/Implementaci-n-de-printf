#JOSHUA ASCOLI 1515522
# NODO BASE DEL AST
class NodoAST:
    def mostrar(self, nivel=0):
        print(" " * nivel + self.__class__.__name__)



# PRINT
class Print(NodoAST):
    contador = 0

    def __init__(self, expresion):
        self.expresion = expresion
        self.id = Print.contador
        Print.contador += 1

    def mostrar(self, nivel=0):
        print(" " * nivel + "Print -> " + str(self.expresion))

    def traducir(self):
        etiqueta = f"msg{self.id}"
        data = f'{etiqueta} db "{self.expresion}", 0\n'
        text = f"""
    push {etiqueta}
    call printf
    add esp, 4
"""
        return data, text

# PRINTLN
class Println(NodoAST):
    contador = 0

    def __init__(self, expresion):
        self.expresion = expresion
        self.id = Println.contador
        Println.contador += 1

    def mostrar(self, nivel=0):
        print(" " * nivel + "Println -> " + str(self.expresion))

    def traducir(self):
        etiqueta = f"msgln{self.id}"
        data = f'{etiqueta} db "{self.expresion}", 10, 0\n'
        text = f"""
    push {etiqueta}
    call printf
    add esp, 4
"""
        return data, text


# IF - ELSE (solo recorre los bloques)
class If(NodoAST):
    def __init__(self, condicion, bloque_if, bloque_else=None):
        self.condicion = condicion
        self.bloque_if = bloque_if
        self.bloque_else = bloque_else

    def mostrar(self, nivel=0):
        print(" " * nivel + "If")
        print(" " * (nivel+2) + "Condición -> " + str(self.condicion))

        print(" " * (nivel+2) + "Bloque IF:")
        for instruccion in self.bloque_if:
            instruccion.mostrar(nivel+4)

        if self.bloque_else:
            print(" " * (nivel+2) + "Bloque ELSE:")
            for instruccion in self.bloque_else:
                instruccion.mostrar(nivel+4)

    def traducir(self):
        data = ""
        text = ""
        for instr in self.bloque_if:
            d, t = instr.traducir()
            data += d
            text += t
        if self.bloque_else:
            for instr in self.bloque_else:
                d, t = instr.traducir()
                data += d
                text += t
        return data, text


# WHILE (solo recorre)
class While(NodoAST):
    def __init__(self, condicion, cuerpo):
        self.condicion = condicion
        self.cuerpo = cuerpo

    def mostrar(self, nivel=0):
        print(" " * nivel + "While")
        print(" " * (nivel+2) + "Condición -> " + str(self.condicion))

        print(" " * (nivel+2) + "Cuerpo:")
        for instruccion in self.cuerpo:
            instruccion.mostrar(nivel+4)

    def traducir(self):
        data = ""
        text = ""
        for instr in self.cuerpo:
            d, t = instr.traducir()
            data += d
            text += t
        return data, text


# FOR (solo recorre)
class For(NodoAST):
    def __init__(self, variable, inicio, fin, cuerpo):
        self.variable = variable
        self.inicio = inicio
        self.fin = fin
        self.cuerpo = cuerpo

    def mostrar(self, nivel=0):
        print(" " * nivel + "For")
        print(" " * (nivel+2) + f"Variable -> {self.variable}")
        print(" " * (nivel+2) + f"Inicio -> {self.inicio}")
        print(" " * (nivel+2) + f"Fin -> {self.fin}")

        print(" " * (nivel+2) + "Cuerpo:")
        for instruccion in self.cuerpo:
            instruccion.mostrar(nivel+4)

    def traducir(self):
        data = ""
        text = ""
        for instr in self.cuerpo:
            d, t = instr.traducir()
            data += d
            text += t
        return data, text


# PROGRAMA DE EJEMPLO
programa = [

    Print("Hola mundo"),

    If(
        "x > 5",
        [Print("x es mayor que 5")],
        [Print("x es menor o igual a 5")]
    ),

    While(
        "x < 10",
        [Print("valor de x")]
    ),

    For(
        "i",
        0,
        5,
        [Println("i")]
    )
]


# MOSTRAR AST
print("ÁRBOL DE SINTAXIS ABSTRACTA\n")

for instruccion in programa:
    instruccion.mostrar()


# GENERAR ENSAMBLADOR
data_section = "section .data\n"
text_section = """
section .text
extern printf
global main

main:
"""

for instruccion in programa:
    if hasattr(instruccion, "traducir"):
        data, text = instruccion.traducir()
        data_section += data
        text_section += text

text_section += "\n    ret\n"

print("\n===== CÓDIGO ENSAMBLADOR =====\n")
print(data_section)
print(text_section)
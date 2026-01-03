import tkinter as tk

class CalculadoraGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora simple")

        # Texto que aparece en pantalla
        self.texto = tk.StringVar(value="")
        self.total = 0 
        self.operacion = None
        

        # Pantalla
        self.pantalla = tk.Entry(root, textvariable=self.texto, font=("Arial", 18))
        self.pantalla.grid(row=0, column=0, columnspan=3, padx=10, pady=10)


        # Botones
        numeros = [
        ("7", 1, 0), ("8", 1, 1), ("9", 1, 2),
        ("4", 2, 0), ("5", 2, 1), ("6", 2, 2),
        ("1", 3, 0), ("2", 3, 1), ("3", 3, 2),
        ("0", 4, 1),]

        borrar = [
        ("C", 4, 0)
        ]

        operadores = [
            ("➗", 1, 3), ("✖️", 2, 3), ("➖", 3, 3), ("➕", 4, 3)
        ]

        igual = [
            ("🟰", 4, 2)
        ]

        for n, fila, col in numeros:
            boton = tk.Button(
                self.root,
                text=n,
                width=5,
                height=2,
                command=lambda x=n: self.agregar(x)
        )
            boton.grid(row=fila, column=col, padx=5, pady=5)
        
       
        for texto, fila, col in borrar:
            boton_c = tk.Button(
                self.root,
                text=texto,
                width=5,
                height=2,
                command=self.borrar
            )
            boton_c.grid(row=fila, column=col, padx=5, pady=5)
        
        for op, fila, col in operadores:
            boton_op = tk.Button(
                self.root,
                text=op,
                width=5,
                height=2,
                command=lambda x=op: self.operar(x)
                
            )
            boton_op.grid(row=fila, column=col, padx=5, pady=5)

        for t, fila, col in igual:
            boton_igual = tk.Button(
                self.root,
                text=t,
                width=5,
                height=2,
                command=self.igual
            )
            boton_igual.grid(row=fila, column=col, padx=5, pady=5)

        #cuando haces clic llama a self.agregar ("1")
    def agregar(self, numero):
        actual = self.texto.get()
        self.texto.set(actual + numero)

    def borrar(self):
        self.texto.set("")

    def operar(self, op):
        valor_str = self.texto.get()
        valor = int(valor_str) if valor_str != "" else 0

        self.total = valor
        self.operacion = op
        self.texto.set("")

    def igual(self):
        valor_str = self.texto.get()
        b = int(valor_str) if valor_str != "" else 0
        a = self.total

        resultado = b

        if self.operacion == "➕":
            resultado = a + b
        elif self.operacion == "➖":
            resultado = a - b
        elif self.operacion == "✖️":
            resultado = a * b
        elif self.operacion == "➗":
            if b == 0:
                self.texto.set("Error")
                self.total = 0
                self.operacion = None
                return
            resultado = a / b

        self.texto.set(str(resultado))
        self.total = 0
        self.operacion = None


    # opcional: dejar listo para una nueva operación
        self.total = 0

root = tk.Tk()
CalculadoraGUI(root)
root.mainloop()

class zapato:
    def _int_(self, modelo = "", talla = 0, precio = 0):
        self.modelo = modelo
        self.talla = talla
        self.precio = precio

def _str_(self):
    return f"{self.modelo} - {self.talla} {s/precio}"

def _repr_(self):
    return f"{self.modelo} - {self.talla} {s/precio}"

def buscaZapato(lts, zapa) -> bool:
    for z in lst:
        if z.modelo == zapa.modelo and z.talla == zapa.talla and z.precio == zapa.precio:
            return  True
    return False 
       
lista = []
while True: 
    opc = int(input("1.-Agregar, 2-listar , 3-borrar talla, 9-salir "))
    if opc == 1: 

        modelo = int(input("Ingrese modelo: "))
        talla = int(input("Ingrese talla: "))
        precio = float(input("Ingresa precio: "))
        nuevo = zapato(modelo, talla, precio)

        if not buscaZapato(lista, nuevo):
            lista(nuevo)
            lista.append(zapato(modelo, talla, precio))
            lista(len(lista))
    elif opc == 2:
       # for w in lista :
            print(w)
    elif opc  == 3:
        pass
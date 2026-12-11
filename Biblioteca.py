# Lista de los libros disponibles
clientes = [# lista
    { #diccionario
        "documento" : 1020, #"clave": valor
        "nombre" : "Maria lopez",
        "descuento" : 10 # 10% por ser nuevo cliente 
    }
]

#funciones def
def registrarIngreso(listaClientes):
    print("Registro Nuevo Cliente ")
    documento = input("Ingrese el documento: ").strip()#strip elimina espacios en blanco
    nombre = input("Ingrese el nombre del cliente: ").strip()
    
    if documento =="" or nombre == "":
        print("Error: debes llenar los campos documento y nombre ")
        return
    
    #revisar si esta o no registrado
    for clientes in listaClientes:
        if clientes["documento"] == documento:
            print("Ese cliente ya existe ({clientes['nombre']}) y tiene {clientes['descuento']}% de descuento")
            return
    
    nuevoCliente = {
        "documento" : 1030, 
        "nombre" : "Ana Garcia",
        "descuento" : 10 
    }
    listaClientes.append(nuevoCliente)# mete el diccionario nuevo a la lista 
    print("Bienvenida {nombre}! se guardo un 10% de descuento")
    
#venta registro
def registrarVenta(listaClientes):
    print("Registrar venta")
    documento = input("Ingresa el documento del cliente: ").strip()
    for clientes in listaClientes:
        if clientes['documento'] == documento:
            entrada = input("Ingresa el valor de la compra (sin puntos ni comas): ").strip()
            if not entrada.isdigit():#isdigit valida el valor 
                print("Error: Ingresa un valor sin puntos ni comas")
                return
            valorCompra = int(entrada)# casteo
            porcentaje = clientes["descuento"]
            ahorro = valorCompra * porcentaje /100
            totalPagar = valorCompra - ahorro
            
            print("Cliente: {clientes['nombre']}")
            print("Valor original: ${valorCompra}")
            print("Descuento de bienvenida ({porcentaje}%): -{ahorro}")
            print("Total a pagar: ${totalPagar}")
            return
        print("Cliente no encontrado, registrarlo en 'Registrar Ingreso' ")
        
#Visualizar clientes 
def verClientes(listaClientes):
    if len(listaClientes) == 0: #len da la cantidad de elementos
        print("Todavia no hay clientes registrados")
        return
    print("Clientes y descuentos")
    for clientes in listaClientes:
        print(
            f"inf: {clientes["documento"]} {clientes["nombre"]}" 
            f"descuento: {clientes["documento"]}%"
        )

        
        

            
            
                

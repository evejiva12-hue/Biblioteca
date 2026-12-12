# Lista de los libros disponibles
clientes = [# lista
    { #diccionario
        "documento" : 1020, #"clave": valor
        "nombre" : "Maria lopez",
        "descuento" : 10 # 10% por ser nuevo cliente 
    },
    { 
        "documento" : 1030, #"clave": valor
        "nombre" : "Camila Ruiz",
        "descuento" : 10 
    },
    { 
        "documento" : 1040, #"clave": valor
        "nombre" : "Luisa Quintero",
        "descuento" : 10 
    }
]

#funciones def
def registrarIngreso(listaClientes):
    print("\n Registro Nuevo Cliente ")
    documento = int(input("Ingrese el documento: ").strip())#strip elimina espacios en blanco
    nombre = input("Ingrese el nombre del cliente: ").strip()
    
    if documento =="" or nombre == "":
        print("Error: debes llenar los campos documento y nombre ")
        return
    
    #revisar si esta o no registrado
    for cliente in listaClientes:
        if int(cliente["documento"])== documento:
            print(f"Ese cliente ya existe ({cliente['nombre']}) y tiene {cliente['descuento']}% de descuento")
            return
    
    nuevoCliente = {
        "documento" : 1030, 
        "nombre" : "Ana Garcia",
        "descuento" : 10 
    }
    listaClientes.append(nuevoCliente)# mete el diccionario nuevo a la lista 
    print(f"Bienvenida {nombre} se guardo un 10% de descuento")
    
#venta registro
def registrarVenta(listaClientes):
    print("\nRegistrar venta")
    documento = int(input("Ingresa el documento del cliente: ").strip())
    for cliente in listaClientes:
        if cliente['documento'] == documento:
            entrada = input("Ingresa el valor de la compra (sin puntos ni comas): ").strip()
            if not entrada.isdigit():#isdigit valida el valor 
                print("Error: Ingresa un valor sin puntos ni comas")
                return
            valorCompra = int(entrada)# casteo
            porcentaje = cliente["descuento"]
            ahorro = valorCompra * porcentaje /100
            totalPagar = valorCompra - ahorro
            
            print(f"\nCliente: {cliente['nombre']}")
            print(f"Valor original: ${valorCompra}")
            print(f"Descuento de bienvenida: ({porcentaje}%): -${ahorro}")
            print(f"Total a pagar: ${totalPagar}")
            return
    print("Cliente no encontrado, registrarlo en 'Registrar Ingreso' ")
        
#Visualizar clientes 
def verClientes(listaClientes):
    if len(listaClientes) == 0: #len da la cantidad de elementos
        print("\n Todavia no hay clientes registrados")
        return
    print("\n Clientes y descuentos")
    for clientes in listaClientes:
        print(
            f"Documento: {clientes["documento"]} | Nombre: {clientes["nombre"]}" 
            f" | Descuento: {clientes["descuento"]}%"
        )

#Menu con el while
def main():#no tiene parametros ya tiene acceso a la lista 
    while True:#se ejecuta siempre y cuando sea true 
        print("\n Sistema ventas y descuentos ")
        print(" 1. Registrar ingreso ")
        print(" 2. Registrar venta ")
        print(" 3. Ver clientes y descuentos ")
        print(" 4. Salir ")
        
        opcion = input("Seleccione una opcion: ").strip()#devuelve str
        
        if opcion == "1":#por eso aca es escrito como str tambien 
            registrarIngreso(clientes)
        elif opcion == "2":
            registrarVenta(clientes)
        elif opcion == "3":
            verClientes(clientes)
        elif opcion == "4":
            print("Saliendo del sistema")
            break
        else:
            print("Opcion no valida, elige entre 1 y 4")
            
main() #python lee de arriba hacia abajo entonces guarda las funciones primero y cuando llega a aca se ejecuta el menu
        
        
        
        
        
        
        

            
            
                

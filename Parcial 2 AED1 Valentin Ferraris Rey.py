#Menú:
#   1. Ver menu e ingredientes (ordenados por precio del trago)
#   2. Agregar trago a la orden
#   3. Mostrar orden actual
#   4. Pagar y Salir
#   5. Cancelar Orden y reiniciar sistema

#Diccionario de tragos con sus precios e ingredientes
tragos={"gin tonic":{"precio":10,'ingredientes':['gin','agua tonica','limon']},
        "cuba libre":{"precio":12,'ingredientes':['ron','coca cola','limon']},
        "margarita":{"precio":15,'ingredientes':['tequila','triple sec','jugo de limon']},
        "paloma":{"precio":14,'ingredientes':('tequila','jugo de lima','gaseosa de pomelo')},
        "Tom Collins":{"precio":12,'ingredientes':['gin','jugo de limon','almibar','soda']}
        }

#inicializo variables para la orden y el total a pagar2
tragosPedidos=[]
totalPagar=0

#Funcion que ordena los tragos por precio de menor a mayor (solo porque así lo pedía la consigna)
# e imprime el menu y los ingredientes de cada trago
def mostrarMenu():
    print('Has elegido la opcion 1: Ver menu e ingredientes (ordenados por precio del trago)')
    print("\n------ << Menu e ingredientes >> ------")
    print("--------------------------------------------------")
    #Lista auxiliar para ordenar los tragos por precio, creandose una lista de listas [Precio, NombreTrago]
    tragosOrdenados=[]
    for trago in tragos:
        precio = tragos[trago]["precio"]
        tragosOrdenados.append([precio, trago])
    #Ordenamiento de la lista auxiliar por precio
    totalTragos = len(tragosOrdenados)
    for i in range(totalTragos - 1):
        for j in range(totalTragos - 1 - i):
            if tragosOrdenados[j][0] > tragosOrdenados[j + 1][0]:
                aux = tragosOrdenados[j]
                tragosOrdenados[j] = tragosOrdenados[j + 1]
                tragosOrdenados[j + 1] = aux
    #Impresion del menu ordenado de menor a mayor por precio, y trayendo los ingredientes de cada trago 
    # desde el diccionario principal usando el nombre del trago.
    for trago in tragosOrdenados:
        print(trago[1], "- u$d", trago[0])  
        print("\tIngredientes:")
        for ingrediente in tragos[trago[1]]["ingredientes"]:
            print("\t\t-", ingrediente)
    print("--------------------------------------------------")
    
# Funcion que agrega un trago elegido a la orden y actualiza el total a pagar. Primero me daba un error
#  porque no habia declarado la variable totalPagar dentro de la funcion y no sabía en como podía hacer que el
#  acumulador sea usable tanto dentro como fuera de la función así que busqué en google que podría estar 
#  ocurriendo y como solucionarlo y aprendi el uso de "global".
def agregarTrago():
        print('Has elegido la opcion 2: Agregar trago a la orden')
        print("\n--------------------------------------------------\n")
        print('Ingrese el numero de trago que desea agregar a la orden:')
        print('\t\t1. Gin Tonic')
        print('\t\t2. Cuba Libre')
        print('\t\t3. Margarita')
        print('\t\t4. Paloma')
        print('\t\t5. Tom Collins')
        tragoElegido=int(input())
        global totalPagar
        if tragoElegido==1:
            tragosPedidos.append("gin tonic")
            totalPagar=totalPagar+tragos["gin tonic"]["precio"]
            print("Gin Tonic agregado a la orden")
        elif tragoElegido==2:
            tragosPedidos.append("cuba libre")
            totalPagar=totalPagar+tragos["cuba libre"]["precio"]
            print("Cuba Libre agregado a la orden")
        elif tragoElegido==3:
            tragosPedidos.append("margarita")
            totalPagar=totalPagar+tragos["margarita"]["precio"]
            print("Margarita agregado a la orden")
        elif tragoElegido==4:
            tragosPedidos.append("paloma")
            totalPagar=totalPagar+tragos["paloma"]["precio"]
            print("Paloma agregado a la orden")
        elif tragoElegido==5:
            tragosPedidos.append("Tom Collins")
            totalPagar=totalPagar+tragos["Tom Collins"]["precio"]
            print("Tom Collins agregado a la orden")
        else:
            print("Opcion invalida")
        
        
        

#Funcion que muestra la orden acumulada actual (tipo carrito de compras) y el total a pagar
def mostrarOrden():
        print('Has elegido la opcion 3: Mostrar orden actual')
        print("\n------ << Orden Actual >> ------")
        print("--------------------------------------------------")
        for trago in tragosPedidos:
            print(trago, " - u$d", tragos[trago]['precio'])
        print("Total a pagar: u$d", totalPagar)

#Funcion que informa el total a pagar, pide el numero de tarjeta, comprueba que sea valido y sale del sistema.
def pagarYSalir():
        print('Has elegido la opcion 4: Pagar y Salir')
        print("El total a pagar es: u$d", totalPagar)
        while True:
            print("--------------------------------------------------")
            tarjeta= input("Ingrese su numero de tarjeta para pagar(16 digitos): ")
            if len(tarjeta)==16:
               print("--------------------------------------------------")
               print("Gracias por su orden, su pedido llegara pronto a su mesa!")
               print("--------------------------------------------------")
               break
            else:
                print("--------------------------------------------------")
                print("Numero de tarjeta invalido, intente nuevamente")
                print("--------------------------------------------------")

def cancelarOrden():
        print('Has elegido la opcion 5: Cancelar Orden')
        global tragosPedidos
        tragosPedidos=[]
        global totalPagar
        totalPagar=0
        print("--------------------------------------------------")
        print("Orden cancelada exitosamente, no hay items en la orden, puede volver a agregar tragos si lo desea.")
        print("--------------------------------------------------")
#---------------------------------------------------------------------------------------------------------------------------------
#Bucle principal del sistema de bar, mientras no se elija la opcion de salir,
#se seguira mostrando el menu luego de elegir y accionar una opcion.
while True:
    print("\n\n Bienvenido al sistema de pedidos del bar ¿Que desea hacer?")
    print("--------------------------------------------------\n")
    print("\t\t1. Ver menu e ingredientes (ordenados por precio del trago)")
    print("\t\t2. Agregar trago a la orden")
    print("\t\t3. Mostrar orden actual")
    print("\t\t4. Pagar y Salir ")
    print("\t\t5. Cancelar Orden y reiniciar sistema")
    print("\n--------------------------------------------------\n")

    opcion = input("Seleccione una opción: ")
    if opcion == "1":
                mostrarMenu()
    elif opcion == "2":
                agregarTrago()
    elif opcion == "3":
                mostrarOrden()
    elif opcion == "4":
                pagarYSalir()
                break
    elif opcion == "5":
                cancelarOrden()
    else:
                print("OPCIÓN INVÁLIDA")
                print("Reintente\n\n")
#Crear un programa que permita agregar contactos. Guardarlos en un archivo. Leerlos al iniciar. Mostrarlos.

"""
Errores: dic_contacto["telefono"] = int(input("Ingrese el telefono del contacto: "))EL TELEFONO NO PUEDE SER INT. EN ALGUNOS CASOS, PUEDE VENIR CON "+4345" Y EL INT PERJUDICARIA
        archivo = open("contactos.txt", "w") ESTO CAUSA QUE EL ARCHIVO SE BORRE Y CREE DE NUEVO CADA VEZ QUE EL PROGRAMA INICIA. LO MEJOR ES LA SIGUIENTE: 

"""
"""
strip() elimina los caracteres innecesarios . split() busca el primer separador para separar las cadenas de string, por asi decirlo criollamente. 
"""

def validar_contacto(nombre, lista):
    encontrado = False
    nombre_minuscula = nombre.lower()
    for nombre_a_buscar in lista: 
        aux = nombre_a_buscar["nombre"].lower()
        if aux == nombre_minuscula: 
            encontrado = True
    return encontrado

def crear_contacto(nombre):
    dic_contacto = {}
    
    dic_contacto["nombre"] = nombre
    dic_contacto["telefono"] = input("Ingrese el telefono del contacto: ")
    dic_contacto["email"] = input("Ingrese el mail del contacto: ")
    return dic_contacto

def mostrar_contacto(lista):
    for aux in lista:
        print("Nombre: " , aux["nombre"])
        print("Telefono: " , aux["telefono"])
        print("Email: ", aux["email"])
        print("==================")

def buscar_contacto(lista):
    encontrado = False
    dic_aux = {}
    aux = input("Ingrese el contacto a buscar: ")
    aux2 = aux.lower() #evito la comparacion entre mayuscula y minuscula. Todo minuscula el lower
    for nombre in lista: 
        nombre_minuscula = nombre["nombre"].lower() #idem comentario anterior.
        if nombre_minuscula == aux2:
            encontrado = True
            dic_aux["nombre"] = nombre["nombre"]
            dic_aux["telefono"] = nombre["telefono"]
            dic_aux["email"] = nombre["email"]
    if encontrado:
        print(dic_aux)
    else: 
        print("Contacto inexistente.")

def leer_contacto_de_archivo():
    lista = []
    archivo = open("contactos.txt","r")
    for dato in archivo:
        partes = dato.strip().split(",")
        contacto = {"nombre":partes[0], "telefono":partes[1],"email":partes[2]}
        lista.append(contacto)
    archivo.close()
    return lista

def menu():
    print("1 - Agregar contacto.")
    print("2 - Mostrar contactos.")
    print("3 - Buscar contacto.")
    print("4 - Salir.")

#guardo todos los datos del archivo en una lista. Esta lista se manipula.
lista_contacto = leer_contacto_de_archivo()
print("Archivo leido con exito.")

while True:
    contacto = {}
    menu()
    opcion = int(input("Ingrese una opcion: "))
    if opcion == 1:
        nombre = input("Ingrese el nombre del contacto: ")
        repetido = validar_contacto(nombre,lista_contacto)
        if repetido:
            print("El nombre esta ya en la lista. Por favor, ingrese otro o agreguele un apellido. ")
        else: 
            contacto = crear_contacto(nombre)            
            print("Contacto creado con exito.")
            lista_contacto.append(contacto)
    elif opcion == 2:
        mostrar_contacto(lista_contacto)
    elif opcion == 3:
        buscar_contacto(lista_contacto)
    elif opcion == 4:
        archivo = open("contactos.txt", "w")
        for datos in lista_contacto:
            archivo.write(f"{datos['nombre']},{datos['telefono']},{datos['email']}\n")
        archivo.close()
        break
    else:
        print("Opcion invalida. Por favor, intente nuevamente.")

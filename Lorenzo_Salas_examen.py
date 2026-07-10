#diccionario planes
planes = {
'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche'],
}

#diccionario inscripciones
inscripciones = {
'F001': [14990, 30],
'F002': [22990, 10],
'F003': [39990, 0],
'F004': [35990, 6],
'F005': [159990, 2],
'F006': [18990, 15],
}

#funciones

#leer opcion
def leer_opcion():
    while True:
        try:
            opcion = int (input("ingrese una opcion: "))
            if 1 <= opcion <= 6:
                return opcion
            else:
                print("Debe seleccionar una opcion valida")
        except ValueError:
            print("Debe ingresar un numero entero")

#1. buscar planes
#recorre la lista planes y identifica todos los planes de un tipo especifico(mensual, trimestral o anual)
def cupos_tipo(tipo):
    planes_match = []
    total_tipo = 0
    for codigo, plan in planes.items():
        #checkeamos si el tipo de plan es igual al pedido
        if tipo == plan[1]:
            planes_match.append(codigo)
        
    #agregamos el numero de cupos al total
    for codigo in planes_match:
        total_tipo += inscripciones[codigo][1]

    #imprimimos la cantidad de cupos
    print(f"El total de cupos disponibles es: {total_tipo}")

#2. busqueda de precios para planes
#recorre el diccionario inscripciones y construye una lista con los planes dentro del rango
def busqueda_precio(p_min, p_max):
    planes_validos = []
    for codigo, plan in inscripciones.items():
        #chequeamos si esta en el rango de precios
        if plan[0] >= p_min and plan[0] <= p_max:
            #chequeamos que tenga cupo distinto de cero
            if plan[1] != 0:
                nombre = planes.get(codigo, [''])[0]
                planes_validos.append (f"{nombre}--{codigo}")
    
    if not planes_validos:
        print("No hay planes en ese rango de precios.")
    else:
        planes_validos.sort()
        print("Los planes encontrados son:", planes_validos)

#3.actualizar precio del plan
#busca el codigo del plan y retorna True o False
def buscar_codigo(codigo):
    codigo = codigo.upper()
    if codigo in inscripciones:
        return True
    if codigo not in inscripciones:
        return False
    
#actualiza el precio del plan si el codigo existe
def actualizar_precio(codigo, nuevo_precio):
    codigo = codigo.upper()
    if buscar_codigo(codigo) == True:
        #actualizar el precio en el programa principal
        inscripciones[codigo][0] = nuevo_precio
        return True
    else:
        return False

#4. Agregar plan

#validaciones
#validar codigo
def validar_codigo(codigo):
    #chequea que el codigo no este vacio ni sea espacio en blanco
    if not codigo or codigo.strip() == "":
        return False
    #chequea que el codigo no este en los diccionarios
    return codigo.upper() not in [k.upper() for k in planes]

#validar nombre
def validar_nombre(nombre):
    #returna true si no es vacio y no tiene espacios en blanco
    return bool(nombre and nombre.strip())

#validar tipo
def validar_tipo(tipo):
    tipo = tipo.lower()
    if tipo == "mensual" or tipo == "trimestral" or tipo == "anual":
        return True
    else:
        return False

#validar duración
def validar_duración(duración):
    if type(duración) == int and duración > 0:
        return True
    else:
        return False

#validar acceso acceso_piscina
def validar_acceso_piscina(acceso_piscina):
    if acceso_piscina == "s":
        return True
    elif acceso_piscina == "n":
        return False
    return False

#validar si incluye incluye_clases
def validar_incluye_clases(incluye_clases):
    if incluye_clases == "s":
        return True
    elif incluye_clases == "n":
        return False
    return False

#validar horario
def validar_horario(horario):
    return bool(horario and horario.strip())

#validar que tenga precio
def validar_precio(precio):
    if type(precio) == int and precio > 0:
        return True
    else:
        return False

#validar que tenga cupos
def validar_cupos(cupos):
    if type(cupos) == int and cupos >= 0:
        return True
    else:
        return False

#Funcion que agrega el plan
def agregar_plan(codigo, nombre, tipo, duración, acceso_piscina, incluye_clases, horario, precio, cupos):
    if not validar_codigo(codigo):
        return False
    planes[codigo.upper()] = [nombre, tipo, duración, acceso_piscina, incluye_clases, horario]
    inscripciones[codigo.upper()] = [precio, cupos]
    return True

#5. Eliminar plan
#busca y elimina el plan con el codigo dado

def eliminar_plan(codigo):
    if buscar_codigo(codigo) == True:
        codigo = codigo.upper()
        actual = next((k for k in planes if k.upper() == codigo), None)
        if actual:
            del planes[actual]
            del inscripciones[actual]
        return True
    return False
    

termino = False
while termino == False:
    print("""========== MENÚ PRINCIPAL ==========
1. Cupos por tipo de plan
2. Búsqueda de planes por rango de precio
3. Actualizar precio de plan
4. Agregar plan
5. Eliminar plan
6. Salir
=====================================""")
    opcion = leer_opcion()

    if opcion == 1:
        tipo = input("selecciona el tipo de plan(mensual, trimestral o anual): ").lower()
        cupos_tipo(tipo)

    elif opcion == 2:
        print("has elegido la opcion 2")
        while True:
            try:
                p_min = int(input("ingrese el valor minimo para el plan: "))
                p_max = int(input("ingrese el valor maximo para el plan: "))
                if p_min >= 0 and p_max >= p_min:
                    busqueda_precio(p_min, p_max)
                    break
                else:
                    print("Valores invalidos")
                
            except ValueError:
                print("Debe ingresar valores enteros")

    elif opcion == 3:
        print("has elegido la opcion 3")

        while True:
            codigo = input("Ingrese el codigo del plan: ")
            try:
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
                if nuevo_precio > 0:
                    if actualizar_precio(codigo, nuevo_precio) == True:
                        print("Precio actualizado")
                    elif actualizar_precio(codigo, nuevo_precio) == False:
                        print("El codigo no existe")

                    if input("¿Desea actualizar otro precio (s/n)? ").lower() != "s":
                        break
            except ValueError:
                print("Debe ingresar un numero entero: ")            

    elif opcion == 4:
        print("Aqui ingresaras los datos del nuevo plan \n")

        codigo = input("ingresa el codigo: ")
        nombre = input("ingresa el nombre: ")
        tipo = input("ingresa el tipo de curso: ")
        try:
            duración = int(input("ingresa la duracion: "))
        except ValueError:
            print("La duración debe ser un número entero")
            continue
        
        acceso_piscina = input("tiene acceso a la piscina (s/n) ? ").lower()
        incluye_clases = input("incluye clases (s/n) ? ").lower()
        horario = input("ingresa el horario: ")
        
        try:
            precio = int(input("ingresa el precio: "))
            cupos = int(input("ingresa los cupos: "))
        except ValueError:
            print("Precio y cupos deben ser números enteros")
            continue

        if validar_codigo(codigo):
            if validar_nombre(nombre) and validar_tipo(tipo) and validar_duración(duración):
                if validar_acceso_piscina(acceso_piscina) is not None and validar_incluye_clases(incluye_clases) is not None:
                    if validar_horario(horario) and validar_precio(precio) and validar_cupos(cupos):
                        # Convertir s/n a booleano
                        acceso_piscina_bool = acceso_piscina == "s"
                        incluye_clases_bool = incluye_clases == "s"
                        
                        if agregar_plan(codigo, nombre, tipo, duración, acceso_piscina_bool, incluye_clases_bool, horario, precio, cupos):
                            print("Plan agregado")
                        else:
                            print("el plan ya existe")
                    else:
                        print("Datos invalidos")
                else:
                    print("Datos invalidos")
            else:
                print("Datos invalidos")
        else:
            print("El codigo es invalido o ya existe")

    elif opcion == 5:
        codigo_eliminar = input("ingresa el codigo del plan a eliminar: ")
        if eliminar_plan(codigo_eliminar):
            print("plan eliminado")
        else:
            print("El codigo no existe")

    elif opcion == 6:
        print("Programa finalizado")
        termino = True
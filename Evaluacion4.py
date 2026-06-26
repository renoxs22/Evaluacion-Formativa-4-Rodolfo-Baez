turistas = {
    "001": ["John Doe", "Estados Unidos", "12-01-2024"],
    "002": ["Emily Smith", "Estados Unidos", "23-03-2024"],
    "012": ["Julian Martinez", "Argentina", "19-09-2023"],
    "014": ["Agustin Morales", "Argentina", "28-03-2024"],
    "005": ["Carlos Garcia", "Mexico", "10-05-2024"],
    "006": ["Maria Lopez", "Mexico", "08-12-2023"],
    "007": ["Joao Silva", "Brasil", "20-06-2024"],
    "003": ["Michael Brown", "Estados Unidos", "05-07-2023"],
    "004": ["Jessica Davis", "Estados Unidos", "15-11-2024"],
    "008": ["Ana Santos", "Brasil", "03-10-2023"],
    "010": ["Martin Fernandez", "Argentina", "13-02-2023"],
    "011": ["Sofia Gomez", "Argentina", "07-04-2024"]
}

def turistas_por_pais(pais):
    lista_encontrados = []
    for clave in turistas:
        datos = turistas[clave]
        if datos[1].lower() == pais.lower():
            lista_encontrados.append(datos[0])
            
    if len(lista_encontrados) > 0:
        print(lista_encontrados)
    else:
        print("No hay turistas de ese pais.")

def turistas_por_mes(mes):
    total_turistas = len(turistas)
    if total_turistas == 0:
        return 0.0
        
    coincidencias = 0
    for clave in turistas:
        datos = turistas[clave]
        fecha = datos[2]
        partes_fecha = fecha.split("-") 
        mes_turista = int(partes_fecha[1])
        
        if mes_turista == mes:
            coincidencias = coincidencias + 1
            
    porcentaje = (coincidencias / total_turistas) * 100
    return round(porcentaje, 1)

def eliminar_turista():
    nombre_eliminar = input("Ingrese nombre del turista a eliminar: ")
    clave_encontrada = ""
    
    for clave in turistas:
        if turistas[clave][0].lower() == nombre_eliminar.lower():
            clave_encontrada = clave
            
    if clave_encontrada != "":
        del turistas[clave_encontrada]
        print("Turista eliminado con exito.")
    else:
        print("Turista no encontrado. No se pudo eliminar.")

opcion = 0

while opcion != 4:
    print("\nMENU PRINCIPAL")
    print("1.- Turistas por pais.")
    print("2.- Turista por mes.")
    print("3.- Eliminar turista.")
    print("4.- Salir.")
    
    try:
        opcion = int(input("Ingrese opción: "))
    except:
        opcion = 0 
        
    if opcion == 1:
        pais_buscar = input("Ingrese pais a buscar: ")
        turistas_por_pais(pais_buscar)
        
    elif opcion == 2:
        mes_valido = False
        mes_ingresado = 0
        
        while mes_valido == False:
            try:
                mes_ingresado = int(input("Ingrese mes a buscar: "))
                if mes_ingresado >= 1 and mes_ingresado <= 12:
                    mes_valido = True
                else:
                    print("Debe ingresar un valor entre 1 y 12. Inténtelo nuevamente.")
            except:
                print("Debe ingresar un valor entre 1 y 12. Inténtelo nuevamente.")
                
        resultado_porcentaje = turistas_por_mes(mes_ingresado)
        print(f"El número de turistas equivale al {resultado_porcentaje} % del total.")
        
    elif opcion == 3:
        eliminar_turista()
        
    elif opcion == 4:
        print("Programa terminado...")
        
    else:
        print("Debe ingresar una opción válida!!")
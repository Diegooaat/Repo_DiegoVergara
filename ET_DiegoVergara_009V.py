def leer_opcion():
    while True:
        try:
           opcion_ingresada = input("Escoja Su Opcion: ").strips()
           opcion_entera = int(opcion_ingresada)
           if 1<= opcion_entera <=6:
               return opcion_entera
           else:
               print("Seleccionar una opcion valida.")
        except ValueError:
            print("Seleccionar una opcion valida.") 

def copias_genero(libros_dict, prestamos_dict, genero_buscar):
    while True:
        try:
           opcion_ingresada = input("Escoja Su Opcion: ").strips()
           opcion_entera = int(opcion_ingresada)
           if 1<= opcion_entera <=6:
               return opcion_entera
           else:
               print("Seleccionar una opcion valida.")
        except ValueError:
            print("Seleccionar una opcion valida.")




dic1 = {'id' : [],'Titulo' : [], 'Estado' : [] , 'Prioridad':[]}

while True:
    print("1.Crear tarea")
    print("2.Ver tareas")
    print("3.Actualizar tarea")
    print("4.Eliminar tarea")
    print("5.Salir")
    try:
        opcion= int(input("Selecione una opcion: "))
    except ValueError:
        print("Ingresa una opcion valida")
        continue
    if opcion == 1:
        Titulo = input("Nombre de la tarea que deseas agregar: ")
        Prioridad= input("Indique el nivel de prioridad:(Alto,Medio,Bajo) ")
        dic1['id'].append(len(dic1['id'])+1)
        dic1['Titulo'].append(Titulo)
        dic1['Estado'].append('Pendiente')
        dic1['Prioridad'].append(Prioridad)
        print("Tarea agregada correctamente.")
    elif opcion== 2:
        buscar = input("Escribe el titulo que desea ver: ")
        if buscar in dic1['Titulo']:
            index = dic1['Titulo'].index(buscar)
            print("ID: ", dic1['id'][index])
            print("Titulo: ", dic1['Titulo'][index])
            print("Estado: ", dic1['Estado'][index])
            print("Prioridad: ", dic1['Prioridad'][index])
        else:
            print("No hay ningun titulo en la base de datos")
    elif opcion == 3:
        actualizar= input("Escoge el titulo que deseas actualizar: ")
        if actualizar in dic1['Titulo']:
            index2 = dic1['Titulo'].index(actualizar)
            opcion2 = input("Que deseas actualizar, el estado o la prioridad?(E/P): ")
            if opcion2 == "E":
                dic1['Estado'][index2] = "Completado"
                print("Cambio realizado con exito")
            elif opcion2 == "P":
                prioridad2= input("Escoge la nueva prioridad que tendrá:(Alto,Medio,Bajo) ")
                dic1['Prioridad'][index2] = prioridad2
                print("Cambio realizado con exito")
            else:
                print("No hay ningun titulo en la base de datos")
    elif opcion == 4:
        eliminar = input("Escribe el titulo que deseas eliminar: ")
        if eliminar in dic1['Titulo']:
            index3 = dic1['Titulo'].index(eliminar)
            del dic1['id'][index3]
            del dic1['Titulo'][index3]
            del dic1['Estado'][index3]
            del dic1['Prioridad'][index3]
            print("Titulo eliminado con exito")
        else:
            print("No hay ningun titulo en la base de datos")
    elif opcion == 5: 
        print("Finalizando programa...")
        break
    else:
        print("Ingresa una opcion valida")



    



        






    




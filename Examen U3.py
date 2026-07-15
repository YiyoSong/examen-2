tienda = []
historial_prestamos = []

def mostrar_menu():
    print("\n--- Punto de ventas ---")
    print("1. Registrar nueva herramienta: ")
    print("2. Registrar herramienta prestada")
    print("3. Visualizar inventario")
    print("4. Búsqueda en inventario")
    print("5. Herramienta devuelta (realizar pago)")
    print("6. Mostrar historial")
    print("7. Salir")

def ingreso_herramienta():
    print("\n--- Ingreso a inventario ---")
    herramienta = input("Ingrese nombre de herramienta: ")
    while not herramienta.strip():
        herramienta = input("Error: El espacio no puede quedar vacío. Ingrese nombre: ")
    cantidad = int(input("Ingrese cantidad en inventario: "))
    producto = {"herramienta": herramienta, "cantidad": cantidad}
    #Para agregar a una lista
    tienda.append(producto)
    print(f"¡{herramienta} ha sido registrado con éxito!")

def registro_prestamo():
    print("\n--- Registrar préstamo ---")
    cliente = input("Ingrese el nombre del cliente: ")
    herramienta_herr = input("Producto a préstamo: ").lower()
    for p in tienda:
        if herramienta_herr in p['herramienta'].lower():
            cantidad_prest = int(input(f"Cantidad a prestar: "))
            if cantidad_prest <= p['cantidad']:
                print("Registro exitoso")
            else:
               print("Error: Stock insuficiente.")
            return
    print("Producto no encontrado.")
    
def mostrar_inventario():
    print("\n--- Inventario ---")
    if not tienda:
        print("El inventario está vacío.")
    for p in tienda:
        print(f"Herramienta: {p['herramienta']} | Stock: {p['cantidad']}")

def busqueda_inventario():
    print("\n--- Búsqueda de Producto ---")
    herramienta_busqueda = input("Ingrese el nombre a buscar: ").lower()
    encontrado = False
    for p in tienda:
        if herramienta_busqueda in p['herramienta'].lower():
            print(f"Encontrado -> {p['herramienta']} | Stock: {p['cantidad']}")
            encontrado = True
    if not encontrado:
        print("Producto no encontrado.")

def calculos(dia, c=50):
    pago_total = c + (dia*c + 50)
    return pago_total

def validar_pago(dinero_entregado, total_venta):
    if dinero_entregado >= total_venta:
        return True
    return False

def cambio_devuelto(dinero_entregado, total_venta):
    cambio = dinero_entregado - total_venta
    return round(cambio, 2)

def calculo_pago():
    print("\n--- Cobrar ---")
    dia = int(input(f"Días transcurridos: "))
    res = calculos(dia)
    nombre_herr = input("Herramienta a prestada: ").lower()
    for p in tienda:
        if nombre_herr in p['herramienta'].lower():
            print("Pago total: $",res)
            #Validar pago
            dinero = float(input("Ingrese el monto entregado: $"))
            if validar_pago(dinero, res):
                cambio = cambio_devuelto(dinero, res)
                print(f"Pago aceptado. Su cambio es: ${cambio:.2f}")
                p['cantidad'] -= res
                historial_prestamos.append({"Herramienta": p['herramienta'], "cantidad": res, "total": res})
            else:
                print("Error. El dinero es insuficiente.")
        else:
            print("Error: Stock insuficiente.")
    return
    print("Producto no encontrado.")

def mostrar_historial():
     print("\n--- REGISTRO DE VENTAS ---")
     if not historial_prestamos:
          print("No hay préstamos registrados.")
          return   
     el_total = 0 
     print(f"{'Herramienta':<15} {'Cant.':<6} {'Total':<10} {'Cliente':<6}")
     print("-" * 35)
     for v in historial_prestamos:
        print(f"{v['herramienta']:<15} {v['cantidad']:<6} ${v['total']:<10.2f}{'cliente':<6}")
        el_total += v['total']
     print("-" * 35)
     print("Préstamos totales del día: ", {historial_prestamos})
     print(f"Dinero total del día: ${el_total:.2f}")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione opción a realizar: ")
        if opcion == "1":
            ingreso_herramienta()
        elif opcion == "2":
            registro_prestamo()
        elif opcion == "3":
            mostrar_inventario()
        elif opcion == "4":
            busqueda_inventario()
        elif opcion == "5":
            calculo_pago()
        elif opcion == "6":
            mostrar_historial()
        elif opcion == "7":
            print("Cerrando el sistema...¡hasta luego!")
            break
        else:
            print("Opción no válida. Intente de nuevo.") 


if __name__ == "__main__":
    main()
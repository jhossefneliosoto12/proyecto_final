# SISTEMA DE INVENTARIO PARA TIENDA

inventario = {}
ventas = []

# LOGIN
USUARIO = "nelio"
CONTRASENA = "1234"

print("=== INICIO DE SESIÓN ===")
usuario = input("Usuario: ")
contrasena = input("Contraseña: ")

if usuario != USUARIO or contrasena != CONTRASENA:
    print("Acceso denegado.")
    exit()

print("Bienvenido al Sistema de Inventario")


def agregar_producto():
    codigo = input("Código: ")
    nombre = input("Nombre: ")
    cantidad = int(input("Cantidad: "))
    precio = float(input("Precio: "))

    inventario[codigo] = {
        "nombre": nombre,
        "cantidad": cantidad,
        "precio": precio
    }

    print("Producto agregado correctamente.")

def mostrar_productos():
    if not inventario:
        print("No hay productos registrados.")
        return

    print("\n=== INVENTARIO ===")
    for codigo, datos in inventario.items():
        print(f"Código: {codigo}")
        print(f"Nombre: {datos['nombre']}")
        print(f"Cantidad: {datos['cantidad']}")
        print(f"Precio: Bs. {datos['precio']}")
        print("----------------------")

def buscar_producto():
    codigo = input("Ingrese código: ")

    if codigo in inventario:
        datos = inventario[codigo]
        print(f"Nombre: {datos['nombre']}")
        print(f"Cantidad: {datos['cantidad']}")
        print(f"Precio: Bs. {datos['precio']}")
    else:
        print("Producto no encontrado.")

def actualizar_stock():
    codigo = input("Código del producto: ")

    if codigo in inventario:
        nueva_cantidad = int(input("Nueva cantidad: "))
        inventario[codigo]["cantidad"] = nueva_cantidad
        print("Stock actualizado.")
    else:
        print("Producto no encontrado.")

def eliminar_producto():
    codigo = input("Código a eliminar: ")

    if codigo in inventario:
        del inventario[codigo]
        print("Producto eliminado.")
    else:
        print("Producto no encontrado.")

def registrar_venta():
    codigo = input("Código del producto: ")

    if codigo not in inventario:
        print("Producto no existe.")
        return

    cantidad = int(input("Cantidad vendida: "))

    if cantidad > inventario[codigo]["cantidad"]:
        print("Stock insuficiente.")
        return

    total = cantidad * inventario[codigo]["precio"]

    inventario[codigo]["cantidad"] -= cantidad

    ventas.append({
        "producto": inventario[codigo]["nombre"],
        "cantidad": cantidad,
        "total": total
    })

    print(f"Venta registrada. Total: Bs. {total}")

def reporte_ventas():
    print("\n=== REPORTE DE VENTAS ===")

    total_general = 0

    for venta in ventas:
        print(f"Producto: {venta['producto']}")
        print(f"Cantidad: {venta['cantidad']}")
        print(f"Total: Bs. {venta['total']}")
        print("-------------------")

        total_general += venta["total"]

    print(f"TOTAL GENERAL VENDIDO: Bs. {total_general}")

def productos_agotados():
    print("\n=== PRODUCTOS AGOTADOS ===")

    encontrado = False

    for codigo, datos in inventario.items():
        if datos["cantidad"] == 0:
            print(datos["nombre"])
            encontrado = True

    if not encontrado:
        print("No hay productos agotados.")

# MENÚ PRINCIPAL

while True:

    print("\n===== MENÚ =====")
    print("1. Agregar producto")
    print("2. Mostrar inventario")
    print("3. Buscar producto")
    print("4. Actualizar stock")
    print("5. Eliminar producto")
    print("6. Registrar venta")
    print("7. Reporte de ventas")
    print("8. Productos agotados")
    print("9. Salir")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        agregar_producto()

    elif opcion == "2":
        mostrar_productos()

    elif opcion == "3":
        buscar_producto()

    elif opcion == "4":
        actualizar_stock()

    elif opcion == "5":
        eliminar_producto()

    elif opcion == "6":
        registrar_venta()

    elif opcion == "7":
        reporte_ventas()

    elif opcion == "8":
        productos_agotados()

    elif opcion == "9":
        print("Gracias por usar el sistema.")
        break

    else:
        print("Opción no válida.")
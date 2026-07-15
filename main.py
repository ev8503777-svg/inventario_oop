import sqlite3
import sys
from src.db import inicializar_base_de_datos
from src.dao import ProductoDAO
from src.servicio import InventarioService, StockInsuficienteError
from src.modelo import Producto

def mostrar_menu():
    print("\n" + "="*50)
    print("   SISTEMA DE GESTIÓN DE INVENTARIO - EQUIPO OOP   ")
    print("="*50)
    print("1. Registrar Producto")
    print("2. Listar Inventario")
    print("3. Realizar Venta")
    print("4. Ejecutar Demo en Vivo (Pruebas del Profesor)")
    print("5. Salir")
    print("="*50)

def ejecutar_demo(service: InventarioService):
    print("\n" + "*"*60)
    print("   INICIANDO SIMULACRO DE DEMO (CASOS REQUERIDOS)   ")
    print("*"*60)

    # Paso 0: Limpiar base de datos anterior para tener un demo limpio
    print("\n[INFO] Reiniciando base de datos para la demo...")
    try:
        from src.db import get_connection
        with get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DROP TABLE IF EXISTS productos")
            conn.commit()
        inicializar_base_de_datos()
        print("[OK] Base de datos reiniciada.")
    except Exception as e:
        print(f"[ERROR] No se pudo limpiar la base de datos: {e}")

    # Paso 1: Caso de prueba 1: Producto("Mouse", -50, 5) -> Debe tronar con ValueError
    print("\n--- CASO 1: Intentar crear Producto con precio negativo (-50) ---")
    print("Ejecutando: Producto('Mouse', -50, 5)...")
    try:
        prod_fallido = Producto("Mouse", -50, 5)
        print(f"[ERROR] ¡Alerta! El sistema no debería permitir esto. Creado: {prod_fallido}")
    except ValueError as ve:
        print(f"[ÉXITO (Capturado ValueError)] => {ve}")

    # Paso 2: Caso de prueba 2: Vender 10 piezas cuando solo hay 3 -> Debe tronar con StockInsuficienteError
    print("\n--- CASO 2: Intentar vender 10 piezas cuando solo hay 3 en stock ---")
    try:
        # Registrar un producto válido con 3 piezas
        print("Registrando producto válido: Producto('Mouse', 15.99, 3)...")
        producto_valido = service.registrar_producto("Mouse", 15.99, 3)
        print(f"[OK] Producto registrado: {producto_valido}")
        
        print(f"Intentando vender 10 piezas del producto con ID {producto_valido.id}...")
        service.vender(producto_valido.id, 10)
        print("[ERROR] ¡Alerta! El sistema vendió más de lo disponible en stock.")
    except StockInsuficienteError as sie:
        print(f"[ÉXITO (Capturado StockInsuficienteError)] => {sie}")
    except Exception as e:
        print(f"[ERROR] Se capturó otra excepción inesperada: {e}")

    # Paso 3: Caso de prueba 3: Desconectar internet y correr -> No debe tronar porque es SQLite local
    print("\n--- CASO 3: Validación Offline ---")
    print("[INFO] El sistema utiliza SQLite local.")
    try:
        productos = service.listar_productos()
        print(f"[OK] Consulta exitosa. Productos actuales en BD: {len(productos)}")
        print("Demostración offline exitosa (Sin necesidad de conexión a internet/red externa).")
    except sqlite3.Error as se:
        print(f"[ERROR] Error de base de datos local SQLite: {se}")
    except Exception as e:
        print(f"[ERROR] Otro error: {e}")
        
    print("\n" + "*"*60)
    print("              FIN DE LA DEMOSTRACIÓN                ")
    print("*"*60)


def main():
    # Inicializar la base de datos al arrancar
    try:
        inicializar_base_de_datos()
    except sqlite3.Error as e:
        print(f"Error crítico al inicializar la base de datos SQLite: {e}")
        sys.exit(1)

    # Inyección de dependencias
    dao = ProductoDAO()
    service = InventarioService(dao)

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción (1-5): ").strip()

        if opcion == "5":
            print("\n¡Gracias por utilizar el sistema de inventario OOP! Saliendo...")
            break

        # Ejecución controlada con bloque try-except jerárquico
        try:
            if opcion == "1":
                print("\n--- REGISTRAR NUEVO PRODUCTO ---")
                nombre = input("Nombre del producto: ").strip()
                precio = input("Precio del producto: ").strip()
                stock = input("Stock inicial: ").strip()
                
                # Intentamos registrar (esto llamará a los setters y validará los tipos)
                producto = service.registrar_producto(nombre, precio, stock)
                print(f"\n[OK] Producto registrado con éxito: {producto}")

            elif opcion == "2":
                print("\n--- LISTADO DE INVENTARIO ---")
                productos = service.listar_productos()
                if not productos:
                    print("El inventario está vacío.")
                else:
                    print(f"{'ID':<5} | {'Nombre':<20} | {'Precio ($)':<12} | {'Stock':<8}")
                    print("-" * 55)
                    for p in productos:
                        print(f"{p.id:<5} | {p.nombre:<20} | {p.precio:<12.2f} | {p.stock:<8}")

            elif opcion == "3":
                print("\n--- REALIZAR VENTA ---")
                prod_id = int(input("Ingrese el ID del producto a vender: "))
                cantidad = int(input("Ingrese la cantidad a vender: "))
                
                producto = service.vender(prod_id, cantidad)
                print(f"\n[OK] Venta realizada. Nuevo stock de '{producto.nombre}': {producto.stock}")

            elif opcion == "4":
                ejecutar_demo(service)

            else:
                print("[!] Opción inválida. Intente de nuevo.")

        # Manejo Jerárquico de Excepciones (De específico a general)
        except StockInsuficienteError as sie:
            print(f"\n[ERROR DE NEGOCIO (StockInsuficienteError)]: {sie}")
        except ValueError as ve:
            print(f"\n[ERROR DE VALIDACIÓN/ENTRADA (ValueError)]: {ve}")
        except sqlite3.Error as se:
            print(f"\n[ERROR DE BASE DE DATOS (sqlite3.Error)]: Ocurrió un error con SQLite. Detalles: {se}")
        except Exception as e:
            print(f"\n[ERROR INESPERADO (Exception)]: Ocurrió un error genérico. Detalles: {e}")

if __name__ == "__main__":
    main()

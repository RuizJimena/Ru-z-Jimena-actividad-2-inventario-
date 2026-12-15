class InventarioTienda:
    """Gestiona el inventario de una tienda con validaciones y menu interactivo."""

    def __init__(self, nombre_tienda: str) -> None:
        """Inicializa el nombre de la tienda y la lista protegida de productos."""
        nombre_limpio = str(nombre_tienda).strip()
        if not nombre_limpio:
            raise ValueError("El nombre de la tienda no puede estar vacío")
        self.nombre_tienda: str = nombre_limpio
        self._productos: list[dict] = []

    def _buscar_producto(self, nombre: str) -> dict | None:
        """Busca un producto por nombre ignorando mayusculas/minusculas y espacios."""
        objetivo = nombre.strip().lower()
        for producto in self._productos:
            if producto["nombre"].strip().lower() == objetivo:
                return producto
        return None

    def agregar_producto(self, nombre: str, precio: float, cantidad: int) -> None:
        """Agrega un producto nuevo o suma cantidad si ya existe en el inventario."""
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío")
        if precio <= 0:
            raise ValueError("El precio debe ser mayor a 0")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa")

        nombre_limpio = nombre.strip()
        precio_float = float(precio)
        cantidad_int = int(cantidad)

        existente = self._buscar_producto(nombre_limpio)
        if existente is not None:
            existente["cantidad"] += cantidad_int
            existente["precio"] = precio_float
        else:
            self._productos.append({
                "nombre": nombre_limpio,
                "precio": precio_float,
                "cantidad": cantidad_int,
            })

    def vender_producto(self, nombre: str, cantidad: int) -> None:
        """Reduce la cantidad disponible de un producto tras validar existencia y stock."""
        if not isinstance(nombre, str) or not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío")
        if cantidad <= 0:
            raise ValueError("La cantidad a vender debe ser mayor a 0")

        nombre_limpio = nombre.strip()
        producto = self._buscar_producto(nombre_limpio)
        if producto is None:
            raise ValueError(f"El producto '{nombre_limpio}' no se encuentra en el inventario")

        if cantidad > producto["cantidad"]:
            raise ValueError(
                f"No hay suficiente stock de '{producto['nombre']}'. Disponible: {producto['cantidad']}"
            )

        producto["cantidad"] -= int(cantidad)

    def mostrar_inventario(self) -> list[dict]:
        """Devuelve una copia de la lista de productos para su visualizacion."""
        return [dict(p) for p in self._productos]

    def producto_mas_caro(self) -> tuple[str, float] | None:
        """Devuelve una tupla (nombre, precio) del producto mas caro o None si esta vacio."""
        if not self._productos:
            return None
        mas_caro = max(self._productos, key=lambda p: p["precio"])
        return (mas_caro["nombre"], mas_caro["precio"])

    @property
    def total_productos(self) -> int:
        """Devuelve el numero total de productos diferentes en el inventario."""
        return len(self._productos)

    @property
    def valor_total_inventario(self) -> float:
        """Devuelve la suma de precio * cantidad de todos los productos."""
        return sum(p["precio"] * p["cantidad"] for p in self._productos)

    @property
    def productos_bajo_stock(self) -> list[dict]:
        """Devuelve una lista de productos con cantidad menor o igual a 5."""
        return [dict(p) for p in self._productos if p["cantidad"] <= 5]

    def ejecutar(self) -> None:
        """Ejecuta el menu interactivo de gestion de inventario en consola."""
        while True:
            print(f"\n=== {self.nombre_tienda} - Gestion de Inventario ===")
            print("1. Agregar producto")
            print("2. Vender producto")
            print("3. Mostrar inventario")
            print("4. Producto más caro")
            print("5. Mostrar estadísticas")
            print("6. Productos con bajo stock")
            print("7. Salir")

            opcion = input("Selecciona una opción (1-7): ").strip()

            if opcion == "1":
                nombre = input("Nombre del producto: ").strip()
                if not nombre:
                    print("Error: El nombre del producto no puede estar vacío")
                    continue
                try:
                    precio = float(input("Precio del producto: ").strip())
                    cantidad = int(input("Cantidad del producto: ").strip())
                    self.agregar_producto(nombre, precio, cantidad)
                    print("Producto agregado correctamente.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif opcion == "2":
                nombre = input("Nombre del producto a vender: ").strip()
                if not nombre:
                    print("Error: El nombre del producto no puede estar vacío")
                    continue
                try:
                    cantidad = int(input("Cantidad a vender: ").strip())
                    self.vender_producto(nombre, cantidad)
                    print("Venta registrada correctamente.")
                except ValueError as e:
                    print(f"Error: {e}")

            elif opcion == "3":
                productos = self.mostrar_inventario()
                if not productos:
                    print("El inventario está vacío.")
                else:
                    print(f"\n--- Inventario de {self.nombre_tienda} ---")
                    for prod in productos:
                        print(
                            f"- {prod['nombre']} | Precio: ${prod['precio']:.2f} | Cantidad: {prod['cantidad']}"
                        )

            elif opcion == "4":
                resultado = self.producto_mas_caro()
                if resultado is None:
                    print("El inventario está vacío.")
                else:
                    nombre_caro, precio_caro = resultado
                    print(f"Producto más caro: {nombre_caro} (${precio_caro:.2f})")

            elif opcion == "5":
                print(f"Total de productos diferentes: {self.total_productos}")
                print(f"Valor total del inventario: ${self.valor_total_inventario:.2f}")

            elif opcion == "6":
                bajo_stock = self.productos_bajo_stock
                if not bajo_stock:
                    print("No hay productos con bajo stock (cantidad <= 5).")
                else:
                    print("\n--- Productos con bajo stock (<= 5) ---")
                    for prod in bajo_stock:
                        print(
                            f"- {prod['nombre']} | Precio: ${prod['precio']:.2f} | Cantidad: {prod['cantidad']}"
                        )

            elif opcion == "7":
                print("Saliendo del sistema de inventario...")
                break

            else:
                print("Opción no válida. Por favor elige un número del 1 al 7.")


if __name__ == "__main__":
    tienda = InventarioTienda("Mi Tienda")
    tienda.ejecutar()

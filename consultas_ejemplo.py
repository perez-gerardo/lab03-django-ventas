#!/usr/bin/env python
import os
import django

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab03.settings')
django.setup()

from ventas.models import (
    Proveedor, Cliente, Direccion, TelefonoCliente, 
    Categoria, Producto, ProveedorProducto, Venta, DetalleVenta
)

def mostrar_consultas():
    """Función para mostrar ejemplos de consultas con los datos"""
    
    print("=== EJEMPLOS DE CONSULTAS ===\n")
    
    # 1. Listar todos los clientes
    print("1. LISTAR TODOS LOS CLIENTES:")
    print("-" * 40)
    clientes = Cliente.objects.all()
    for cliente in clientes:
        print(f"   • {cliente}")
    print()
    
    # 2. Ver las direcciones de un cliente específico
    print("2. DIRECCIONES DE JUAN PÉREZ:")
    print("-" * 40)
    juan = Cliente.objects.get(codigo="CLI001")
    direcciones = juan.direcciones.all()
    for direccion in direcciones:
        print(f"   • {direccion}")
    print()
    
    # 3. Ver los teléfonos de un cliente específico
    print("3. TELÉFONOS DE JUAN PÉREZ:")
    print("-" * 40)
    telefonos = juan.telefonos.all()
    for telefono in telefonos:
        print(f"   • {telefono}")
    print()
    
    # 4. Ver los productos de una categoría
    print("4. PRODUCTOS DE LA CATEGORÍA ELECTRÓNICA:")
    print("-" * 40)
    categoria_electronica = Categoria.objects.get(nombre="Electrónica")
    productos = categoria_electronica.productos.all()
    for producto in productos:
        print(f"   • {producto}")
    print()
    
    # 5. Ver los proveedores de un producto
    print("5. PROVEEDORES DEL PRODUCTO LAPTOP HP PAVILION:")
    print("-" * 40)
    laptop = Producto.objects.get(nombre="Laptop HP Pavilion")
    proveedores_producto = ProveedorProducto.objects.filter(producto=laptop)
    for prov_prod in proveedores_producto:
        print(f"   • {prov_prod.proveedor} (desde {prov_prod.fecha_inicio})")
    print()
    
    # 6. Ver los detalles de una venta
    print("6. DETALLES DE LA VENTA FAC-2024-001:")
    print("-" * 40)
    venta = Venta.objects.get(numero_factura="FAC-2024-001")
    print(f"   Venta: {venta}")
    print(f"   Cliente: {venta.cliente}")
    print(f"   Fecha: {venta.fecha}")
    print(f"   Descuento: {venta.descuento}%")
    print(f"   Monto Final: ${venta.monto_final:,.2f}")
    print("   Detalles:")
    detalles = venta.detalles.all()
    for detalle in detalles:
        print(f"     - {detalle.producto.nombre}")
        print(f"       Precio: ${detalle.precio_venta:,.2f}")
        print(f"       Cantidad: {detalle.cantidad}")
        print(f"       Subtotal: ${detalle.subtotal:,.2f}")
    print()
    
    # 7. Consultas adicionales útiles
    print("7. CONSULTAS ADICIONALES:")
    print("-" * 40)
    
    # Productos con stock bajo
    print("   • Productos con stock menor a 10:")
    productos_stock_bajo = Producto.objects.filter(stock__lt=10)
    for producto in productos_stock_bajo:
        print(f"     - {producto.nombre} (Stock: {producto.stock})")
    print()
    
    # Ventas del último mes
    print("   • Todas las ventas:")
    ventas = Venta.objects.all()
    for venta in ventas:
        print(f"     - {venta}")
    print()
    
    # Clientes con más de una dirección
    print("   • Clientes con múltiples direcciones:")
    clientes_multiples_direcciones = Cliente.objects.filter(direcciones__isnull=False).distinct()
    for cliente in clientes_multiples_direcciones:
        count = cliente.direcciones.count()
        if count > 1:
            print(f"     - {cliente.nombre} ({count} direcciones)")
    print()
    
    # Productos por categoría con conteo
    print("   • Conteo de productos por categoría:")
    categorias = Categoria.objects.all()
    for categoria in categorias:
        count = categoria.productos.count()
        print(f"     - {categoria.nombre}: {count} productos")
    print()
    
    print("=== FIN DE CONSULTAS ===")

if __name__ == "__main__":
    mostrar_consultas()

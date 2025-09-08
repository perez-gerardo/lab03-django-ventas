#!/usr/bin/env python
import os
import django
from datetime import date, datetime
from decimal import Decimal

# Configurar Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'lab03.settings')
django.setup()

from ventas.models import (
    Proveedor, Cliente, Direccion, TelefonoCliente, 
    Categoria, Producto, ProveedorProducto, Venta, DetalleVenta
)

def crear_datos_prueba():
    """Función para crear datos ficticios de prueba"""
    
    print("=== CREANDO DATOS DE PRUEBA ===\n")
    
    # 1. Crear categorías
    print("1. Creando categorías...")
    categoria_electronica = Categoria.objects.create(
        nombre="Electrónica",
        descripcion="Productos electrónicos y tecnológicos"
    )
    categoria_hogar = Categoria.objects.create(
        nombre="Hogar",
        descripcion="Productos para el hogar y decoración"
    )
    print(f"   ✓ Categorías creadas: {categoria_electronica}, {categoria_hogar}")
    
    # 2. Crear proveedores
    print("\n2. Creando proveedores...")
    proveedor_tech = Proveedor.objects.create(
        codigo="PROV001",
        nombre="TechSupply S.A.",
        direccion="Av. Tecnológica 123, Santiago",
        telefono="+56 2 2345 6789",
        pagina_web="https://www.techsupply.cl"
    )
    proveedor_hogar = Proveedor.objects.create(
        codigo="PROV002",
        nombre="HogarMax Ltda.",
        direccion="Calle Hogar 456, Valparaíso",
        telefono="+56 32 1234 5678",
        pagina_web="https://www.hogarmax.cl"
    )
    print(f"   ✓ Proveedores creados: {proveedor_tech}, {proveedor_hogar}")
    
    # 3. Crear productos
    print("\n3. Creando productos...")
    producto_laptop = Producto.objects.create(
        nombre="Laptop HP Pavilion",
        precio_actual=Decimal('599990.00'),
        stock=15,
        categoria=categoria_electronica
    )
    producto_mesa = Producto.objects.create(
        nombre="Mesa de Centro Moderna",
        precio_actual=Decimal('89990.00'),
        stock=8,
        categoria=categoria_hogar
    )
    print(f"   ✓ Productos creados: {producto_laptop}, {producto_mesa}")
    
    # 4. Relacionar proveedores con productos
    print("\n4. Relacionando proveedores con productos...")
    ProveedorProducto.objects.create(
        proveedor=proveedor_tech,
        producto=producto_laptop,
        fecha_inicio=date(2024, 1, 1),
        activo=True
    )
    ProveedorProducto.objects.create(
        proveedor=proveedor_hogar,
        producto=producto_mesa,
        fecha_inicio=date(2024, 1, 15),
        activo=True
    )
    print("   ✓ Relaciones proveedor-producto creadas")
    
    # 5. Crear clientes
    print("\n5. Creando clientes...")
    cliente_juan = Cliente.objects.create(
        codigo="CLI001",
        nombre="Juan Pérez"
    )
    cliente_maria = Cliente.objects.create(
        codigo="CLI002",
        nombre="María González"
    )
    print(f"   ✓ Clientes creados: {cliente_juan}, {cliente_maria}")
    
    # 6. Crear direcciones para los clientes
    print("\n6. Creando direcciones...")
    Direccion.objects.create(
        cliente=cliente_juan,
        calle="Av. Principal",
        numero="123",
        comuna="Las Condes",
        ciudad="Santiago"
    )
    Direccion.objects.create(
        cliente=cliente_juan,
        calle="Calle Secundaria",
        numero="456",
        comuna="Providencia",
        ciudad="Santiago"
    )
    Direccion.objects.create(
        cliente=cliente_maria,
        calle="Av. Costera",
        numero="789",
        comuna="Viña del Mar",
        ciudad="Valparaíso"
    )
    print("   ✓ Direcciones creadas")
    
    # 7. Crear teléfonos para los clientes
    print("\n7. Creando teléfonos...")
    TelefonoCliente.objects.create(
        cliente=cliente_juan,
        numero="+56 9 1234 5678",
        tipo="movil"
    )
    TelefonoCliente.objects.create(
        cliente=cliente_juan,
        numero="+56 2 2345 6789",
        tipo="fijo"
    )
    TelefonoCliente.objects.create(
        cliente=cliente_maria,
        numero="+56 9 8765 4321",
        tipo="movil"
    )
    print("   ✓ Teléfonos creados")
    
    # 8. Crear una venta
    print("\n8. Creando venta...")
    venta = Venta.objects.create(
        numero_factura="FAC-2024-001",
        cliente=cliente_juan,
        descuento=Decimal('10.00'),  # 10% de descuento
        monto_final=Decimal('0.00')  # Se calculará después
    )
    print(f"   ✓ Venta creada: {venta}")
    
    # 9. Crear detalles de venta
    print("\n9. Creando detalles de venta...")
    detalle1 = DetalleVenta.objects.create(
        venta=venta,
        producto=producto_laptop,
        precio_venta=producto_laptop.precio_actual,
        cantidad=1
    )
    detalle2 = DetalleVenta.objects.create(
        venta=venta,
        producto=producto_mesa,
        precio_venta=producto_mesa.precio_actual,
        cantidad=2
    )
    print(f"   ✓ Detalles creados: {detalle1}, {detalle2}")
    
    # 10. Calcular monto final
    print("\n10. Calculando monto final...")
    subtotal = detalle1.subtotal + detalle2.subtotal
    descuento_monto = subtotal * (venta.descuento / 100)
    monto_final = subtotal - descuento_monto
    
    venta.monto_final = monto_final
    venta.save()
    
    print(f"   ✓ Subtotal: ${subtotal:,.2f}")
    print(f"   ✓ Descuento ({venta.descuento}%): ${descuento_monto:,.2f}")
    print(f"   ✓ Monto final: ${monto_final:,.2f}")
    
    print("\n=== DATOS DE PRUEBA CREADOS EXITOSAMENTE ===")
    
    return {
        'categorias': [categoria_electronica, categoria_hogar],
        'proveedores': [proveedor_tech, proveedor_hogar],
        'productos': [producto_laptop, producto_mesa],
        'clientes': [cliente_juan, cliente_maria],
        'venta': venta
    }

if __name__ == "__main__":
    datos = crear_datos_prueba()

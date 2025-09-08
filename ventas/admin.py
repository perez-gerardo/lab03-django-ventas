from django.contrib import admin
from .models import (
    Proveedor, Cliente, Direccion, TelefonoCliente, 
    Categoria, Producto, ProveedorProducto, Venta, DetalleVenta
)

# Register your models here.

@admin.register(Proveedor)
class ProveedorAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Proveedor"""
    list_display = ['codigo', 'nombre', 'telefono', 'pagina_web']
    list_filter = ['nombre']
    search_fields = ['codigo', 'nombre', 'telefono']
    ordering = ['codigo']


class TelefonoClienteInline(admin.TabularInline):
    """Inline para mostrar teléfonos en el admin de Cliente"""
    model = TelefonoCliente
    extra = 1


class DireccionInline(admin.TabularInline):
    """Inline para mostrar direcciones en el admin de Cliente"""
    model = Direccion
    extra = 1


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Cliente con inlines"""
    list_display = ['codigo', 'nombre']
    list_filter = ['nombre']
    search_fields = ['codigo', 'nombre']
    ordering = ['codigo']
    inlines = [TelefonoClienteInline, DireccionInline]


@admin.register(Direccion)
class DireccionAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Direccion"""
    list_display = ['cliente', 'calle', 'numero', 'comuna', 'ciudad']
    list_filter = ['ciudad', 'comuna']
    search_fields = ['cliente__nombre', 'calle', 'comuna', 'ciudad']
    ordering = ['cliente', 'ciudad']


@admin.register(TelefonoCliente)
class TelefonoClienteAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo TelefonoCliente"""
    list_display = ['cliente', 'numero', 'tipo']
    list_filter = ['tipo']
    search_fields = ['cliente__nombre', 'numero']
    ordering = ['cliente', 'tipo']


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Categoria"""
    list_display = ['nombre', 'descripcion']
    search_fields = ['nombre', 'descripcion']
    ordering = ['nombre']


@admin.register(Producto)
class ProductoAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Producto"""
    list_display = ['nombre', 'precio_actual', 'stock', 'categoria']
    list_filter = ['categoria']
    search_fields = ['nombre', 'categoria__nombre']
    ordering = ['nombre']


@admin.register(ProveedorProducto)
class ProveedorProductoAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo ProveedorProducto"""
    list_display = ['proveedor', 'producto', 'fecha_inicio', 'activo']
    list_filter = ['activo', 'fecha_inicio']
    search_fields = ['proveedor__nombre', 'producto__nombre']
    ordering = ['producto', 'proveedor']


class DetalleVentaInline(admin.TabularInline):
    """Inline para mostrar detalles en el admin de Venta"""
    model = DetalleVenta
    extra = 1
    readonly_fields = ['subtotal']


@admin.register(Venta)
class VentaAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo Venta"""
    list_display = ['numero_factura', 'cliente', 'fecha', 'descuento', 'monto_final']
    list_filter = ['fecha', 'cliente']
    search_fields = ['numero_factura', 'cliente__nombre']
    ordering = ['-fecha']
    inlines = [DetalleVentaInline]
    readonly_fields = ['monto_final']


@admin.register(DetalleVenta)
class DetalleVentaAdmin(admin.ModelAdmin):
    """Configuración del admin para el modelo DetalleVenta"""
    list_display = ['venta', 'producto', 'precio_venta', 'cantidad', 'subtotal']
    list_filter = ['venta__fecha', 'producto__categoria']
    search_fields = ['venta__numero_factura', 'producto__nombre']
    ordering = ['venta', 'producto']
    readonly_fields = ['subtotal']
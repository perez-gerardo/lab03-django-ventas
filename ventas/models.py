from django.db import models
from django.core.validators import MinValueValidator
from decimal import Decimal

# Create your models here.

class Proveedor(models.Model):
    """
    Modelo que representa a un proveedor de productos.
    Cada proveedor provee exactamente UN solo producto.
    Un producto puede tener varios proveedores.
    """
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    direccion = models.CharField(max_length=200, verbose_name="Dirección")
    telefono = models.CharField(max_length=20, verbose_name="Teléfono")
    pagina_web = models.URLField(blank=True, null=True, verbose_name="Página Web")
    
    class Meta:
        verbose_name = "Proveedor"
        verbose_name_plural = "Proveedores"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Cliente(models.Model):
    """
    Modelo que representa a un cliente del sistema.
    Cada cliente puede tener varias direcciones y teléfonos.
    Un cliente puede realizar varias ventas.
    """
    codigo = models.CharField(max_length=10, unique=True, verbose_name="Código")
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    
    class Meta:
        verbose_name = "Cliente"
        verbose_name_plural = "Clientes"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.codigo} - {self.nombre}"


class Direccion(models.Model):
    """
    Modelo que representa una dirección de un cliente.
    Un cliente puede tener varias direcciones.
    """
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='direcciones', verbose_name="Cliente")
    calle = models.CharField(max_length=100, verbose_name="Calle")
    numero = models.CharField(max_length=10, verbose_name="Número")
    comuna = models.CharField(max_length=50, verbose_name="Comuna")
    ciudad = models.CharField(max_length=50, verbose_name="Ciudad")
    
    class Meta:
        verbose_name = "Dirección"
        verbose_name_plural = "Direcciones"
        ordering = ['cliente', 'ciudad', 'comuna']
    
    def __str__(self):
        return f"{self.calle} {self.numero}, {self.comuna}, {self.ciudad}"


class TelefonoCliente(models.Model):
    """
    Modelo que representa un teléfono de contacto de un cliente.
    Un cliente puede tener varios teléfonos.
    """
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='telefonos', verbose_name="Cliente")
    numero = models.CharField(max_length=20, verbose_name="Número de Teléfono")
    tipo = models.CharField(max_length=20, choices=[
        ('movil', 'Móvil'),
        ('fijo', 'Fijo'),
        ('trabajo', 'Trabajo'),
    ], default='movil', verbose_name="Tipo")
    
    class Meta:
        verbose_name = "Teléfono de Cliente"
        verbose_name_plural = "Teléfonos de Clientes"
        ordering = ['cliente', 'tipo']
    
    def __str__(self):
        return f"{self.cliente.nombre} - {self.numero} ({self.get_tipo_display()})"


class Categoria(models.Model):
    """
    Modelo que representa una categoría de productos.
    Una categoría agrupa varios productos.
    """
    nombre = models.CharField(max_length=50, verbose_name="Nombre")
    descripcion = models.TextField(blank=True, null=True, verbose_name="Descripción")
    
    class Meta:
        verbose_name = "Categoría"
        verbose_name_plural = "Categorías"
        ordering = ['nombre']
    
    def __str__(self):
        return self.nombre


class Producto(models.Model):
    """
    Modelo que representa un producto del sistema.
    Pertenece a UNA categoría.
    Puede ser vendido en varias ventas.
    """
    nombre = models.CharField(max_length=100, verbose_name="Nombre")
    precio_actual = models.DecimalField(max_digits=10, decimal_places=2, 
                                      validators=[MinValueValidator(Decimal('0.01'))], 
                                      verbose_name="Precio Actual")
    stock = models.PositiveIntegerField(default=0, verbose_name="Stock")
    categoria = models.ForeignKey(Categoria, on_delete=models.CASCADE, related_name='productos', verbose_name="Categoría")
    
    class Meta:
        verbose_name = "Producto"
        verbose_name_plural = "Productos"
        ordering = ['nombre']
    
    def __str__(self):
        return f"{self.nombre} - ${self.precio_actual}"


class ProveedorProducto(models.Model):
    """
    Modelo intermedio que relaciona proveedores con productos.
    Un producto puede tener varios proveedores.
    """
    proveedor = models.ForeignKey(Proveedor, on_delete=models.CASCADE, verbose_name="Proveedor")
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, related_name='proveedores', verbose_name="Producto")
    fecha_inicio = models.DateField(verbose_name="Fecha de Inicio")
    activo = models.BooleanField(default=True, verbose_name="Activo")
    
    class Meta:
        verbose_name = "Proveedor-Producto"
        verbose_name_plural = "Proveedores-Productos"
        unique_together = ['proveedor', 'producto']
        ordering = ['producto', 'proveedor']
    
    def __str__(self):
        return f"{self.proveedor.nombre} provee {self.producto.nombre}"


class Venta(models.Model):
    """
    Modelo que representa una venta realizada.
    Una venta tiene varios productos a través de DetalleVenta.
    """
    numero_factura = models.CharField(max_length=20, unique=True, verbose_name="Número de Factura")
    fecha = models.DateTimeField(auto_now_add=True, verbose_name="Fecha")
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE, related_name='ventas', verbose_name="Cliente")
    descuento = models.DecimalField(max_digits=5, decimal_places=2, default=0, 
                                  validators=[MinValueValidator(Decimal('0.00'))], 
                                  verbose_name="Descuento (%)")
    monto_final = models.DecimalField(max_digits=12, decimal_places=2, default=0, 
                                    validators=[MinValueValidator(Decimal('0.00'))], 
                                    verbose_name="Monto Final")
    
    class Meta:
        verbose_name = "Venta"
        verbose_name_plural = "Ventas"
        ordering = ['-fecha']
    
    def __str__(self):
        return f"Factura {self.numero_factura} - {self.cliente.nombre} - ${self.monto_final}"
    
    def calcular_monto_final(self):
        """Calcula el monto final de la venta basado en los detalles"""
        subtotal = sum(detalle.subtotal for detalle in self.detalles.all())
        descuento_monto = subtotal * (self.descuento / 100)
        return subtotal - descuento_monto


class DetalleVenta(models.Model):
    """
    Modelo que representa el detalle de una venta.
    Relaciona venta y producto, guardando precio al momento de la venta.
    """
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles', verbose_name="Venta")
    producto = models.ForeignKey(Producto, on_delete=models.CASCADE, verbose_name="Producto")
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2, 
                                     validators=[MinValueValidator(Decimal('0.01'))], 
                                     verbose_name="Precio de Venta")
    cantidad = models.PositiveIntegerField(validators=[MinValueValidator(1)], verbose_name="Cantidad")
    subtotal = models.DecimalField(max_digits=12, decimal_places=2, 
                                 validators=[MinValueValidator(Decimal('0.01'))], 
                                 verbose_name="Subtotal")
    
    class Meta:
        verbose_name = "Detalle de Venta"
        verbose_name_plural = "Detalles de Venta"
        unique_together = ['venta', 'producto']
        ordering = ['venta', 'producto']
    
    def __str__(self):
        return f"{self.venta.numero_factura} - {self.producto.nombre} x{self.cantidad}"
    
    def save(self, *args, **kwargs):
        """Calcula automáticamente el subtotal al guardar"""
        self.subtotal = self.precio_venta * self.cantidad
        super().save(*args, **kwargs)
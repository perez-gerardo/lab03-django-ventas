# Laboratorio 3 - Modelos en Django
## Sistema de Ventas

Este proyecto implementa un sistema de ventas completo usando Django con modelos que representan las entidades del negocio.

### 📋 Estructura del Proyecto

```
lab03/
├── lab03/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── ventas/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── views.py
│   └── migrations/
├── manage.py
├── create_superuser.py
├── datos_prueba.py
├── consultas_ejemplo.py
└── README.md
```

### 🗄️ Modelos Implementados

#### 1. **Proveedor**
- `codigo`: Código único del proveedor
- `nombre`: Nombre del proveedor
- `direccion`: Dirección física
- `telefono`: Número de teléfono
- `pagina_web`: URL de la página web

#### 2. **Cliente**
- `codigo`: Código único del cliente
- `nombre`: Nombre del cliente

#### 3. **Direccion**
- `cliente`: Relación con Cliente (ForeignKey)
- `calle`: Nombre de la calle
- `numero`: Número de la dirección
- `comuna`: Comuna
- `ciudad`: Ciudad

#### 4. **TelefonoCliente**
- `cliente`: Relación con Cliente (ForeignKey)
- `numero`: Número de teléfono
- `tipo`: Tipo de teléfono (móvil, fijo, trabajo)

#### 5. **Categoria**
- `nombre`: Nombre de la categoría
- `descripcion`: Descripción de la categoría

#### 6. **Producto**
- `nombre`: Nombre del producto
- `precio_actual`: Precio actual del producto
- `stock`: Cantidad en stock
- `categoria`: Relación con Categoria (ForeignKey)

#### 7. **ProveedorProducto**
- `proveedor`: Relación con Proveedor (ForeignKey)
- `producto`: Relación con Producto (ForeignKey)
- `fecha_inicio`: Fecha de inicio de la relación
- `activo`: Estado de la relación

#### 8. **Venta**
- `numero_factura`: Número único de factura
- `fecha`: Fecha de la venta
- `cliente`: Relación con Cliente (ForeignKey)
- `descuento`: Porcentaje de descuento
- `monto_final`: Monto final de la venta

#### 9. **DetalleVenta**
- `venta`: Relación con Venta (ForeignKey)
- `producto`: Relación con Producto (ForeignKey)
- `precio_venta`: Precio al momento de la venta
- `cantidad`: Cantidad vendida
- `subtotal`: Subtotal calculado automáticamente

### 🔗 Relaciones Implementadas

- **Cliente** → **Direccion** (One-to-Many)
- **Cliente** → **TelefonoCliente** (One-to-Many)
- **Cliente** → **Venta** (One-to-Many)
- **Categoria** → **Producto** (One-to-Many)
- **Proveedor** ↔ **Producto** (Many-to-Many a través de ProveedorProducto)
- **Venta** → **DetalleVenta** (One-to-Many)
- **Producto** → **DetalleVenta** (One-to-Many)

### 🚀 Comandos para Ejecutar

1. **Activar entorno virtual:**
   ```bash
   .\venv\Scripts\Activate.ps1
   ```

2. **Crear migraciones:**
   ```bash
   python manage.py makemigrations ventas
   ```

3. **Aplicar migraciones:**
   ```bash
   python manage.py migrate
   ```

4. **Crear superusuario:**
   ```bash
   python create_superuser.py
   ```

5. **Crear datos de prueba:**
   ```bash
   python datos_prueba.py
   ```

6. **Ejecutar servidor:**
   ```bash
   python manage.py runserver
   ```

7. **Ver consultas de ejemplo:**
   ```bash
   python consultas_ejemplo.py
   ```

### 🔧 Acceso al Admin

- **URL:** http://127.0.0.1:8000/admin/
- **Usuario:** admin
- **Contraseña:** admin123

### 📊 Datos de Prueba Creados

- **2 Categorías:** Electrónica, Hogar
- **2 Proveedores:** TechSupply S.A., HogarMax Ltda.
- **2 Productos:** Laptop HP Pavilion, Mesa de Centro Moderna
- **2 Clientes:** Juan Pérez, María González
- **1 Venta:** FAC-2024-001 con 2 productos
- **Direcciones y teléfonos** para cada cliente

### 🔍 Ejemplos de Consultas

El archivo `consultas_ejemplo.py` contiene ejemplos de:
- Listar todos los clientes
- Ver direcciones de un cliente
- Ver teléfonos de un cliente
- Ver productos de una categoría
- Ver proveedores de un producto
- Ver detalles de una venta
- Consultas adicionales (stock bajo, conteos, etc.)

### 📝 Características Especiales

- **Validaciones:** Precios mínimos, cantidades positivas
- **Cálculos automáticos:** Subtotal en DetalleVenta
- **Admin personalizado:** Inlines para relaciones
- **Métodos __str__:** Representación legible de objetos
- **Meta clases:** Ordenamiento y nombres plurales

### 🎯 Reglas de Negocio Implementadas

✅ Cada proveedor provee exactamente UN solo producto  
✅ Un producto puede tener varios proveedores  
✅ Cada cliente puede tener varias direcciones  
✅ Un cliente puede tener varios teléfonos  
✅ Un cliente puede realizar varias ventas  
✅ Una categoría agrupa varios productos  
✅ Un producto pertenece a UNA categoría  
✅ Una venta tiene varios productos  
✅ DetalleVenta relaciona venta y producto con precio histórico

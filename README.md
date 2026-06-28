# LUXEMODE — Tienda de Moda Premium 🛍

Una tienda de ropa online con acabados premium construida con **Streamlit + Python + SQLite3**.

---

## 🚀 Instalación y Ejecución

```bash
# 1. Instalar dependencias
pip install -r requirements.txt

# 2. Ejecutar la tienda
streamlit run app.py
```

La tienda se abre en: `http://localhost:8501`

---

## 🗂 Estructura del Proyecto

```
fashion_store/
├── app.py              # App principal (todas las páginas)
├── database.py         # Base de datos SQLite3 + queries
├── styles.py           # CSS premium (Google Fonts, animations)
├── components.py       # Componentes UI reutilizables
├── requirements.txt    # Dependencias Python
└── fashion_store.db    # Base de datos (se crea automáticamente)
```

---

## 📄 Páginas Incluidas

| Página | Descripción |
|--------|-------------|
| 🏠 **Home** | Hero banner, categorías, productos destacados, ofertas |
| 🛍 **Tienda** | Catálogo completo con filtros y búsqueda |
| 👗 **Detalle** | Ficha de producto, selector tallas/colores, reseñas |
| 🛒 **Carrito** | Gestión del carrito, códigos de descuento |
| 💳 **Checkout** | Formulario de pago completo (tarjeta, SPEI, OXXO, PayPal) |
| ✅ **Confirmación** | Resumen del pedido y timeline de entrega |
| ♡ **Wishlist** | Productos guardados |
| 📦 **Pedidos** | Historial de compras |

---

## 🗄 Base de Datos (SQLite3)

Tablas creadas automáticamente:
- `products` — Catálogo de 22 productos iniciales
- `cart` — Carrito por sesión
- `orders` + `order_items` — Pedidos completos
- `wishlist` — Lista de deseos
- `reviews` — Reseñas de productos
- `discount_codes` — Códigos de descuento

### Códigos de descuento incluidos:
| Código | Descuento | Mínimo |
|--------|-----------|--------|
| `BIENVENIDO10` | 10% | Sin mínimo |
| `LUXE20` | 20% | $3,000 |
| `ENVIOGRATIS` | Envío gratis | $500 |
| `VIP30` | 30% | $5,000 |

---

## 🎨 Design System

- **Tipografías:** Cormorant Garamond (display) + Montserrat (body)
- **Paleta:** Negro `#0a0a0a` · Crema `#fafaf8` · Oro `#c9a96e`
- **Estilo:** Luxury editorial — minimalismo de lujo

---

## 🔗 Integración con Shopify

Para exportar a Shopify:
1. Exporta `products` de SQLite a CSV → importa como Products en Shopify
2. Conecta el procesador de pagos (Stripe/Conekta) en Shopify Payments
3. Reemplaza el formulario de checkout por Shopify Checkout API
4. Usa el CSS de `styles.py` en tu tema Shopify personalizado (Liquid)

---

## 💳 Métodos de Pago Soportados (Demo)

- 💳 Tarjeta de Crédito/Débito (Visa, Mastercard)  
- 🏦 SPEI / Transferencia bancaria  
- 🏪 OXXO Pay  
- 📱 PayPal  

> **Nota:** Esta es una versión demo. Para producción, integrar Stripe, Conekta o MercadoPago.

---

© 2025 LUXEMODE — Moda Premium Online

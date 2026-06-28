import streamlit as st
from logo_b64 import LOGO_B64
from icons import ICON_FACEBOOK, ICON_INSTAGRAM, ICON_PINTEREST

COLOR_MAP = {
    "Negro": "#111111", "Blanco": "#f5f5f5", "Blanc": "#f5f5f5",
    "Crema": "#f5e6c8", "Beige": "#d4b896", "Camel": "#c19a6b",
    "Cognac": "#9b4c1a", "Marrón": "#7b4b2a", "Tan": "#c4935a",
    "Gris": "#8a8a8a", "Gris marengo": "#545454", "Gris Oxford": "#5a5a5a",
    "Charcoal": "#36454f", "Carbón": "#343434",
    "Azul marino": "#1a2b5c", "Navy": "#1a2b5c", "Azul cielo": "#87ceeb",
    "Azul celeste": "#87ceeb", "Azul": "#4a90d9",
    "Burdeos": "#722f37", "Vino": "#722f37", "Rojo": "#cc2200",
    "Rosa": "#f4a7b9", "Rosa palo": "#d4a0a0",
    "Verde": "#2d6a4f", "Olive": "#808000", "Verde esmeralda": "#2d6a4f",
    "Dorado": "#c9a96e", "Plateado": "#c0c0c0",
    "Khaki": "#b8a98a", "Nude": "#e8c9a0", "Champagne": "#e8d5a3",
    "Blanco/Gris": "#d0d0d0", "Blanco/Tan": "#dfc9a8",
    "Negro/Plateado": "#555", "Blanco/Dorado": "#d4b45a", "Azul/Plateado": "#5a80b0",
    "Negro mate": "#222", "Dorado/Negro": "#9a7040",
}

def render_navbar(cart_count=0, page="home"):
    st.markdown(f"""
    <div class="navbar">
        <div class="navbar-inner">
            <div class="navbar-logo" style="display:flex;align-items:center;gap:0.6rem;">
                <img src="{LOGO_B64}" alt="Modo de Lujo" style="height:42px;width:42px;object-fit:contain;display:block;">
                <div style="line-height:1.1;">
                    <div style="font-family:'Cormorant Garamond',serif;color:#c9a96e;font-size:1.15rem;
                         letter-spacing:0.08em;font-weight:600;">MODO DE LUJO</div>
                    <div style="color:#777;font-size:0.55rem;letter-spacing:0.25em;">TIENDA DE MODA</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_navbar_links(go_fn, cart_count=0):
    """Fila de navegación funcional (botones reales, estilo texto) debajo de la barra visual."""
    with st.container(key="navlinks_box"):
        cols = st.columns([1, 1, 1.3, 1, 1, 0.2, 1, 1, 1.4])
        labels = [("Mujer", "Mujer"), ("Hombre", "Hombre"), ("Accesorios", "Accesorios"),
                  ("Calzado", "Calzado"), ("Ofertas", "Ofertas")]
        for i, (label, cat) in enumerate(labels):
            with cols[i]:
                if st.button(label, key=f"navlink_{cat}", use_container_width=True):
                    st.session_state._pending_cat_filter = "Todas" if cat == "Ofertas" else cat
                    st.session_state.only_on_sale = (cat == "Ofertas")
                    go_fn("shop")
        with cols[6]:
            if st.button("Buscar", key="navlink_search", use_container_width=True):
                go_fn("shop")
        with cols[7]:
            if st.button("Wishlist", key="navlink_wishlist", use_container_width=True):
                go_fn("wishlist")
        with cols[8]:
            if st.button(f"Carrito ({cart_count})", key="navlink_cart", use_container_width=True):
                go_fn("cart")

def render_promo_banner():
    st.markdown("""
    <div class="promo-banner">
        ENVÍO GRATIS EN PEDIDOS +$1,500 &nbsp;·&nbsp; CÓDIGO: BIENVENIDO10 — 10% EN TU PRIMERA COMPRA &nbsp;·&nbsp; DEVOLUCIONES GRATUITAS 30 DÍAS
    </div>
    """, unsafe_allow_html=True)

def render_marquee():
    items = ["NUEVA COLECCIÓN SS25", "ENVÍO EXPRESS DISPONIBLE", "DISEÑO PREMIUM", "MATERIALES SUSTENTABLES",
             "DEVOLUCIONES GRATUITAS", "PAGO SEGURO 256-BIT SSL", "ATENCIÓN 24/7"] * 4
    track = " &nbsp;·&nbsp; ".join(items)
    st.markdown(f"""
    <div class="marquee-wrap">
        <div class="marquee-track">{track}</div>
    </div>
    """, unsafe_allow_html=True)

def render_section_header(eyebrow, title, subtitle=None):
    sub_html = f'<p style="font-size:0.9rem;color:#888;margin-top:1rem;max-width:500px;margin-inline:auto;line-height:1.7;">{subtitle}</p>' if subtitle else ""
    st.markdown(f"""
    <div class="section-header">
        <div class="section-eyebrow">{eyebrow}</div>
        <div class="section-title">{title}</div>
        <div class="section-line"></div>
        <div class="section-sub">{sub_html}</div>
    </div>
    """, unsafe_allow_html=True)

def _is_url(s):
    return s and (s.startswith('http://') or s.startswith('https://'))

def render_product_card(product, key_prefix=""):
    sizes = product.get('sizes', '').split(',') if product.get('sizes') else ['S', 'M', 'L']
    colors = product.get('colors', '').split(',') if product.get('colors') else ['Negro']
    stars = "★" * int(round(product.get('rating', 4.5))) + "☆" * (5 - int(round(product.get('rating', 4.5))))

    badges = []
    if product.get('new_arrival'): badges.append('<span class="product-badge badge-new">NUEVO</span>')
    if product.get('on_sale'): badges.append('<span class="product-badge badge-sale">OFERTA</span>')
    elif product.get('featured'): badges.append('<span class="product-badge badge-featured">DESTACADO</span>')

    badge_html = " ".join(badges)
    price_html = f'<div class="price-current">${product["price"]:,.0f}</div>'
    if product.get('original_price'):
        save_pct = int((1 - product['price'] / product['original_price']) * 100)
        price_html += f'<div class="price-original">${product["original_price"]:,.0f}</div>'
        price_html += f'<div class="price-save">−{save_pct}%</div>'

    img_val = product.get('images', '')
    if _is_url(img_val):
        img_html = f'<img src="{img_val}" alt="{product["name"]}">'
    else:
        img_html = f'<div class="product-emoji">{img_val}</div>' if img_val else '<div class="product-placeholder"></div>'

    st.markdown(f"""
    <div class="product-card">
        <div class="product-image-wrap" style="overflow:hidden;background:#f5f0e8;height:280px;position:relative;">
            <div class="badge-row">{badge_html}</div>
            {img_html}
        </div>
        <div class="product-info">
            <div class="product-brand">{product.get('brand','LUXE')}</div>
            <div class="product-name">{product['name']}</div>
            <div class="product-rating">{stars} <span style="color:#aaa;font-size:0.7rem;">({product.get('reviews',0)})</span></div>
            <div class="product-price">{price_html}</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_hero():
    st.markdown("""
    <div class="hero" style="background:linear-gradient(to right, rgba(10,10,10,0.92) 45%, rgba(10,10,10,0.3) 100%), url('https://images.unsplash.com/photo-1558618666-fcd25c85cd64?w=1400&q=80') center/cover no-repeat;">
        <div class="hero-content">
            <div class="hero-eyebrow">Colección Primavera / Verano 2025</div>
            <h1 class="hero-title">
                La elegancia<br>es un <em>arte</em><br>de vivir
            </h1>
            <p class="hero-desc">
                Piezas cuidadosamente seleccionadas para la mujer y el hombre que comprenden que
                la moda es expresión, no tendencia. Tejidos premium, diseño atemporal.
            </p>
        </div>
        <div class="hero-badge">
            <div class="hero-badge-inner">25</div>
            <div class="hero-badge-text">SS · 2025</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

def render_footer(go_fn=None, go_info_fn=None):
    st.markdown(f"""
    <div class="footer">
        <div class="footer-grid">
            <div>
                <div class="footer-logo"><img src="{LOGO_B64}" alt="Modo de Lujo" style="height:60px;width:60px;object-fit:contain;display:block;margin-bottom:0.5rem;"></div>
                <p class="footer-desc">Moda premium con conciencia. Cada pieza es una inversión en estilo, calidad y sostenibilidad.</p>
                <div style="margin-top:1.2rem;display:flex;gap:0.9rem;">
                    <a href="https://facebook.com" target="_blank" rel="noopener" class="social-link" style="color:#888;">{ICON_FACEBOOK} Facebook</a>
                    <a href="https://instagram.com" target="_blank" rel="noopener" class="social-link" style="color:#888;">{ICON_INSTAGRAM} Instagram</a>
                    <a href="https://pinterest.com" target="_blank" rel="noopener" class="social-link" style="color:#888;">{ICON_PINTEREST} Pinterest</a>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    if go_fn is None or go_info_fn is None:
        return

    with st.container(key="footer_links_box"):
        f1, f2, f3, f4 = st.columns([2, 1, 1, 1])
        with f1:
            st.markdown('<div class="footer-col-title">&nbsp;</div>', unsafe_allow_html=True)
        with f2:
            st.markdown('<div class="footer-col-title">COLECCIONES</div>', unsafe_allow_html=True)
            for label, cat in [("Mujer", "Mujer"), ("Hombre", "Hombre"), ("Accesorios", "Accesorios"),
                                ("Calzado", "Calzado"), ("Nuevas Llegadas", "Todas"), ("Sale", "Todas")]:
                if st.button(label, key=f"footer_cat_{label}", use_container_width=True):
                    st.session_state._pending_cat_filter = cat
                    st.session_state.only_on_sale = (label == "Sale")
                    go_fn("shop")
        with f3:
            st.markdown('<div class="footer-col-title">AYUDA</div>', unsafe_allow_html=True)
            help_items = [
                ("Seguir Pedido", "Seguir Pedido", "Ingresa a 'Mis Pedidos' desde el menú lateral para ver el estado y el historial de tus compras en tiempo real."),
                ("Devoluciones", "Devoluciones", "Tienes 30 días desde la entrega para devolver tu pedido sin costo. Contáctanos desde 'Mis Pedidos' para iniciar el proceso."),
                ("Tallas & Medidas", "Guía de Tallas", "Cada producto incluye una guía de tallas en su página de detalle, en la pestaña 'Guía de Tallas'."),
                ("Cuidado de Prendas", "Cuidado de Prendas", "Recomendamos lavado en frío y secado a la sombra para preservar la calidad de los tejidos premium."),
                ("FAQ", "Preguntas Frecuentes", "Encuentra respuestas sobre envíos, pagos, tallas y devoluciones. Si no resolvimos tu duda, escríbenos a contacto@mododelujo.com."),
                ("Contacto", "Contacto", "Escríbenos a contacto@mododelujo.com o por WhatsApp al +52 55 0000 0000. Horario de atención: Lunes a Viernes, 9am–6pm."),
            ]
            for label, title, content in help_items:
                if st.button(label, key=f"footer_help_{label}", use_container_width=True):
                    go_info_fn(title, content)
        with f4:
            st.markdown('<div class="footer-col-title">EMPRESA</div>', unsafe_allow_html=True)
            company_items = [
                ("Nuestra Historia", "Nuestra Historia", "Modo de Lujo nació en 2024 con la misión de ofrecer moda premium accesible, combinando diseño atemporal con producción responsable."),
                ("Sostenibilidad", "Sostenibilidad", "Trabajamos con talleres certificados y materiales de origen responsable, reduciendo el impacto ambiental en cada colección."),
                ("Prensa", "Prensa", "Para solicitudes de prensa y medios, contáctanos en prensa@mododelujo.com."),
                ("Afiliados", "Programa de Afiliados", "Únete a nuestro programa de afiliados y gana comisión por cada venta referida. Escríbenos a afiliados@mododelujo.com para más información."),
                ("Privacidad", "Aviso de Privacidad", "Protegemos tus datos personales conforme a la legislación vigente. No compartimos tu información con terceros sin tu consentimiento."),
                ("Términos", "Términos y Condiciones", "Al usar Modo de Lujo aceptas nuestras políticas de compra, envío y devolución. Los precios incluyen impuestos aplicables."),
            ]
            for label, title, content in company_items:
                if st.button(label, key=f"footer_co_{label}", use_container_width=True):
                    go_info_fn(title, content)

    st.markdown(f"""
    <div class="footer-bottom-text">© 2025 MODO DE LUJO — Todos los derechos reservados ·
        Pago 100% Seguro · SSL 256-bit · PCI DSS Compliant</div>
    """, unsafe_allow_html=True)

def render_stars(rating):
    full = int(rating)
    return "★" * full + "☆" * (5 - full)

def render_color_swatches(colors_str, key):
    colors = [c.strip() for c in colors_str.split(',')]
    selected = st.session_state.get(f'color_{key}', colors[0])
    cols = st.columns(min(len(colors), 8))
    for i, color in enumerate(colors):
        hex_color = COLOR_MAP.get(color, "#aaaaaa")
        with cols[i % 8]:
            label = "●" if color == selected else "○"
            st.markdown(f"""
            <div title="{color}" style="
                width:28px;height:28px;border-radius:50%;
                background:{hex_color};
                border: 2px solid {'#c9a96e' if color == selected else '#ddd'};
                margin:2px;cursor:pointer;
                box-shadow: {'0 0 0 2px #c9a96e' if color == selected else 'none'};
            "></div>
            """, unsafe_allow_html=True)
    return selected

def badge(text, style="gold"):
    styles = {
        "gold": "background:#c9a96e;color:#0a0a0a",
        "dark": "background:#0a0a0a;color:#c9a96e",
        "red": "background:#9b2335;color:white",
        "green": "background:#4a7c59;color:white",
    }
    css = styles.get(style, styles["gold"])
    return f'<span style="padding:3px 10px;font-size:0.62rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;{css}">{text}</span>'

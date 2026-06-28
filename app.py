import streamlit as st
import uuid
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from database import (init_database, get_products, get_product, add_to_cart,
                       get_cart, update_cart_quantity, get_cart_count,
                       toggle_wishlist, get_wishlist, is_in_wishlist,
                       create_order, get_order, validate_discount, get_reviews)
from styles import get_styles
from components import (render_navbar, render_navbar_links, render_promo_banner, render_marquee,
                        render_section_header, render_product_card, render_hero,
                        render_footer, render_stars, badge, COLOR_MAP)
from logo_b64 import LOGO_B64
from icons import (ICON_TRUCK, ICON_REFRESH, ICON_LOCK, ICON_DIAMOND, ICON_PACKAGE,
                    ICON_HOME, ICON_CHECK_C)

st.set_page_config(
    page_title="MODO DE LUJO — Tienda de Moda Premium",
    page_icon="M",
    layout="wide",
    initial_sidebar_state="collapsed",
)
@st.cache_resource(show_spinner=False)
def _init_db_once():
    init_database()
    return True

_init_db_once()
st.markdown(get_styles(), unsafe_allow_html=True)

if 'session_id' not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())
if 'page' not in st.session_state:
    st.session_state.page = 'home'
if 'selected_product' not in st.session_state:
    st.session_state.selected_product = None
if 'cart_msg' not in st.session_state:
    st.session_state.cart_msg = None
if 'order_number' not in st.session_state:
    st.session_state.order_number = None
if 'discount_code_data' not in st.session_state:
    st.session_state.discount_code_data = None

if st.session_state.get('_pending_cat_filter') is not None:
    st.session_state.cat_filter = st.session_state.pop('_pending_cat_filter')
if st.session_state.get('_pending_sort_opt') is not None:
    st.session_state.sort_opt = st.session_state.pop('_pending_sort_opt')
if st.session_state.get('_clear_search_pending'):
    st.session_state.search_q = ''
    st.session_state._clear_search_pending = False

SID = st.session_state.session_id

def go(page, product_id=None):
    st.session_state.page = page
    if product_id: st.session_state.selected_product = product_id
    st.rerun()

def go_info(title, content):
    st.session_state.page = "info"
    st.session_state.info_title = title
    st.session_state.info_content = content
    st.rerun()

cart_count = get_cart_count(SID)

with st.sidebar:
    st.markdown(f"""
    <div style="padding:1.5rem 0 1rem; text-align:center;">
        <img src="{LOGO_B64}" alt="Modo de Lujo" style="height:90px;width:auto;object-fit:contain;display:block;margin:0 auto;">
        <div style="font-size:0.6rem;letter-spacing:0.3em;color:#555;margin-top:0.5rem;">FASHION STORE</div>
    </div>
    <hr style="border-color:#1a1a1a;margin:0 0 1.5rem;">
    """, unsafe_allow_html=True)

    pages = [
        ("Inicio", "home"),
        ("Tienda", "shop"),
        ("Carrito", "cart"),
        ("Wishlist", "wishlist"),
        ("Mis Pedidos", "orders"),
    ]
    for label, page_key in pages:
        count_label = f" ({cart_count})" if page_key == "cart" and cart_count > 0 else ""
        if st.button(f"{label}{count_label}", key=f"nav_{page_key}",
                     use_container_width=True):
            go(page_key)

    st.markdown("<hr style='border-color:#1a1a1a;margin:1.5rem 0'>", unsafe_allow_html=True)

    if st.session_state.page == "shop":
        st.markdown("""<div style="font-size:0.65rem;font-weight:600;letter-spacing:0.2em;
                     text-transform:uppercase;color:#c9a96e;margin-bottom:1rem;">FILTROS</div>""",
                    unsafe_allow_html=True)
        cat_filter = st.selectbox("Categoría", ["Todas", "Mujer", "Hombre", "Accesorios", "Calzado"],
                                  key="cat_filter")
        sort_opt = st.selectbox("Ordenar por", ["Destacados", "Precio: menor a mayor",
                                                  "Precio: mayor a menor", "Más valorados", "Nuevas llegadas"],
                                key="sort_opt")
        price_range = st.slider("Precio máximo ($)", 0, 15000, 15000, 100, key="price_range")
        if st.button("Aplicar Filtros", use_container_width=True):
            st.rerun()

    st.markdown("""
    <div style="position:absolute;bottom:2rem;left:0;right:0;text-align:center;
         font-size:0.6rem;color:#333;letter-spacing:0.15em;padding:1rem;">
        PAGO SEGURO SSL<br>
        <span style="color:#555;">© 2025 MODO DE LUJO</span>
    </div>
    """, unsafe_allow_html=True)

if st.session_state.page == "home":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)

    render_hero()
    st.markdown("""
    <div style="text-align:center;margin:1.5rem 0;">
        <p style="font-size:0.7rem;color:#888;letter-spacing:0.25em;text-transform:uppercase;">
            Scroll para explorar la colección
        </p>
    </div>
    """, unsafe_allow_html=True)

    col_hero1, col_hero2 = st.columns([1, 1])
    with col_hero1:
        if st.button("EXPLORAR COLECCIÓN", use_container_width=True, key="hero_shop"):
            go("shop")
    with col_hero2:
        if st.button("VER NUEVAS LLEGADAS", use_container_width=True, key="hero_new"):
            st.session_state.cat_filter = "Todas"
            st.session_state.only_on_sale = False
            go("shop")

    render_marquee()

    st.markdown("""
    <div class="section-header">
        <div class="section-eyebrow">Explorar por categoría</div>
        <div class="section-title">Curar tu estilo</div>
        <div class="section-line"></div>
    </div>
    """, unsafe_allow_html=True)

    cat_cols = st.columns(4)
    categories = [
        ("https://images.unsplash.com/photo-1487412720507-e7ab37603c6f?w=400&q=80", "Mujer", "Vestidos · Blazers · Pantalones", "#f9f5ef"),
        ("https://images.unsplash.com/photo-1617127365659-c47fa864d8bc?w=400&q=80", "Hombre", "Camisas · Trajes · Casualwear", "#f5f5f5"),
        ("https://images.unsplash.com/photo-1567744875520-cf9c27fbb53b?w=400&q=80", "Accesorios", "Bolsos · Relojes · Joyería", "#fdf8ef"),
        ("https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=400&q=80", "Calzado", "Sneakers · Botines · Sandalias", "#f5f0f5"),
    ]
    for i, (img_url, cat, desc, bg) in enumerate(categories):
        with cat_cols[i]:
            st.markdown(f"""
            <div class="category-tile" style="background:{bg};">
                <div class="category-tile-img">
                    <img src="{img_url}" alt="{cat}">
                </div>
                <div style="padding:1.5rem 1rem;">
                    <div style="font-family:'Cormorant Garamond',serif;font-size:1.4rem;
                         font-weight:500;color:#0a0a0a;margin-bottom:0.4rem;">{cat}</div>
                    <div style="font-size:0.7rem;color:#888;letter-spacing:0.05em;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button(f"Ver {cat}", key=f"cat_{cat}", use_container_width=True):
                st.session_state.cat_filter = cat
                st.session_state.only_on_sale = False
                go("shop")

    render_section_header("Lo más deseado", "Piezas Destacadas",
                           "Una selección de nuestras piezas más exclusivas, elegidas por nuestro equipo editorial.")
    featured = get_products(featured=True, limit=4)
    if featured:
        prod_cols = st.columns(4)
        for i, prod in enumerate(featured[:4]):
            with prod_cols[i]:
                render_product_card(prod, f"feat_{i}")
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("Ver más", key=f"view_feat_{prod['id']}", use_container_width=True):
                        go("product", prod['id'])
                with col_b:
                    if st.button("Añadir", key=f"cart_feat_{prod['id']}", use_container_width=True):
                        sizes = prod.get('sizes','S,M,L').split(',')
                        colors = prod.get('colors','Negro').split(',')
                        add_to_cart(SID, prod['id'], sizes[0].strip(), colors[0].strip(), 1)
                        st.success(f"{prod['name']} añadido al carrito")
                        st.rerun()

    render_section_header("Recién llegado", "Nuevas Llegadas")
    new_products = get_products(new_arrival=True, limit=4)
    if new_products:
        new_cols = st.columns(4)
        for i, prod in enumerate(new_products[:4]):
            with new_cols[i]:
                render_product_card(prod, f"new_{i}")
                if st.button("Añadir al carrito", key=f"cart_new_{prod['id']}", use_container_width=True):
                    sizes = prod.get('sizes','S,M,L').split(',')
                    colors = prod.get('colors','Negro').split(',')
                    add_to_cart(SID, prod['id'], sizes[0].strip(), colors[0].strip(), 1)
                    st.success(f"{prod['name']} añadido")
                    st.rerun()

    st.markdown("""
    <div style="background:linear-gradient(135deg,#0a0a0a 0%,#1a1208 100%);
         padding:4rem;text-align:center;margin:3rem 0;position:relative;overflow:hidden;">
        <div style="position:absolute;top:0;left:0;right:0;bottom:0;
             background:radial-gradient(ellipse at center, rgba(201,169,110,0.15) 0%, transparent 70%);"></div>
        <div style="position:relative;z-index:1;">
            <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.5em;
                 text-transform:uppercase;color:#c9a96e;margin-bottom:1rem;">OFERTA ESPECIAL</div>
            <div style="font-family:'Cormorant Garamond',serif;font-size:3rem;font-weight:300;
                 color:#fafaf8;margin-bottom:0.5rem;">Hasta <em style="color:#c9a96e;">40% OFF</em></div>
            <div style="font-size:0.9rem;color:#666;margin-bottom:2rem;letter-spacing:0.05em;">
                En piezas seleccionadas de la temporada anterior
            </div>
            <div style="font-family:'Montserrat',sans-serif;font-size:0.8rem;font-weight:700;
                 letter-spacing:0.2em;color:#c9a96e;background:rgba(201,169,110,0.1);
                 display:inline-block;padding:0.5rem 2rem;border:1px solid #c9a96e;">
                CÓDIGO: LUXE20
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    col_sale1, col_sale2, col_sale3 = st.columns([1,1,1])
    with col_sale2:
        if st.button("VER TODAS LAS OFERTAS", use_container_width=True, key="see_sales"):
            st.session_state.only_on_sale = True
            go("shop")

    sale_products = get_products(on_sale=True, limit=4)
    if sale_products:
        sale_cols = st.columns(4)
        for i, prod in enumerate(sale_products[:4]):
            with sale_cols[i]:
                render_product_card(prod, f"sale_{i}")
                if st.button("Comprar ahora", key=f"buy_sale_{prod['id']}", use_container_width=True):
                    go("product", prod['id'])

    st.markdown(f"""
    <div style="background:#f8f5f0;padding:3rem;margin:3rem 0;border:1px solid #ece8e0;">
        <div style="display:grid;grid-template-columns:repeat(4,1fr);gap:2rem;max-width:900px;margin:0 auto;text-align:center;">
            <div>
                <div style="color:#c9a96e;margin-bottom:0.8rem;display:flex;justify-content:center;">{ICON_TRUCK.replace('width="20" height="20"', 'width="34" height="34"')}</div>
                <div style="font-size:0.72rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;
                     margin-bottom:0.3rem;">Envío Gratis</div>
                <div style="font-size:0.75rem;color:#888;">En pedidos +$1,500 MXN</div>
            </div>
            <div>
                <div style="color:#c9a96e;margin-bottom:0.8rem;display:flex;justify-content:center;">{ICON_REFRESH.replace('width="20" height="20"', 'width="34" height="34"')}</div>
                <div style="font-size:0.72rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;
                     margin-bottom:0.3rem;">Devoluciones</div>
                <div style="font-size:0.75rem;color:#888;">30 días sin costo</div>
            </div>
            <div>
                <div style="color:#c9a96e;margin-bottom:0.8rem;display:flex;justify-content:center;">{ICON_LOCK.replace('width="20" height="20"', 'width="34" height="34"')}</div>
                <div style="font-size:0.72rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;
                     margin-bottom:0.3rem;">Pago Seguro</div>
                <div style="font-size:0.75rem;color:#888;">SSL 256-bit · PCI DSS</div>
            </div>
            <div>
                <div style="color:#c9a96e;margin-bottom:0.8rem;display:flex;justify-content:center;">{ICON_DIAMOND.replace('width="20" height="20"', 'width="34" height="34"')}</div>
                <div style="font-size:0.72rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;
                     margin-bottom:0.3rem;">Calidad Premium</div>
                <div style="font-size:0.75rem;color:#888;">Materiales certificados</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    render_footer(go, go_info)

elif st.session_state.page == "shop":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)

    cat = st.session_state.get('cat_filter', 'Todas')
    sort = st.session_state.get('sort_opt', 'Destacados')
    max_price = st.session_state.get('price_range', 15000)
    search_q = st.session_state.get('search_q', '')
    if search_q is None:
        search_q = ''

    st.markdown(f"""
    <div style="padding:3rem 0 1rem;border-bottom:1px solid #ece8e0;margin-bottom:2rem;">
        <div style="font-size:0.65rem;font-weight:600;letter-spacing:0.3em;
             text-transform:uppercase;color:#c9a96e;margin-bottom:0.5rem;">Colección 2025</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.8rem;font-weight:300;
             color:#0a0a0a;">{cat if cat != 'Todas' else 'Todo el Catálogo'}</div>
    </div>
    """, unsafe_allow_html=True)

    search_col, search_btn_col, clear_col = st.columns([4, 1, 1])
    with search_col:
        search_q = st.text_input("Buscar productos", value=search_q, key="search_q",
                                  placeholder="Ej: vestido seda, blazer camel...",
                                  label_visibility="collapsed")
    with search_btn_col:
        if st.button("Buscar", use_container_width=True, key="do_search"):
            st.rerun()
    with clear_col:
        if st.button("Limpiar búsqueda", use_container_width=True, key="clear_search"):
            st.session_state._clear_search_pending = True
            st.rerun()

    category_arg = None if cat == "Todas" else cat
    products = get_products(category=category_arg, search=search_q if search_q else None)
    products = [p for p in products if p['price'] <= max_price]
    if st.session_state.get('only_on_sale'):
        products = [p for p in products if p.get('on_sale')]

    if sort == "Precio: menor a mayor":
        products.sort(key=lambda x: x['price'])
    elif sort == "Precio: mayor a menor":
        products.sort(key=lambda x: x['price'], reverse=True)
    elif sort == "Más valorados":
        products.sort(key=lambda x: x.get('rating', 0), reverse=True)
    elif sort == "Nuevas llegadas":
        products = [p for p in products if p.get('new_arrival')] + [p for p in products if not p.get('new_arrival')]

    _cat_txt = f'en <strong>{cat}</strong>' if cat != 'Todas' else ''
    _search_txt = f'· Búsqueda: <em>"{search_q}"</em>' if search_q else ''
    st.markdown(f"""
    <div style="font-size:0.75rem;color:#888;letter-spacing:0.1em;margin-bottom:1.5rem;">
        {len(products)} productos encontrados {_cat_txt} {_search_txt}
    </div>
    """, unsafe_allow_html=True)

    if not products:
        st.markdown("""
        <div style="text-align:center;padding:5rem 0;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:1.8rem;margin-bottom:0.5rem;">
                Sin resultados</div>
            <div style="font-size:0.85rem;color:#888;">
                Intenta cambiar los filtros o busca con otros términos.</div>
        </div>
        """, unsafe_allow_html=True)
    else:
        cols_per_row = 3
        rows = [products[i:i+cols_per_row] for i in range(0, len(products), cols_per_row)]
        for row in rows:
            cols = st.columns(cols_per_row)
            for i, prod in enumerate(row):
                with cols[i]:
                    render_product_card(prod, f"shop_{prod['id']}")
                    btn_col1, btn_col2, btn_col3 = st.columns([1.4, 1, 1])
                    with btn_col1:
                        if st.button("Ver detalles", key=f"view_{prod['id']}", use_container_width=True):
                            go("product", prod['id'])
                    with btn_col2:
                        if st.button("Carrito", key=f"cart_shop_{prod['id']}", use_container_width=True,
                                     help="Añadir al carrito"):
                            sizes = prod.get('sizes','S,M,L').split(',')
                            colors = prod.get('colors','Negro').split(',')
                            add_to_cart(SID, prod['id'], sizes[0].strip(), colors[0].strip(), 1)
                            st.success("Añadido al carrito")
                            st.rerun()
                    with btn_col3:
                        in_wl = is_in_wishlist(SID, prod['id'])
                        wl_label = "Guardado" if in_wl else "Guardar"
                        if st.button(wl_label, key=f"wish_{prod['id']}", use_container_width=True,
                                     help="Wishlist"):
                            toggle_wishlist(SID, prod['id'])
                            st.rerun()

    render_footer(go, go_info)

elif st.session_state.page == "product":
    prod = get_product(st.session_state.selected_product)
    if not prod:
        st.error("Producto no encontrado")
        if st.button("← Volver a la tienda"):
            go("shop")
    else:
        render_promo_banner()
        render_navbar(cart_count)
        render_navbar_links(go, cart_count)

        st.markdown(f"""
        <div style="padding:1rem 0;font-size:0.72rem;color:#888;letter-spacing:0.1em;">
            Inicio &nbsp;›&nbsp; {prod['category']} &nbsp;›&nbsp; {prod.get('subcategory','')} &nbsp;›&nbsp;
            <strong style="color:#0a0a0a;">{prod['name']}</strong>
        </div>
        """, unsafe_allow_html=True)

        back_col, _ = st.columns([1, 5])
        with back_col:
            if st.button("← Volver", key="back_btn"):
                go("shop")

        left_col, right_col = st.columns([1, 1], gap="large")
        with left_col:
            _img = prod.get('images', '')
            _is_img_url = _img and (_img.startswith('http://') or _img.startswith('https://'))
            if _is_img_url:
                _main_img_html = f'<img src="{_img}" alt="{prod["name"]}" style="width:100%;height:100%;object-fit:cover;display:block;">'
                _thumb_html = f'<img src="{_img}" alt="" style="width:100%;height:100%;object-fit:cover;display:block;">'
            else:
                _main_img_html = '<div class="product-placeholder" style="width:100%;height:100%;"></div>'
                _thumb_html = '<div class="product-placeholder" style="width:100%;height:100%;"></div>'

            _badges_html = "".join([
                badge('NUEVO', 'dark') if prod.get('new_arrival') else '',
                badge('OFERTA', 'red') if prod.get('on_sale') else '',
                badge('PREMIUM', 'gold') if prod.get('featured') else '',
            ])
            st.markdown(f"""
            <div style="background:#f5f0e8;height:520px;display:flex;align-items:center;
                 justify-content:center;border:1px solid #ece8e0;position:relative;overflow:hidden;">
                {_main_img_html}
                <div style="position:absolute;top:16px;left:16px;">{_badges_html}</div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
            <div style="display:flex;gap:0.5rem;margin-top:0.75rem;">
                <div style="flex:1;background:#f5f0e8;height:90px;overflow:hidden;border:2px solid #c9a96e;">{_thumb_html}</div>
                <div style="flex:1;background:#f0eee9;height:90px;overflow:hidden;border:1px solid #ece8e0;opacity:0.75;">{_thumb_html}</div>
                <div style="flex:1;background:#ece9e3;height:90px;overflow:hidden;border:1px solid #ece8e0;opacity:0.5;">{_thumb_html}</div>
                <div style="flex:1;background:#e8e4de;height:90px;overflow:hidden;border:1px solid #ece8e0;opacity:0.3;">{_thumb_html}</div>
            </div>
            """, unsafe_allow_html=True)

        with right_col:
            st.markdown(f"""
            <div class="detail-brand">{prod.get('brand','LUXE')} &nbsp;·&nbsp; {prod.get('subcategory','')}</div>
            <div class="detail-name">{prod['name']}</div>
            <div style="display:flex;align-items:center;gap:1rem;margin-bottom:1.5rem;">
                <span style="color:#c9a96e;font-size:1rem;">{render_stars(prod.get('rating',4.5))}</span>
                <span style="font-size:0.75rem;color:#888;">{prod.get('rating',4.5)} ({prod.get('reviews',0)} reseñas)</span>
            </div>
            """, unsafe_allow_html=True)

            if prod.get('original_price'):
                save_pct = int((1 - prod['price'] / prod['original_price']) * 100)
                st.markdown(f"""
                <div style="display:flex;align-items:baseline;gap:1rem;margin-bottom:2rem;">
                    <div class="detail-price">${prod['price']:,.0f}</div>
                    <div style="font-size:1rem;color:#aaa;text-decoration:line-through;">${prod['original_price']:,.0f}</div>
                    <div style="background:#9b2335;color:white;padding:3px 10px;font-size:0.65rem;
                         font-weight:700;letter-spacing:0.1em;">−{save_pct}% OFF</div>
                </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f'<div class="detail-price" style="margin-bottom:2rem;">${prod["price"]:,.0f}</div>',
                            unsafe_allow_html=True)

            st.markdown("<hr style='border-color:#ece8e0;'>", unsafe_allow_html=True)

            sizes = [s.strip() for s in prod.get('sizes', 'XS,S,M,L,XL').split(',')]
            st.markdown("""<div style="font-size:0.68rem;font-weight:700;letter-spacing:0.2em;
                         text-transform:uppercase;margin-bottom:0.8rem;">Seleccionar talla</div>""",
                        unsafe_allow_html=True)
            if 'selected_size' not in st.session_state:
                st.session_state.selected_size = sizes[0]

            size_cols = st.columns(min(len(sizes), 7))
            for i, sz in enumerate(sizes):
                with size_cols[i]:
                    is_sel = st.session_state.selected_size == sz
                    btn_style = "background:#0a0a0a;color:#c9a96e;" if is_sel else "background:white;color:#333;"
                    st.markdown(f"""
                    <div style="border:1px solid {'#c9a96e' if is_sel else '#ddd'};
                         {btn_style}
                         padding:0.5rem 0.3rem;text-align:center;
                         font-size:0.7rem;font-weight:600;letter-spacing:0.1em;
                         cursor:pointer;margin-bottom:0.5rem;">
                        {sz}
                    </div>
                    """, unsafe_allow_html=True)
                    if st.button(sz, key=f"size_{sz}_{prod['id']}", use_container_width=True):
                        st.session_state.selected_size = sz
                        st.rerun()

            colors = [c.strip() for c in prod.get('colors', 'Negro').split(',')]
            if 'selected_color' not in st.session_state:
                st.session_state.selected_color = colors[0]

            st.markdown(f"""<div style="font-size:0.68rem;font-weight:700;letter-spacing:0.2em;
                         text-transform:uppercase;margin:1.2rem 0 0.8rem;">
                         Color: <span style="font-weight:400;text-transform:none;letter-spacing:0;">
                         {st.session_state.selected_color}</span></div>""",
                        unsafe_allow_html=True)

            color_cols = st.columns(min(len(colors), 8))
            for i, color in enumerate(colors[:8]):
                hex_c = COLOR_MAP.get(color, "#aaa")
                is_sel_c = st.session_state.selected_color == color
                with color_cols[i]:
                    st.markdown(f"""
                    <div style="width:28px;height:28px;border-radius:50%;background:{hex_c};
                         border: {'3px solid #c9a96e' if is_sel_c else '2px solid #ddd'};
                         margin:2px auto;cursor:pointer;" title="{color}"></div>
                    """, unsafe_allow_html=True)
                    if st.button("", key=f"col_{color}_{prod['id']}", use_container_width=True,
                                 help=color):
                        st.session_state.selected_color = color
                        st.rerun()

            st.markdown("<hr style='border-color:#ece8e0;margin:1.5rem 0'>", unsafe_allow_html=True)

            st.markdown("""<div style="font-size:0.68rem;font-weight:700;letter-spacing:0.2em;
                         text-transform:uppercase;margin-bottom:0.8rem;">Cantidad</div>""",
                        unsafe_allow_html=True)
            qty = st.number_input("", min_value=1, max_value=10, value=1, key=f"qty_{prod['id']}", label_visibility="collapsed")

            add_col, wish_col = st.columns([3, 1])
            with add_col:
                if st.button("AÑADIR AL CARRITO", use_container_width=True, key="add_cart_detail"):
                    add_to_cart(SID, prod['id'],
                                st.session_state.selected_size,
                                st.session_state.selected_color, qty)
                    st.success(f"{prod['name']} añadido al carrito — Talla {st.session_state.selected_size} · {st.session_state.selected_color}")
                    st.rerun()
            with wish_col:
                in_wl = is_in_wishlist(SID, prod['id'])
                wl_label = "Guardado" if in_wl else "Guardar"
                if st.button(wl_label, key="wishlist_detail", use_container_width=True):
                    toggle_wishlist(SID, prod['id'])
                    st.rerun()

            if st.button("COMPRAR AHORA", use_container_width=True, key="buy_now_detail"):
                add_to_cart(SID, prod['id'],
                            st.session_state.selected_size,
                            st.session_state.selected_color, qty)
                go("cart")

            st.markdown("""
            <div style="margin-top:1.5rem;padding:1rem;background:#f8f5f0;
                 border:1px solid #ece8e0;font-size:0.75rem;color:#666;line-height:2;">
                <strong>Envío gratis</strong> en pedidos +$1,500<br>
                <strong>Devoluciones gratuitas</strong> — 30 días<br>
                <strong>Pago 100% seguro</strong> — SSL 256-bit<br>
                <strong>Entrega estimada:</strong> 3–5 días hábiles
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        tab1, tab2, tab3, tab4 = st.tabs(["DESCRIPCIÓN", "RESEÑAS", "ENVÍO Y DEVOLUCIONES", "GUÍA DE TALLAS"])

        with tab1:
            st.markdown(f"""
            <div style="padding:2rem 0;max-width:700px;">
                <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;font-weight:400;
                     margin-bottom:1rem;">Sobre esta pieza</div>
                <p style="font-size:0.9rem;line-height:1.9;color:#444;">{prod.get('description','')}</p>
                <div style="margin-top:2rem;display:grid;grid-template-columns:1fr 1fr;gap:1rem;">
                    <div>
                        <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.2em;
                             text-transform:uppercase;color:#c9a96e;margin-bottom:0.5rem;">Marca</div>
                        <div style="font-size:0.9rem;">{prod.get('brand','LUXEMODE')}</div>
                    </div>
                    <div>
                        <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.2em;
                             text-transform:uppercase;color:#c9a96e;margin-bottom:0.5rem;">Categoría</div>
                        <div style="font-size:0.9rem;">{prod.get('category','')} · {prod.get('subcategory','')}</div>
                    </div>
                    <div>
                        <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.2em;
                             text-transform:uppercase;color:#c9a96e;margin-bottom:0.5rem;">Tallas disponibles</div>
                        <div style="font-size:0.9rem;">{prod.get('sizes','')}</div>
                    </div>
                    <div>
                        <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.2em;
                             text-transform:uppercase;color:#c9a96e;margin-bottom:0.5rem;">Colores</div>
                        <div style="font-size:0.9rem;">{prod.get('colors','')}</div>
                    </div>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with tab2:
            reviews = get_reviews(prod['id'])
            st.markdown(f"""
            <div style="display:flex;align-items:center;gap:2rem;padding:1.5rem 0;border-bottom:1px solid #ece8e0;">
                <div style="text-align:center;">
                    <div style="font-family:'Cormorant Garamond',serif;font-size:4rem;font-weight:300;
                         line-height:1;">{prod.get('rating',4.5)}</div>
                    <div style="color:#c9a96e;font-size:1.2rem;">{render_stars(prod.get('rating',4.5))}</div>
                    <div style="font-size:0.72rem;color:#888;margin-top:0.3rem;">{prod.get('reviews',0)} reseñas</div>
                </div>
            </div>
            """, unsafe_allow_html=True)
            for rev in reviews:
                st.markdown(f"""
                <div style="padding:1.5rem 0;border-bottom:1px solid #f0ede8;">
                    <div style="display:flex;align-items:center;justify-content:space-between;margin-bottom:0.5rem;">
                        <div style="font-weight:600;font-size:0.85rem;">{rev['user_name']}</div>
                        <div style="color:#c9a96e;">{"★" * rev['rating']}{"☆" * (5-rev['rating'])}</div>
                    </div>
                    <div style="font-size:0.85rem;color:#555;line-height:1.6;">{rev.get('comment','')}</div>
                    <div style="font-size:0.68rem;color:#aaa;margin-top:0.5rem;">{rev.get('created_at','')[:10]}</div>
                </div>
                """, unsafe_allow_html=True)

        with tab3:
            st.markdown("""
            <div style="padding:2rem 0;display:grid;grid-template-columns:1fr 1fr;gap:3rem;max-width:800px;">
                <div>
                    <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;margin-bottom:1rem;">Envío</div>
                    <ul style="font-size:0.85rem;line-height:2.2;color:#555;padding-left:1.2rem;">
                        <li>Envío estándar (5–7 días): <strong>$150 MXN</strong></li>
                        <li>Envío express (2–3 días): <strong>$250 MXN</strong></li>
                        <li>Envío gratis en pedidos +$1,500 MXN</li>
                        <li>Envío internacional disponible</li>
                        <li>Seguimiento en tiempo real incluido</li>
                    </ul>
                </div>
                <div>
                    <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;margin-bottom:1rem;">Devoluciones</div>
                    <ul style="font-size:0.85rem;line-height:2.2;color:#555;padding-left:1.2rem;">
                        <li>30 días para devolver sin costo</li>
                        <li>Artículo debe estar sin usar</li>
                        <li>Etiquetas originales intactas</li>
                        <li>Reembolso en 5–10 días hábiles</li>
                        <li>Cambio de talla gratuito</li>
                    </ul>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with tab4:
            st.markdown("""
            <div style="padding:2rem 0;max-width:600px;">
                <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;margin-bottom:1.5rem;">Guía de Tallas</div>
                <table style="width:100%;border-collapse:collapse;font-size:0.82rem;">
                    <tr style="background:#0a0a0a;color:#c9a96e;">
                        <th style="padding:0.8rem 1rem;text-align:left;letter-spacing:0.1em;font-weight:600;">Talla</th>
                        <th style="padding:0.8rem 1rem;text-align:left;">Busto (cm)</th>
                        <th style="padding:0.8rem 1rem;text-align:left;">Cintura (cm)</th>
                        <th style="padding:0.8rem 1rem;text-align:left;">Cadera (cm)</th>
                    </tr>
                    <tr style="border-bottom:1px solid #f0ede8;"><td style="padding:0.8rem 1rem;font-weight:600;">XS</td><td style="padding:0.8rem 1rem;">80–84</td><td style="padding:0.8rem 1rem;">60–64</td><td style="padding:0.8rem 1rem;">86–90</td></tr>
                    <tr style="border-bottom:1px solid #f0ede8;background:#fdf9f5;"><td style="padding:0.8rem 1rem;font-weight:600;">S</td><td style="padding:0.8rem 1rem;">84–88</td><td style="padding:0.8rem 1rem;">64–68</td><td style="padding:0.8rem 1rem;">90–94</td></tr>
                    <tr style="border-bottom:1px solid #f0ede8;"><td style="padding:0.8rem 1rem;font-weight:600;">M</td><td style="padding:0.8rem 1rem;">88–92</td><td style="padding:0.8rem 1rem;">68–72</td><td style="padding:0.8rem 1rem;">94–98</td></tr>
                    <tr style="border-bottom:1px solid #f0ede8;background:#fdf9f5;"><td style="padding:0.8rem 1rem;font-weight:600;">L</td><td style="padding:0.8rem 1rem;">92–97</td><td style="padding:0.8rem 1rem;">72–77</td><td style="padding:0.8rem 1rem;">98–104</td></tr>
                    <tr style="border-bottom:1px solid #f0ede8;"><td style="padding:0.8rem 1rem;font-weight:600;">XL</td><td style="padding:0.8rem 1rem;">97–104</td><td style="padding:0.8rem 1rem;">77–84</td><td style="padding:0.8rem 1rem;">104–110</td></tr>
                </table>
            </div>
            """, unsafe_allow_html=True)

elif st.session_state.page == "cart":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)
    cart_items = get_cart(SID)

    st.markdown("""
    <div style="padding:2.5rem 0 1.5rem;">
        <div style="font-size:0.65rem;font-weight:600;letter-spacing:0.3em;
             text-transform:uppercase;color:#c9a96e;margin-bottom:0.3rem;">Tu selección</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.8rem;font-weight:300;">Mi Carrito</div>
    </div>
    """, unsafe_allow_html=True)

    if not cart_items:
        st.markdown(f"""
        <div style="text-align:center;padding:5rem 0;">
            <div style="width:90px;height:90px;border-radius:50%;background:#f5f0e8;
                 display:flex;align-items:center;justify-content:center;margin:0 auto 1.5rem;
                 border:1px solid #ece8e0;color:#c9a96e;">{ICON_PACKAGE.replace('width="20" height="20"', 'width="40" height="40"')}</div>
            <div style="font-family:'Cormorant Garamond',serif;font-size:2rem;margin-bottom:0.5rem;">
                Tu carrito está vacío</div>
            <div style="font-size:0.85rem;color:#888;">Explora nuestra colección y encuentra tu pieza perfecta.</div>
        </div>
        """, unsafe_allow_html=True)
        col_e1, col_e2, col_e3 = st.columns([1,1,1])
        with col_e2:
            if st.button("EXPLORAR TIENDA", use_container_width=True, key="empty_shop"):
                go("shop")
    else:
        cart_col, summary_col = st.columns([3, 2], gap="large")
        with cart_col:
            st.markdown(f"""<div style="font-size:0.75rem;color:#888;margin-bottom:1.5rem;
                         letter-spacing:0.1em;">{len(cart_items)} artículo(s) en tu carrito</div>""",
                        unsafe_allow_html=True)
            for item in cart_items:
                _cimg = item.get('images', '')
                _cimg_is_url = _cimg and (_cimg.startswith('http://') or _cimg.startswith('https://'))
                if _cimg_is_url:
                    _cimg_html = f'<img src="{_cimg}" alt="{item["name"]}" style="width:80px;height:80px;object-fit:cover;border-radius:4px;display:block;">'
                else:
                    _cimg_html = '<div class="product-placeholder" style="width:100%;height:100%;"></div>' if not _cimg else f'<img src="{_cimg}" style="width:100%;height:100%;object-fit:cover;">' 

                st.markdown(f"""
                <div class="cart-item">
                    {_cimg_html}
                    <div class="cart-item-info">
                        <div class="cart-item-name">{item['name']}</div>
                        <div class="cart-item-meta">
                            {item.get('brand','')} &nbsp;·&nbsp; Talla {item.get('size','')} &nbsp;·&nbsp; {item.get('color','')}
                        </div>
                        <div style="margin-top:0.5rem;font-family:'Cormorant Garamond',serif;
                             font-size:1.2rem;color:#c9a96e;">${item['price']:,.0f}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)

                q_col1, q_col2, q_col3, q_col4 = st.columns([1,1,1,2])
                with q_col1:
                    if st.button("−", key=f"dec_{item['id']}", use_container_width=True):
                        update_cart_quantity(item['id'], item['quantity'] - 1)
                        st.rerun()
                with q_col2:
                    st.markdown(f"""<div style="text-align:center;padding:0.4rem;font-weight:700;
                                border:1px solid #ddd;">{item['quantity']}</div>""",
                                unsafe_allow_html=True)
                with q_col3:
                    if st.button("+", key=f"inc_{item['id']}", use_container_width=True):
                        update_cart_quantity(item['id'], item['quantity'] + 1)
                        st.rerun()
                with q_col4:
                    if st.button("Eliminar", key=f"del_{item['id']}", use_container_width=True):
                        update_cart_quantity(item['id'], 0)
                        st.rerun()

        with summary_col:
            subtotal = sum(i['price'] * i['quantity'] for i in cart_items)
            shipping = 0 if subtotal >= 1500 else 150
            discount_amount = 0
            discount_info = st.session_state.discount_code_data

            if discount_info:
                if discount_info['discount_type'] == 'percentage':
                    discount_amount = subtotal * (discount_info['discount_value'] / 100)
                elif discount_info['discount_type'] == 'shipping':
                    discount_amount = shipping
                    shipping = 0

            total = subtotal + shipping - discount_amount

            st.markdown("""
            <div class="summary-box">
                <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;font-weight:500;
                     margin-bottom:1.5rem;padding-bottom:1rem;border-bottom:1px solid #e0d8c8;">
                    Resumen de compra
                </div>
            """, unsafe_allow_html=True)

            st.markdown(f"""
                <div class="summary-row">
                    <span>Subtotal</span><span>${subtotal:,.0f}</span>
                </div>
                <div class="summary-row">
                    <span>Envío</span><span>{'GRATIS' if shipping == 0 else f'${shipping:,.0f}'}</span>
                </div>
            """, unsafe_allow_html=True)

            if discount_amount > 0:
                st.markdown(f"""
                <div class="summary-row" style="color:#4a7c59;">
                    <span>Descuento ({discount_info['code']})</span><span>−${discount_amount:,.0f}</span>
                </div>
                """, unsafe_allow_html=True)

            st.markdown(f"""
                <div class="summary-total">
                    <span>Total</span><span>${total:,.0f}</span>
                </div>
            </div>
            """, unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            disc_col1, disc_col2 = st.columns([3,1])
            with disc_col1:
                disc_input = st.text_input("Código de descuento", placeholder="Ej: BIENVENIDO10",
                                           key="disc_input_field", label_visibility="collapsed")
            with disc_col2:
                if st.button("Aplicar", key="apply_disc", use_container_width=True):
                    if disc_input:
                        d, msg = validate_discount(disc_input, subtotal)
                        if d:
                            st.session_state.discount_code_data = d
                            st.success(f"Código aplicado: {disc_input.upper()}")
                            st.rerun()
                        else:
                            st.error(msg)

            if shipping == 0 and subtotal >= 1500:
                st.markdown("""<div class="success-box">¡Felicitaciones! Tu pedido califica para envío gratis.</div>""",
                            unsafe_allow_html=True)
            elif subtotal < 1500:
                falta = 1500 - subtotal
                st.markdown(f"""<div class="info-box">Agrega ${falta:,.0f} más para obtener <strong>envío gratis</strong>.</div>""",
                            unsafe_allow_html=True)

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("PROCEDER AL PAGO", use_container_width=True, key="checkout_btn"):
                st.session_state.cart_subtotal = subtotal
                st.session_state.cart_shipping = shipping
                st.session_state.cart_discount = discount_amount
                st.session_state.cart_total = total
                go("checkout")

            st.markdown("<br>", unsafe_allow_html=True)
            if st.button("← Seguir comprando", use_container_width=True, key="continue_shopping"):
                go("shop")

            st.markdown("""
            <div style="text-align:center;margin-top:1.5rem;">
                <div style="font-size:0.62rem;color:#aaa;letter-spacing:0.15em;margin-bottom:0.5rem;">MÉTODOS DE PAGO ACEPTADOS</div>
                <div style="font-size:0.7rem;letter-spacing:0.2em;color:#888;text-transform:uppercase;">VISA · MASTERCARD · SPEI · APPLE PAY</div>
                <div style="font-size:0.62rem;color:#aaa;margin-top:0.5rem;">
                    Visa · Mastercard · OXXO · SPEI · Apple Pay
                </div>
            </div>
            """, unsafe_allow_html=True)

elif st.session_state.page == "checkout":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)
    cart_items = get_cart(SID)

    if not cart_items:
        st.warning("Tu carrito está vacío")
        go("shop")

    st.markdown("""
    <div style="padding:2.5rem 0 1.5rem;">
        <div style="font-size:0.65rem;font-weight:600;letter-spacing:0.3em;
             text-transform:uppercase;color:#c9a96e;margin-bottom:0.3rem;">Último paso</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.8rem;font-weight:300;">Finalizar Compra</div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="display:flex;align-items:center;margin-bottom:3rem;">
        <div style="display:flex;flex-direction:column;align-items:center;">
            <div style="width:36px;height:36px;background:#4a7c59;border-radius:50%;
                 display:flex;align-items:center;justify-content:center;color:white;font-size:0.8rem;">✓</div>
            <div style="font-size:0.62rem;color:#4a7c59;margin-top:0.3rem;letter-spacing:0.1em;">CARRITO</div>
        </div>
        <div style="flex:1;height:1px;background:#c9a96e;margin:0 0.5rem;"></div>
        <div style="display:flex;flex-direction:column;align-items:center;">
            <div style="width:36px;height:36px;background:#c9a96e;border-radius:50%;
                 display:flex;align-items:center;justify-content:center;color:#0a0a0a;font-size:0.8rem;font-weight:700;">2</div>
            <div style="font-size:0.62rem;color:#c9a96e;margin-top:0.3rem;letter-spacing:0.1em;font-weight:700;">DATOS</div>
        </div>
        <div style="flex:1;height:1px;background:#ddd;margin:0 0.5rem;"></div>
        <div style="display:flex;flex-direction:column;align-items:center;">
            <div style="width:36px;height:36px;background:#f0ede8;border:1px solid #ddd;border-radius:50%;
                 display:flex;align-items:center;justify-content:center;color:#aaa;font-size:0.8rem;">3</div>
            <div style="font-size:0.62rem;color:#aaa;margin-top:0.3rem;letter-spacing:0.1em;">CONFIRMACIÓN</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    form_col, order_col = st.columns([3, 2], gap="large")
    with form_col:
        st.markdown("""<div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;
                     font-weight:500;margin-bottom:1.5rem;padding-bottom:0.5rem;
                     border-bottom:1px solid #ece8e0;">1. Información de Contacto</div>""",
                    unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            full_name = st.text_input("Nombre Completo *", placeholder="María García López")
        with col2:
            email = st.text_input("Correo Electrónico *", placeholder="maria@email.com")
        phone = st.text_input("Teléfono", placeholder="+52 55 1234 5678")

        st.markdown("""<div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;
                     font-weight:500;margin:2rem 0 1.5rem;padding-bottom:0.5rem;
                     border-bottom:1px solid #ece8e0;">2. Dirección de Envío</div>""",
                    unsafe_allow_html=True)
        address = st.text_input("Calle y número *", placeholder="Av. Insurgentes Sur 1602, Int. 3")
        col3, col4 = st.columns(2)
        with col3:
            city = st.text_input("Ciudad *", placeholder="Ciudad de México")
        with col4:
            state = st.text_input("Estado", placeholder="CDMX")
        col5, col6 = st.columns(2)
        with col5:
            zip_code = st.text_input("Código Postal", placeholder="06600")
        with col6:
            country = st.selectbox("País", ["México", "Estados Unidos", "España", "Argentina", "Colombia", "Chile"])

        st.markdown("""<div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;
                     font-weight:500;margin:2rem 0 1.5rem;padding-bottom:0.5rem;
                     border-bottom:1px solid #ece8e0;">3. Método de Pago</div>""",
                    unsafe_allow_html=True)

        payment_method = st.radio("", ["Tarjeta de Crédito/Débito", "SPEI / Transferencia",
                                        "OXXO Pay", "PayPal"], key="payment_method",
                                  label_visibility="collapsed")

        if payment_method == "Tarjeta de Crédito/Débito":
            st.markdown("""
            <div style="background:#f8f5f0;border:1px solid #ece8e0;padding:1.5rem;margin-top:1rem;">
                <div style="font-size:0.68rem;font-weight:600;letter-spacing:0.2em;text-transform:uppercase;
                     color:#c9a96e;margin-bottom:1rem;">DATOS DE TARJETA</div>
            </div>
            """, unsafe_allow_html=True)
            card_num = st.text_input("Número de tarjeta", placeholder="4242 4242 4242 4242",
                                      help="Entorno demo — no ingreses datos reales")
            exp_col, cvv_col = st.columns(2)
            with exp_col:
                card_exp = st.text_input("Vencimiento", placeholder="MM/AA")
            with cvv_col:
                card_cvv = st.text_input("CVV", placeholder="123", type="password")
            card_name = st.text_input("Nombre en la tarjeta", placeholder="MARIA GARCIA")

        elif payment_method == "SPEI / Transferencia":
            st.markdown("""
            <div class="info-box">
                <strong>Datos para transferencia:</strong><br>
                Banco: BBVA México · CLABE: 012 180 00001234567 8<br>
                Beneficiario: LUXEMODE SA de CV<br>
                Referencia: Se generará al confirmar tu pedido
            </div>
            """, unsafe_allow_html=True)
        elif payment_method == "OXXO Pay":
            st.markdown("""
            <div class="info-box">
                Recibirás un código de barras por correo electrónico.<br>
                Preséntalo en cualquier tienda OXXO para pagar.
                <strong>Válido por 48 horas.</strong>
            </div>
            """, unsafe_allow_html=True)

        notes = st.text_area("Notas adicionales", placeholder="Instrucciones especiales para la entrega...",
                              height=80)

        accept_tc = st.checkbox("He leído y acepto los Términos de Servicio y la Política de Privacidad")

    with order_col:
        subtotal = st.session_state.get('cart_subtotal', sum(i['price'] * i['quantity'] for i in cart_items))
        shipping = st.session_state.get('cart_shipping', 0)
        discount_amount = st.session_state.get('cart_discount', 0)
        total = st.session_state.get('cart_total', subtotal)
        discount_info = st.session_state.get('discount_code_data')

        st.markdown(f"""
        <div class="summary-box">
            <div style="font-family:'Cormorant Garamond',serif;font-size:1.5rem;font-weight:500;
                 margin-bottom:1.5rem;padding-bottom:1rem;border-bottom:1px solid #e0d8c8;">
                Tu Pedido
            </div>
        """, unsafe_allow_html=True)

        for item in cart_items:
            _oimg = item.get('images', '')
            _oimg_is_url = _oimg and (_oimg.startswith('http://') or _oimg.startswith('https://'))
            _oimg_tag = f'<img src="{_oimg}" style="width:36px;height:36px;object-fit:cover;border-radius:3px;vertical-align:middle;margin-right:6px;">' if _oimg_is_url else ''
            st.markdown(f"""
            <div style="display:flex;justify-content:space-between;padding:0.6rem 0;
                 border-bottom:1px solid #ece8e0;font-size:0.82rem;">
                <span>{_oimg_tag} {item['name']} ×{item['quantity']}</span>
                <span style="font-weight:600;">${item['price'] * item['quantity']:,.0f}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="summary-row"><span>Subtotal</span><span>${subtotal:,.0f}</span></div>
            <div class="summary-row"><span>Envío</span>
                <span>{'GRATIS' if shipping == 0 else f'${shipping:,.0f}'}</span></div>
        """, unsafe_allow_html=True)

        if discount_amount > 0:
            code = discount_info['code'] if discount_info else ''
            st.markdown(f"""
            <div class="summary-row" style="color:#4a7c59;">
                <span>Descuento ({code})</span><span>−${discount_amount:,.0f}</span>
            </div>
            """, unsafe_allow_html=True)

        st.markdown(f"""
            <div class="summary-total"><span>TOTAL</span><span>${total:,.0f} MXN</span></div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("""
        <div style="font-size:0.72rem;color:#888;line-height:2;padding:1rem;
             background:#f8f5f0;border:1px solid #ece8e0;">
            Pago procesado con encriptación SSL 256-bit<br>
            Envío en 24–48 h hábiles tras confirmación<br>
            30 días de garantía de devolución<br>
            Confirmación enviada a tu correo
        </div>
        """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("CONFIRMAR Y PAGAR", use_container_width=True, key="confirm_pay"):
            if not full_name or not email or not address or not city:
                st.error("Por favor completa todos los campos obligatorios (*)")
            elif not accept_tc:
                st.error("Debes aceptar los términos y condiciones")
            else:
                form_data = {
                    'full_name': full_name, 'email': email, 'phone': phone,
                    'address': address, 'city': city, 'state': state,
                    'zip_code': zip_code, 'country': country
                }
                order_number = create_order(
                    SID, cart_items, form_data,
                    subtotal, shipping, discount_amount, total
                )
                st.session_state.order_number = order_number
                st.session_state.discount_code_data = None
                go("confirmation")

        if st.button("← Volver al carrito", use_container_width=True, key="back_cart"):
            go("cart")

elif st.session_state.page == "confirmation":
    render_navbar(0)
    render_navbar_links(go, 0)
    order_number = st.session_state.get('order_number')
    order = get_order(order_number) if order_number else None

    if not order:
        st.error("Pedido no encontrado")
        go("home")

    st.markdown(f"""
    <div class="order-success">
        <div class="success-icon">{ICON_CHECK_C.replace('width="20" height="20"', 'width="46" height="46"')}</div>
        <div class="success-number">PEDIDO #{order['order_number']}</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.5rem;font-weight:300;
             color:#0a0a0a;margin-bottom:1rem;">¡Pedido Confirmado!</div>
        <div style="font-size:0.88rem;color:#666;line-height:1.8;max-width:400px;margin:0 auto 2rem;">
            Gracias <strong>{order['full_name'].split()[0]}</strong>, tu pedido ha sido recibido con éxito.
            Enviamos la confirmación a <strong>{order['email']}</strong>.
        </div>

        <div style="background:#f8f5f0;border:1px solid #ece8e0;padding:2rem;
             text-align:left;margin-bottom:2rem;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:1.3rem;
                 margin-bottom:1rem;">Resumen del Pedido</div>
    """, unsafe_allow_html=True)

    for item in order.get('items', []):
        st.markdown(f"""
        <div style="display:flex;justify-content:space-between;padding:0.5rem 0;
             border-bottom:1px solid #ece8e0;font-size:0.83rem;">
            <span>{item['product_name']} ×{item['quantity']} ({item.get('size','')} · {item.get('color','')})</span>
            <span style="font-weight:600;">${item['price'] * item['quantity']:,.0f}</span>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(f"""
            <div style="display:flex;justify-content:space-between;padding:1rem 0 0;
                 font-family:'Cormorant Garamond',serif;font-size:1.4rem;font-weight:600;">
                <span>Total pagado</span><span>${order['total']:,.0f} MXN</span>
            </div>
        </div>

        <div class="order-timeline">
            <div class="timeline-step">
                <div class="timeline-dot">{ICON_CHECK_C}</div>
                <div class="timeline-label">Confirmado</div>
            </div>
            <div class="timeline-step">
                <div class="timeline-dot">{ICON_PACKAGE}</div>
                <div class="timeline-label">Preparando</div>
            </div>
            <div class="timeline-step">
                <div class="timeline-dot">{ICON_TRUCK}</div>
                <div class="timeline-label">En camino</div>
            </div>
            <div class="timeline-step">
                <div class="timeline-dot">{ICON_HOME}</div>
                <div class="timeline-label">Entregado</div>
            </div>
        </div>

        <div style="font-size:0.78rem;color:#888;line-height:2;">
            Envío a: {order['address']}, {order['city']}, {order['country']}<br>
            Entrega estimada: 3–5 días hábiles<br>
            Confirmación enviada a: {order['email']}
        </div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("SEGUIR COMPRANDO", use_container_width=True, key="continue_after"):
            go("home")
    with col2:
        if st.button("MIS PEDIDOS", use_container_width=True, key="go_orders"):
            go("orders")
    with col3:
        if st.button("WISHLIST", use_container_width=True, key="go_wishlist"):
            go("wishlist")

elif st.session_state.page == "wishlist":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)
    wishlist_items = get_wishlist(SID)

    st.markdown("""
    <div style="padding:2.5rem 0 1.5rem;">
        <div style="font-size:0.65rem;font-weight:600;letter-spacing:0.3em;
             text-transform:uppercase;color:#c9a96e;margin-bottom:0.3rem;">Tus favoritos</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.8rem;font-weight:300;">Wishlist</div>
    </div>
    """, unsafe_allow_html=True)

    if not wishlist_items:
        st.markdown("""
        <div style="text-align:center;padding:5rem 0;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:2rem;margin-bottom:0.5rem;">
                Tu wishlist está vacía</div>
            <div style="font-size:0.85rem;color:#888;">Guarda tus piezas favoritas para no perderlas.</div>
        </div>
        """, unsafe_allow_html=True)
        col1, col2, col3 = st.columns([1,1,1])
        with col2:
            if st.button("EXPLORAR TIENDA", use_container_width=True, key="explore_from_wishlist"):
                go("shop")
    else:
        wl_cols = st.columns(3)
        for i, item in enumerate(wishlist_items):
            with wl_cols[i % 3]:
                _wimg = item.get('images', '')
                _wimg_is_url = _wimg and (_wimg.startswith('http://') or _wimg.startswith('https://'))
                if _wimg_is_url:
                    _wimg_content = f'<img src="{_wimg}" alt="{item["name"]}" style="width:100%;height:100%;object-fit:cover;display:block;">'
                    _wimg_wrap_style = 'height:260px;overflow:hidden;background:#f5f0e8;'
                else:
                    _wimg_content = '<div class="product-placeholder" style="width:100%;height:260px;"></div>'
                    _wimg_wrap_style = ''
                st.markdown(f"""
                <div class="product-card">
                    <div class="product-image-wrap" style="{_wimg_wrap_style}">
                        {_wimg_content}
                    </div>
                    <div class="product-info">
                        <div class="product-brand">{item.get('brand','LUXE')}</div>
                        <div class="product-name">{item['name']}</div>
                        <div class="product-rating">{"★" * int(item.get('rating',4.5))} ({item.get('rating',4.5)})</div>
                        <div class="price-current">${item['price']:,.0f}</div>
                    </div>
                </div>
                """, unsafe_allow_html=True)
                btn1, btn2 = st.columns(2)
                with btn1:
                    if st.button("Ver", key=f"wl_view_{item['product_id']}", use_container_width=True):
                        go("product", item['product_id'])
                with btn2:
                    if st.button("Quitar", key=f"wl_del_{item['product_id']}", use_container_width=True):
                        toggle_wishlist(SID, item['product_id'])
                        st.rerun()

elif st.session_state.page == "orders":
    render_promo_banner()
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)

    st.markdown("""
    <div style="padding:2.5rem 0 1.5rem;">
        <div style="font-size:0.65rem;font-weight:600;letter-spacing:0.3em;
             text-transform:uppercase;color:#c9a96e;margin-bottom:0.3rem;">Tu historial</div>
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.8rem;font-weight:300;">Mis Pedidos</div>
    </div>
    """, unsafe_allow_html=True)

    order_number = st.session_state.get('order_number')
    if order_number:
        order = get_order(order_number)
        if order:
            st.markdown(f"""
            <div style="border:1px solid #ece8e0;padding:2rem;margin-bottom:1.5rem;
                 border-left:4px solid #c9a96e;">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;">
                    <div>
                        <div style="font-size:0.65rem;font-weight:700;letter-spacing:0.2em;
                             text-transform:uppercase;color:#c9a96e;margin-bottom:0.3rem;">
                             PEDIDO #{order['order_number']}</div>
                        <div style="font-family:'Cormorant Garamond',serif;font-size:1.4rem;">
                            {order['full_name']}</div>
                        <div style="font-size:0.78rem;color:#888;margin-top:0.3rem;">
                            {order['created_at'][:10]} · {order['city']}, {order['country']}</div>
                    </div>
                    <div style="text-align:right;">
                        <div style="background:#f0f7f3;color:#4a7c59;padding:0.4rem 1rem;
                             font-size:0.68rem;font-weight:700;letter-spacing:0.15em;text-transform:uppercase;">
                             {order['order_status'].upper()}</div>
                        <div style="font-family:'Cormorant Garamond',serif;font-size:1.8rem;
                             font-weight:600;margin-top:0.5rem;">${order['total']:,.0f}</div>
                    </div>
                </div>
                <div style="margin-top:1.5rem;padding-top:1rem;border-top:1px solid #f0ede8;">
            """, unsafe_allow_html=True)

            for item in order.get('items', []):
                st.markdown(f"""
                <div style="font-size:0.83rem;padding:0.3rem 0;color:#555;">
                    · {item['product_name']} — Talla {item.get('size','')} · ×{item['quantity']} — ${item['price'] * item['quantity']:,.0f}
                </div>
                """, unsafe_allow_html=True)

            st.markdown("</div></div>", unsafe_allow_html=True)
    else:
        st.markdown("""
        <div style="text-align:center;padding:5rem 0;">
            <div style="font-family:'Cormorant Garamond',serif;font-size:2rem;margin-bottom:0.5rem;">
                Sin pedidos aún</div>
            <div style="font-size:0.85rem;color:#888;">Cuando realices tu primera compra, aparecerá aquí.</div>
        </div>
        """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1,1,1])
    with col2:
        if st.button("IR A LA TIENDA", use_container_width=True, key="go_shop_from_orders"):
            go("shop")

elif st.session_state.page == "info":
    render_navbar(cart_count)
    render_navbar_links(go, cart_count)

    title = st.session_state.get("info_title", "Información")
    content = st.session_state.get("info_content", "")

    if st.button("← Volver", key="info_back"):
        go("home")

    st.markdown(f"""
    <div style="max-width:700px;margin:3rem auto;padding:0 1rem;">
        <div style="font-family:'Cormorant Garamond',serif;font-size:2.4rem;font-weight:300;
             margin-bottom:1.5rem;color:#0a0a0a;">{title}</div>
        <div style="font-size:0.95rem;color:#444;line-height:1.9;">{content}</div>
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns([1, 1, 1])
    with col2:
        if st.button("IR A LA TIENDA", use_container_width=True, key="info_to_shop"):
            go("shop")

    render_footer(go, go_info)

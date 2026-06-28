def get_styles():
    return """
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Montserrat:wght@300;400;500;600;700&display=swap');

:root {
    --noir: #0a0a0a;
    --blanc: #fafaf8;
    --gold: #c9a96e;
    --gold-light: #e8d5a3;
    --charcoal: #1c1c1c;
    --warm-gray: #8a8478;
    --cream: #f5f0e8;
    --accent: #c9a96e;
    --success: #4a7c59;
    --danger: #9b2335;
}

/* ─── GLOBAL ───────────────────────────────── */
html, body, [class*="css"] {
    font-family: 'Montserrat', sans-serif !important;
    background-color: var(--blanc) !important;
}

.stApp {
    background-color: var(--blanc) !important;
    max-width: 100%;
}

h1, h2, h3 { font-family: 'Cormorant Garamond', serif !important; }

.stButton > button {
    font-family: 'Montserrat', sans-serif !important;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    font-size: 0.72rem !important;
    font-weight: 600 !important;
    border-radius: 0 !important;
    transition: all 0.3s ease !important;
    background-color: var(--noir) !important;
    color: var(--gold) !important;
    border: 1px solid var(--noir) !important;
}
.stButton > button:hover {
    background-color: var(--charcoal) !important;
    color: var(--gold-light) !important;
    border-color: var(--charcoal) !important;
}
.stButton > button:disabled {
    background-color: #ddd !important;
    color: #999 !important;
    border-color: #ddd !important;
}
.stButton > button p {
    color: inherit !important;
}

/* ─── HIDE STREAMLIT DEFAULTS ─────────────── */
#MainMenu, footer, header { visibility: hidden; }
.stDeployButton { display: none; }
section[data-testid="stSidebar"] > div:first-child { padding-top: 0 !important; }

/* ─── NAVBAR ─────────────────────────────── */
.navbar {
    background: var(--noir);
    padding: 0;
    margin: -1rem -1rem 0 -1rem;
    position: sticky;
    top: 0;
    z-index: 999;
    border-bottom: 1px solid #2a2a2a;
}
.navbar-inner {
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 0.8rem 3rem;
    max-width: 1400px;
    margin: 0 auto;
}
.navbar-logo {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: 1.8rem;
    font-weight: 300;
    color: var(--gold);
    letter-spacing: 0.3em;
    text-transform: uppercase;
}
.navbar-logo span { color: var(--blanc); }
.st-key-navlinks_box {
    background: var(--noir);
    padding: 0.2rem 3rem 0.7rem;
    border-bottom: 1px solid #2a2a2a;
}
.st-key-navlinks_box .stButton > button {
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
    color: #999 !important;
    font-size: 0.68rem !important;
    font-weight: 400 !important;
    text-transform: uppercase;
    padding: 0.3rem 0.2rem !important;
    letter-spacing: 0.1em !important;
}
.st-key-navlinks_box .stButton > button:hover {
    color: var(--gold) !important;
    background: transparent !important;
    text-decoration: underline;
}
.navbar-links {
    display: flex;
    gap: 2rem;
    list-style: none;
    margin: 0;
    padding: 0;
}
.navbar-links a {
    font-family: 'Montserrat', sans-serif;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: #aaa;
    text-decoration: none;
    transition: color 0.3s;
}
.navbar-links a:hover { color: var(--gold); }
.navbar-right {
    display: flex;
    align-items: center;
    gap: 1.5rem;
}
.cart-badge {
    background: var(--gold);
    color: var(--noir);
    border-radius: 50%;
    padding: 2px 7px;
    font-size: 0.65rem;
    font-weight: 700;
    margin-left: 4px;
}

/* ─── HERO ───────────────────────────────── */
.hero {
    background: linear-gradient(135deg, #0a0a0a 0%, #1a1410 40%, #0d0b08 100%);
    min-height: 88vh;
    display: flex;
    align-items: center;
    position: relative;
    overflow: hidden;
    padding: 4rem 3rem;
}
.hero::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0; bottom: 0;
    background: radial-gradient(ellipse at 70% 50%, rgba(201,169,110,0.12) 0%, transparent 70%);
}
.hero-content {
    max-width: 600px;
    position: relative;
    z-index: 2;
}
.hero-eyebrow {
    font-family: 'Montserrat', sans-serif;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.4em;
    text-transform: uppercase;
    color: var(--gold) !important;
    margin-bottom: 1.5rem;
}
.hero-title {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: clamp(3rem, 6vw, 5.5rem);
    font-weight: 300;
    line-height: 1.05;
    color: var(--blanc) !important;
    margin-bottom: 1.5rem;
    letter-spacing: -0.01em;
}
.hero-title em {
    font-style: italic;
    color: var(--gold) !important;
}
.hero-desc {
    font-family: 'Montserrat', sans-serif;
    font-size: 0.9rem;
    font-weight: 300;
    line-height: 1.8;
    color: #999 !important;
    margin-bottom: 3rem;
    max-width: 450px;
}
.hero-cta {
    display: inline-flex;
    align-items: center;
    gap: 1rem;
    background: var(--gold);
    color: var(--noir);
    padding: 1rem 2.5rem;
    font-family: 'Montserrat', sans-serif;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    text-decoration: none;
    transition: all 0.3s;
    cursor: pointer;
}
.hero-cta:hover { background: var(--gold-light); }
.hero-badge {
    position: absolute;
    right: 5rem;
    top: 50%;
    transform: translateY(-50%);
    width: 160px;
    height: 160px;
    border: 1px solid var(--gold);
    border-radius: 50%;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    color: var(--gold);
    animation: spin-slow 20s linear infinite;
    z-index: 2;
}
.hero-badge-inner { font-family: 'Cormorant Garamond', serif; font-size: 1.8rem; font-weight: 300; }
.hero-badge-text { font-family: 'Montserrat', sans-serif; font-size: 0.6rem; letter-spacing: 0.2em; text-transform: uppercase; }
@keyframes spin-slow { 0% { transform: translateY(-50%) rotate(0deg); } 100% { transform: translateY(-50%) rotate(360deg); } }

/* ─── SECTION HEADER ──────────────────────── */
.section-header {
    text-align: center;
    padding: 4rem 0 3rem;
}
.section-eyebrow {
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.4em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 1rem;
}
.section-title {
    font-family: 'Cormorant Garamond', serif !important;
    font-size: clamp(2rem, 4vw, 3.5rem);
    font-weight: 300;
    color: var(--noir);
    line-height: 1.1;
    margin-bottom: 1rem;
}
.section-line {
    width: 60px;
    height: 1px;
    background: var(--gold);
    margin: 1.5rem auto 0;
}

/* ─── PRODUCT CARD ────────────────────────── */
.product-card {
    background: white;
    border: 1px solid #f0ede8;
    transition: all 0.4s ease;
    cursor: pointer;
    position: relative;
    overflow: hidden;
    margin-bottom: 1.5rem;
}
.product-card:hover {
    border-color: var(--gold);
    transform: translateY(-4px);
    box-shadow: 0 20px 60px rgba(0,0,0,0.1);
}
.product-card:hover .product-overlay {
    opacity: 1;
}
.product-image-wrap {
    position: relative;
    background: var(--cream);
    height: 320px;
    display: flex;
    align-items: center;
    justify-content: center;
    overflow: hidden;
    font-size: 5rem;
}
.product-image-wrap img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    display: block;
    transition: transform 0.45s ease;
}
.product-card:hover .product-image-wrap img { transform: scale(1.06); }
.product-emoji { font-size: 6rem; transition: transform 0.4s ease; }
.product-card:hover .product-emoji { transform: scale(1.1); }
.category-tile {
    border: 1px solid #ece8e0;
    text-align: center;
    cursor: pointer;
    transition: border-color 0.3s ease;
    margin-bottom: 1rem;
    overflow: hidden;
}
.category-tile:hover { border-color: var(--gold); }
.category-tile-img { height: 200px; overflow: hidden; }
.category-tile-img img {
    width: 100%; height: 100%; object-fit: cover; display: block;
    transition: transform 0.4s ease;
}
.category-tile:hover .category-tile-img img { transform: scale(1.06); }
.product-placeholder {
    width: 100%; height: 100%;
    background: linear-gradient(135deg, #ece8e0 0%, #f5f0e8 100%);
}

.product-badge {
    position: absolute;
    top: 12px;
    left: 12px;
    padding: 4px 10px;
    font-size: 0.6rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
}
.badge-row { position: absolute; top: 0; left: 0; z-index: 2; line-height: 0; }
.badge-new { background: var(--noir); color: var(--gold); }
.badge-sale { background: var(--danger); color: white; }
.badge-featured { background: var(--gold); color: var(--noir); }

.product-overlay {
    position: absolute;
    bottom: 0; left: 0; right: 0;
    background: var(--noir);
    padding: 1rem;
    opacity: 0;
    transition: opacity 0.3s;
    display: flex;
    gap: 0.5rem;
}
.btn-overlay {
    flex: 1;
    background: var(--gold);
    color: var(--noir);
    border: none;
    padding: 0.6rem;
    font-size: 0.65rem;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    cursor: pointer;
    font-family: 'Montserrat', sans-serif;
}
.btn-overlay-ghost {
    background: transparent;
    color: white;
    border: 1px solid #444;
    padding: 0.6rem 0.8rem;
    cursor: pointer;
}

.product-info { padding: 1.2rem; }
.product-brand {
    font-size: 0.62rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    color: var(--warm-gray);
    margin-bottom: 0.3rem;
}
.product-name {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.15rem;
    font-weight: 500;
    color: var(--noir);
    margin-bottom: 0.5rem;
    line-height: 1.3;
}
.product-rating { font-size: 0.75rem; color: var(--gold); margin-bottom: 0.5rem; }
.product-price { display: flex; align-items: baseline; gap: 0.5rem; }
.price-current {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.3rem;
    font-weight: 600;
    color: var(--noir);
}
.price-original {
    font-size: 0.85rem;
    color: var(--warm-gray);
    text-decoration: line-through;
}
.price-save {
    font-size: 0.65rem;
    font-weight: 700;
    color: var(--danger);
    letter-spacing: 0.1em;
}

/* ─── CATEGORY PILLS ─────────────────────── */
.category-pills {
    display: flex;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin: 2rem 0;
    justify-content: center;
}
.pill {
    padding: 0.5rem 1.5rem;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.2em;
    text-transform: uppercase;
    border: 1px solid #ddd;
    background: white;
    color: #666;
    cursor: pointer;
    transition: all 0.3s;
}
.pill.active, .pill:hover {
    background: var(--noir);
    color: var(--gold);
    border-color: var(--noir);
}

/* ─── CART ──────────────────────────────── */
.cart-item {
    display: flex;
    gap: 1rem;
    padding: 1.2rem 0;
    border-bottom: 1px solid #f0ede8;
    align-items: flex-start;
}
.cart-item-emoji { font-size: 2.5rem; background: var(--cream); padding: 1rem; min-width: 60px; text-align: center; }
.cart-item img { min-width: 80px; width: 80px; height: 80px; object-fit: cover; border-radius: 4px; display: block; }
.cart-item-info { flex: 1; }
.cart-item-name { font-family: 'Cormorant Garamond', serif; font-size: 1.1rem; font-weight: 500; }
.cart-item-meta { font-size: 0.72rem; color: var(--warm-gray); letter-spacing: 0.1em; margin-top: 4px; }
.cart-item-price { font-family: 'Cormorant Garamond', serif; font-size: 1.2rem; font-weight: 600; color: var(--noir); }

/* ─── ORDER SUMMARY ─────────────────────── */
.summary-box {
    background: var(--cream);
    padding: 2rem;
    border: 1px solid #e8e0d0;
}
.summary-row {
    display: flex;
    justify-content: space-between;
    padding: 0.6rem 0;
    font-size: 0.85rem;
    color: #555;
    border-bottom: 1px solid #e0d8c8;
}
.summary-total {
    display: flex;
    justify-content: space-between;
    padding: 1rem 0 0;
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.6rem;
    font-weight: 600;
    color: var(--noir);
}

/* ─── FORM INPUTS ────────────────────────── */
.stTextInput > label, .stSelectbox > label, .stTextArea > label {
    font-family: 'Montserrat', sans-serif !important;
    font-size: 0.7rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
    color: var(--charcoal) !important;
}
.stTextInput > div > div > input,
.stSelectbox > div > div,
.stTextArea textarea {
    border-radius: 0 !important;
    border-color: #ddd !important;
    font-family: 'Montserrat', sans-serif !important;
    font-size: 0.85rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea textarea:focus {
    border-color: var(--gold) !important;
    box-shadow: 0 0 0 2px rgba(201,169,110,0.15) !important;
}

/* ─── BUTTONS PRIMARIOS ──────────────────── */
.btn-primary {
    display: block;
    width: 100%;
    background: var(--noir);
    color: var(--gold) !important;
    border: none;
    padding: 1.1rem 2rem;
    font-family: 'Montserrat', sans-serif;
    font-size: 0.72rem;
    font-weight: 700;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    cursor: pointer;
    transition: all 0.3s;
    text-align: center;
    text-decoration: none;
}
.btn-primary:hover { background: var(--charcoal); }
.btn-gold {
    background: var(--gold) !important;
    color: var(--noir) !important;
}
.btn-gold:hover { background: var(--gold-light) !important; }

/* ─── SUCCESS PAGE ───────────────────────── */
.order-success {
    text-align: center;
    padding: 4rem 2rem;
    max-width: 600px;
    margin: 0 auto;
}
.success-icon { margin-bottom: 1.5rem; display:flex; justify-content:center; color: #2e7d4f; }
.success-number {
    font-family: 'Cormorant Garamond', serif;
    font-size: 1.1rem;
    color: var(--warm-gray);
    letter-spacing: 0.2em;
    margin-bottom: 0.5rem;
}
.order-timeline {
    display: flex;
    justify-content: center;
    gap: 0;
    margin: 3rem 0;
    position: relative;
}
.timeline-step {
    display: flex;
    flex-direction: column;
    align-items: center;
    flex: 1;
    position: relative;
}
.timeline-step::before {
    content: '';
    position: absolute;
    top: 20px;
    left: 50%;
    right: -50%;
    height: 1px;
    background: var(--gold);
}
.timeline-step:last-child::before { display: none; }
.timeline-dot {
    width: 40px;
    height: 40px;
    border: 1px solid var(--gold);
    background: var(--noir);
    color: var(--gold);
    display: flex;
    align-items: center;
    justify-content: center;
    font-size: 0.9rem;
    margin-bottom: 0.5rem;
    position: relative;
    z-index: 1;
}
.timeline-label { font-size: 0.65rem; letter-spacing: 0.1em; text-transform: uppercase; color: var(--warm-gray); }

/* ─── SIDEBAR ────────────────────────────── */
section[data-testid="stSidebar"] {
    background: var(--noir) !important;
}
section[data-testid="stSidebar"] * {
    color: #ddd !important;
}
section[data-testid="stSidebar"] .stSelectbox label,
section[data-testid="stSidebar"] .stSlider label {
    color: var(--gold) !important;
    font-size: 0.68rem !important;
    letter-spacing: 0.15em !important;
    text-transform: uppercase !important;
}
section[data-testid="stSidebar"] .stButton > button {
    background: var(--gold) !important;
    color: var(--noir) !important;
    border: none !important;
    width: 100% !important;
}

/* ─── DETAIL PAGE ────────────────────────── */
.detail-brand {
    font-size: 0.7rem; font-weight: 700; letter-spacing: 0.35em;
    text-transform: uppercase; color: var(--gold); margin-bottom: 0.5rem;
}
.detail-name {
    font-family: 'Cormorant Garamond', serif;
    font-size: clamp(2rem, 4vw, 3rem);
    font-weight: 400; line-height: 1.15; color: var(--noir); margin-bottom: 1rem;
}
.detail-price {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2.2rem; font-weight: 600; color: var(--noir); margin-bottom: 0.3rem;
}
.size-btn {
    border: 1px solid #ddd;
    background: white;
    padding: 0.5rem 0.8rem;
    font-size: 0.7rem;
    font-weight: 600;
    cursor: pointer;
    transition: all 0.2s;
    font-family: 'Montserrat', sans-serif;
    letter-spacing: 0.1em;
    margin: 2px;
}
.size-btn.selected { background: var(--noir); color: var(--gold); border-color: var(--noir); }
.size-btn:hover { border-color: var(--gold); }
.color-swatch {
    width: 28px; height: 28px; border-radius: 50%;
    border: 2px solid #ddd;
    cursor: pointer;
    display: inline-block;
    margin: 2px;
    transition: border-color 0.2s;
}
.color-swatch.selected { border-color: var(--gold); box-shadow: 0 0 0 2px var(--gold); }

/* ─── MARQUEE ────────────────────────────── */
.marquee-wrap {
    background: var(--noir);
    padding: 0.8rem 0;
    overflow: hidden;
    border-top: 1px solid #1a1a1a;
    border-bottom: 1px solid #1a1a1a;
}
.marquee-track {
    display: flex;
    gap: 4rem;
    animation: marquee 20s linear infinite;
    white-space: nowrap;
    font-size: 0.68rem;
    font-weight: 600;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: var(--gold);
}
@keyframes marquee {
    from { transform: translateX(0); }
    to { transform: translateX(-50%); }
}

/* ─── PROMO BANNER ───────────────────────── */
.promo-banner {
    background: var(--gold);
    padding: 0.7rem 2rem;
    text-align: center;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.25em;
    text-transform: uppercase;
    color: var(--noir);
}

/* ─── DIVIDERS ────────────────────────────── */
.gold-divider {
    border: none;
    border-top: 1px solid var(--gold-light);
    margin: 2rem 0;
}

/* ─── ALERT BOXES ────────────────────────── */
.info-box {
    border-left: 3px solid var(--gold);
    background: #fdf8ef;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    font-size: 0.85rem;
}
.success-box {
    border-left: 3px solid var(--success);
    background: #f0f7f3;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    font-size: 0.85rem;
}
.error-box {
    border-left: 3px solid var(--danger);
    background: #fdf2f3;
    padding: 1rem 1.5rem;
    margin: 1rem 0;
    font-size: 0.85rem;
}

/* ─── STAGGERED ANIMATIONS ────────────────── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(30px); }
    to { opacity: 1; transform: translateY(0); }
}
.animate-1 { animation: fadeUp 0.6s ease forwards; }
.animate-2 { animation: fadeUp 0.6s 0.1s ease both; }
.animate-3 { animation: fadeUp 0.6s 0.2s ease both; }
.animate-4 { animation: fadeUp 0.6s 0.3s ease both; }

/* ─── TABS ────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0 !important;
    border-bottom: 1px solid #e0e0e0 !important;
}
.stTabs [data-baseweb="tab"] {
    font-family: 'Montserrat', sans-serif !important;
    font-size: 0.7rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    padding: 1rem 1.5rem !important;
    border-radius: 0 !important;
    color: #999 !important;
}
.stTabs [aria-selected="true"] {
    border-bottom: 2px solid var(--gold) !important;
    color: var(--noir) !important;
}

/* FOOTER */
.footer {
    background: var(--noir);
    color: #666;
    padding: 3.5rem 3rem 0;
    margin-top: 5rem;
}
.footer-grid {
    max-width: 1200px;
    margin: 0 auto;
    padding-bottom: 1.5rem;
}
.footer-logo {
    font-family: 'Cormorant Garamond', serif;
    font-size: 2rem;
    font-weight: 300;
    color: var(--gold);
    letter-spacing: 0.3em;
    margin-bottom: 1rem;
}
.footer-desc { font-size: 0.82rem; line-height: 1.8; color: #555; max-width: 260px; }
.social-link {
    color: #888 !important;
    font-size: 0.72rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    text-decoration: none !important;
    margin-right: 1.2rem;
    transition: color 0.25s ease;
    display: inline-flex;
    align-items: center;
    gap: 0.4rem;
}
.social-link svg { width: 14px; height: 14px; }
.social-link:hover { color: var(--gold) !important; }
.footer-col-title {
    font-size: 0.65rem; font-weight: 700; letter-spacing: 0.25em; text-transform: uppercase;
    color: var(--gold); margin-bottom: 0.8rem; padding-top: 0.3rem;
}
.footer-bottom-text {
    text-align: center; font-size: 0.7rem; color: #555; letter-spacing: 0.08em;
    padding: 1.5rem 2rem 1rem; border-top: 1px solid #1a1a1a; margin-top: 0;
    background: var(--noir);
}
.st-key-footer_links_box {
    background: var(--noir);
    padding: 0.3rem 2rem 0;
    margin-top: -2rem;
}
.st-key-footer_links_box .stButton > button {
    background: transparent !important;
    color: #888 !important;
    border: none !important;
    box-shadow: none !important;
    justify-content: flex-start !important;
    text-align: left !important;
    font-size: 0.78rem !important;
    text-transform: none !important;
    letter-spacing: 0.02em !important;
    padding: 0.15rem 0 !important;
    font-weight: 400 !important;
}
.st-key-footer_links_box .stButton > button p {
    text-align: left !important;
}
.st-key-footer_links_box .stButton > button:hover {
    color: var(--gold) !important;
    background: transparent !important;
    text-decoration: underline;
}
</style>
"""

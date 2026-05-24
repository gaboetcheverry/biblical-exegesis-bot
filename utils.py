# utils.py
import re
import streamlit as st

def inject_custom_css():
    """
    Inyecta estilos CSS personalizados en la aplicación Streamlit para lograr
    una estética visual de primer nivel, premium y moderna (glassmorphism,
    detalles en oro teológico y micro-animaciones dinámicas).
    """
    css_content = """
    <style>
    /* Importar tipografía moderna de Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700;800&family=Playfair+Display:ital,wght@0,400;0,600;0,700;1,400&display=swap');

    /* Variables de estilo globales */
    :root {
        --primary-gold: #D4AF37;
        --primary-gold-glow: rgba(212, 175, 55, 0.35);
        --primary-gold-light: #F3E5AB;
        --deep-navy: #0A0E17;
        --card-bg: rgba(18, 24, 36, 0.75);
        --sidebar-bg: #0C1220;
        --border-color: rgba(212, 175, 55, 0.15);
        --text-main: #E2E8F0;
        --text-muted: #94A3B8;
        --font-sans: 'Outfit', -apple-system, BlinkMacSystemFont, sans-serif;
        --font-serif: 'Playfair Display', Georgia, serif;
    }

    /* Modificaciones globales del contenedor principal */
    .stApp {
        background-color: var(--deep-navy) !important;
        font-family: var(--font-sans) !important;
    }

    /* Encabezado premium estilo banner */
    .premium-header {
        background: linear-gradient(135deg, rgba(18, 24, 36, 0.9) 0%, rgba(12, 18, 30, 0.95) 100%);
        border: 1px solid var(--border-color);
        border-radius: 16px;
        padding: 2.5rem 2rem;
        margin-bottom: 2rem;
        text-align: center;
        position: relative;
        overflow: hidden;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
        backdrop-filter: blur(8px);
        -webkit-backdrop-filter: blur(8px);
    }
    
    .premium-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        width: 100%;
        height: 4px;
        background: linear-gradient(90deg, #B38F1C 0%, #D4AF37 50%, #B38F1C 100%);
    }

    .premium-header h1 {
        font-family: var(--font-serif) !important;
        font-size: 2.8rem !important;
        font-weight: 700 !important;
        color: var(--primary-gold) !important;
        margin-bottom: 0.5rem !important;
        letter-spacing: 0.5px;
        text-shadow: 0 2px 10px rgba(0,0,0,0.5);
    }

    .premium-header p {
        font-size: 1.1rem !important;
        color: var(--text-muted) !important;
        max-width: 700px;
        margin: 0 auto !important;
        font-weight: 300;
    }

    /* Tarjetas con efecto Glassmorphism */
    .glass-card {
        background: var(--card-bg) !important;
        border: 1px solid var(--border-color) !important;
        border-radius: 12px !important;
        padding: 1.5rem !important;
        margin-bottom: 1.25rem !important;
        box-shadow: 0 4px 20px 0 rgba(0, 0, 0, 0.15) !important;
        backdrop-filter: blur(12px) !important;
        -webkit-backdrop-filter: blur(12px) !important;
        transition: all 0.3s ease-in-out !important;
    }

    .glass-card:hover {
        border-color: rgba(212, 175, 55, 0.3) !important;
        box-shadow: 0 8px 30px 0 rgba(212, 175, 55, 0.08) !important;
        transform: translateY(-2px);
    }

    /* Títulos en tarjetas */
    .card-title {
        font-family: var(--font-serif) !important;
        font-size: 1.4rem !important;
        color: var(--primary-gold) !important;
        border-bottom: 1px solid var(--border-color);
        padding-bottom: 0.5rem;
        margin-bottom: 1rem;
        font-weight: 600;
        display: flex;
        align-items: center;
        gap: 8px;
    }

    /* Estilos personalizados de Chat */
    .chat-bubble {
        padding: 1rem 1.25rem;
        border-radius: 14px;
        margin-bottom: 0.8rem;
        max-width: 85%;
        line-height: 1.5;
        font-size: 0.98rem;
    }

    .chat-bubble-user {
        background-color: rgba(212, 175, 55, 0.12);
        color: var(--text-main);
        border: 1px solid rgba(212, 175, 55, 0.25);
        margin-left: auto;
        border-bottom-right-radius: 2px;
    }

    .chat-bubble-assistant {
        background-color: rgba(255, 255, 255, 0.03);
        color: var(--text-main);
        border: 1px solid rgba(255, 255, 255, 0.05);
        margin-right: auto;
        border-bottom-left-radius: 2px;
    }

    /* Estilos de botones de descarga y acciones */
    div.stButton > button {
        background: linear-gradient(135deg, #9C7A14 0%, #D4AF37 100%) !important;
        color: #0A0E17 !important;
        font-weight: 600 !important;
        border: none !important;
        border-radius: 8px !important;
        padding: 0.5rem 1.5rem !important;
        box-shadow: 0 4px 14px 0 var(--primary-gold-glow) !important;
        transition: all 0.25s ease !important;
    }

    div.stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 6px 20px 0 rgba(212, 175, 55, 0.5) !important;
        background: linear-gradient(135deg, #B38F1C 0%, #E8C34A 100%) !important;
    }

    /* Modificación de la barra lateral (Sidebar) */
    [data-testid="stSidebar"] {
        background-color: var(--sidebar-bg) !important;
        border-right: 1px solid var(--border-color) !important;
    }

    [data-testid="stSidebar"] .stMarkdown h1, 
    [data-testid="stSidebar"] .stMarkdown h2, 
    [data-testid="stSidebar"] .stMarkdown h3 {
        color: var(--primary-gold) !important;
        font-family: var(--font-serif) !important;
    }

    /* Estilos específicos para términos en lenguas originales (Hebreo / Griego) */
    .original-word {
        font-family: 'Playfair Display', Georgia, serif;
        font-size: 1.25rem;
        font-weight: bold;
        color: #E8C34A;
        background: rgba(212, 175, 55, 0.08);
        padding: 2px 8px;
        border-radius: 4px;
        border: 1px solid rgba(212, 175, 55, 0.2);
    }
    
    .transliteration {
        font-style: italic;
        color: #A7C957;
        font-weight: 500;
    }

    /* Animación de carga y parpadeo sutil */
    @keyframes pulse-gold {
        0% { border-color: rgba(212, 175, 55, 0.15); }
        50% { border-color: rgba(212, 175, 55, 0.45); }
        100% { border-color: rgba(212, 175, 55, 0.15); }
    }
    
    .loading-pulse {
        animation: pulse-gold 2s infinite ease-in-out;
    }

    /* Customización de las pestañas (Tabs) */
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
        background-color: rgba(18, 24, 36, 0.4);
        padding: 6px;
        border-radius: 8px;
        border: 1px solid var(--border-color);
    }

    .stTabs [data-baseweb="tab"] {
        border-radius: 6px;
        padding: 6px 16px;
        background-color: transparent;
        color: var(--text-muted);
        font-weight: 500;
        transition: all 0.2s ease;
    }

    .stTabs [data-baseweb="tab"]:hover {
        color: var(--primary-gold);
    }

    .stTabs [aria-selected="true"] {
        background-color: rgba(212, 175, 55, 0.15) !important;
        color: var(--primary-gold) !important;
        border-bottom: 2px solid var(--primary-gold) !important;
    }
    </style>
    """
    st.markdown(css_content, unsafe_allow_html=True)

def parse_bible_reference(ref_text: str):
    """
    Analiza una referencia bíblica básica (ej. "Juan 3:16" o "Romanos 12:1-2")
    y devuelve un diccionario estructurado. Esto ayuda a refinar la entrada
    para la IA o estructurar plantillas de búsqueda.
    """
    ref_text = ref_text.strip()
    # Expresión regular para separar: Libro (incluye números iniciales), Capítulo, Versículos
    # Ej: "1 Juan 2:15-17" -> Group 1: "1 Juan", Group 2: "2", Group 3: "15-17"
    pattern = r"^([1-3]?\s*[A-Za-záéíóúÁÉÍÓÚñÑ]+(?:\s+[A-Za-záéíóúÁÉÍÓÚñÑ]+)*)\s+(\d+)(?::(\d+[-–]?\d*))?$"
    
    match = re.match(pattern, ref_text)
    if match:
        return {
            "valid": True,
            "book": match.group(1).strip(),
            "chapter": match.group(2),
            "verses": match.group(3) if match.group(3) else ""
        }
    return {
        "valid": False,
        "book": ref_text,
        "chapter": "",
        "verses": ""
    }

def format_exegesis_export(reference: str, depth: str, focus: str, content: str) -> str:
    """
    Genera un documento Markdown elegante y completo estructurado listo para exportar
    con metadatos académicos de la exégesis generada.
    """
    import datetime
    now_str = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    
    export_template = f"""# INFORME EXEGÉTICO BÍBLICO
    
---
**Pasaje Bíblico:** {reference}
**Profundidad del Análisis:** {depth}
**Enfoque de Estudio:** {focus}
**Fecha de Generación:** {now_str}
**Herramienta:** Asesor Teológico - Biblical Exegesis Bot
---

{content}

---
*Documento generado con fines académicos y de estudio ministerial.*
"""
    return export_template

from fpdf import FPDF
import datetime

class ExegesisPDF(FPDF):
    def header(self):
        # Fondo decorativo del encabezado (Azul Oscuro / Marino)
        self.set_fill_color(18, 24, 36)
        self.rect(0, 0, 210, 32, 'F')
        
        # Línea dorada divisoria
        self.set_fill_color(212, 175, 55)
        self.rect(0, 32, 210, 1.5, 'F')
        
        # Título
        self.set_y(8)
        self.set_font('Helvetica', 'B', 15)
        self.set_text_color(212, 175, 55) # Oro teológico
        self.cell(0, 8, 'INFORME EXEGÉTICO BÍBLICO', border=0, align='C', new_x="LMARGIN", new_y="NEXT")
        
        # Subtítulo
        self.set_font('Helvetica', 'I', 9)
        self.set_text_color(226, 232, 240) # Slate suave
        self.cell(0, 5, 'Asesor Teológico - Biblical Exegesis Bot', border=0, align='C', new_x="LMARGIN", new_y="NEXT")
        
        self.set_y(38) # Espacio base antes de comenzar a escribir

    def footer(self):
        self.set_y(-15)
        self.set_font('Helvetica', 'I', 8)
        self.set_text_color(148, 163, 184) # Gris atenuado
        self.cell(0, 10, f'Página {self.page_no()}/{{nb}} - Documento de Estudio Académico', align='C')

def generate_exegesis_pdf(reference: str, depth: str, focus: str, content: str) -> bytes:
    """
    Genera un archivo PDF elegantemente formateado del reporte exegético o léxico.
    Asegura inmunidad total a caídas de codificación por letras griegas o hebreas reemplazándolas
    mediante latin-1 con caracteres seguros o marcadores de transliteración.
    """
    pdf = ExegesisPDF()
    pdf.alias_nb_pages()
    pdf.add_page()
    
    # Tarjeta de Metadatos
    pdf.set_fill_color(248, 250, 252) # Gris claro
    pdf.set_draw_color(212, 175, 55) # Borde Oro
    pdf.set_line_width(0.3)
    pdf.rect(10, 38, 190, 22, 'FD')
    
    pdf.set_y(40)
    pdf.set_font('Helvetica', 'B', 9)
    pdf.set_text_color(30, 41, 59)
    
    now_str = datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
    
    # Limpiador de cadenas para evitar errores fatales de FPDF2 con unicode fuera de latin-1 (griego, hebreo)
    def clean_text(text: str) -> str:
        # Reemplazos tipográficos comunes
        text = text.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
        text = text.replace("—", "-").replace("–", "-")
        # Reemplazar símbolos exóticos o letras que se caen a caracteres equivalentes o signos de interrogación
        return text.encode('latin-1', 'replace').decode('latin-1')

    pdf.cell(95, 5, clean_text(f"Pasaje / Concepto: {reference}"), ln=0)
    pdf.cell(95, 5, clean_text(f"Fecha: {now_str}"), ln=1)
    pdf.cell(95, 5, clean_text(f"Profundidad: {depth}"), ln=0)
    pdf.cell(95, 5, clean_text(f"Enfoque Principal: {focus}"), ln=1)
    
    pdf.ln(10)
    
    # Procesar líneas de Markdown
    lines = content.split('\n')
    for line in lines:
        line = line.strip()
        if not line:
            pdf.ln(2.5)
            continue
            
        # Encabezado Nivel 1 (ej: # 1. Contexto)
        if line.startswith('# '):
            pdf.ln(4)
            pdf.set_font('Helvetica', 'B', 13)
            pdf.set_text_color(18, 24, 36) # Azul Oscuro
            pdf.multi_cell(0, 6, clean_text(line[2:]))
            pdf.ln(1.5)
            
        # Encabezado Nivel 2 (ej: ## Contexto Literario)
        elif line.startswith('## '):
            pdf.ln(3)
            pdf.set_font('Helvetica', 'B', 11)
            pdf.set_text_color(156, 122, 20) # Oro-marrón
            pdf.multi_cell(0, 5, clean_text(line[3:]))
            pdf.ln(1)
            
        # Encabezado Nivel 3 (ej: ### Análisis de la cláusula)
        elif line.startswith('### '):
            pdf.ln(2)
            pdf.set_font('Helvetica', 'B', 9.5)
            pdf.set_text_color(30, 41, 59)
            pdf.multi_cell(0, 5, clean_text(line[4:]))
            pdf.ln(0.5)
            
        # Listas / Viñetas
        elif line.startswith('- ') or line.startswith('* '):
            pdf.set_font('Helvetica', '', 9.5)
            pdf.set_text_color(51, 65, 85) # Slate
            bullet_char = "-"
            pdf.multi_cell(0, 4.5, clean_text(f"  {bullet_char} {line[2:]}"))
            
        # Bloques de citas
        elif line.startswith('>'):
            pdf.set_font('Helvetica', 'I', 9)
            pdf.set_text_color(71, 85, 105)
            quote_text = line[1:].strip()
            # Sangría sutil
            current_x = pdf.get_x()
            pdf.set_x(current_x + 6)
            pdf.multi_cell(178, 4.5, clean_text(quote_text))
            pdf.set_x(current_x)
            
        # Tablas o separadores rústicos de Markdown
        elif line.startswith('|'):
            # Ignorar líneas separadoras de tabla |---|
            if '-|' in line or '--' in line:
                continue
            pdf.set_font('Courier', '', 8.5) # Fuente monoespacio para alinear tablas básicas
            pdf.set_text_color(71, 85, 105)
            pdf.multi_cell(0, 4, clean_text(line))
            
        # Texto general
        else:
            pdf.set_font('Helvetica', '', 9.5)
            pdf.set_text_color(51, 65, 85)
            pdf.multi_cell(0, 4.8, clean_text(line))
            
    # Retornar bytes de PDF compilados
    return bytes(pdf.output())

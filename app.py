# app.py
import streamlit as st
import datetime
from system_prompt import SYSTEM_PROMPT
from openai_client import ExegesisOpenAIClient
from gemini_client import ExegesisGeminiClient
from utils import inject_custom_css, parse_bible_reference, format_exegesis_export, generate_exegesis_pdf

# Configuración de página de Streamlit
st.set_page_config(
    page_title="Asesor Teológico - Bot de Exégesis Bíblica",
    page_icon="📖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Inyectar estilos CSS premium
inject_custom_css()

# Inicializar estados de sesión para el Chat
if "messages" not in st.session_state:
    st.session_state.messages = []

# Inicializar estados de sesión para estudios
if "current_exegesis" not in st.session_state:
    st.session_state.current_exegesis = ""
if "current_ref" not in st.session_state:
    st.session_state.current_ref = ""

# ==================== BARRA LATERAL (SIDEBAR) ====================
with st.sidebar:
    st.markdown("<h2 style='text-align: center;'>📖 Asesor Teológico</h2>", unsafe_allow_html=True)
    st.markdown("<p style='text-align: center; color: #94A3B8; font-size: 0.9rem;'>Biblical Exegesis Bot v1.5</p>", unsafe_allow_html=True)
    st.markdown("---")
    
    # Configuración del Proveedor de IA
    st.subheader("🧠 Proveedor de IA")
    ai_provider = st.selectbox(
        "Seleccione el Proveedor:",
        options=["Google Gemini (AI Studio)", "OpenAI"],
        index=0
    )
    
    # Inicialización y validación del cliente según el proveedor
    if ai_provider == "OpenAI":
        client_test = ExegesisOpenAIClient()
        env_configured = client_test.is_configured()
        
        if env_configured:
            st.success("✓ Clave OpenAI cargada desde `.env`")
            user_api_key = None
        else:
            user_api_key = st.text_input(
                "Ingrese OpenAI API Key:",
                type="password",
                key="openai_api_key_input",
                help="Clave segura para comunicarse con la API de OpenAI."
            )
            if not user_api_key:
                st.warning("⚠️ Requiere OpenAI API Key.")
                
        api_key_to_use = user_api_key if not env_configured else None
        ai_client = ExegesisOpenAIClient(api_key=api_key_to_use)
        
        # Opciones de modelo para OpenAI
        selected_model = st.selectbox(
            "Modelo de OpenAI:",
            options=["gpt-4o", "gpt-4-turbo", "gpt-3.5-turbo"],
            index=0
        )
    else:
        # Google Gemini (AI Studio)
        client_test = ExegesisGeminiClient()
        env_configured = client_test.is_configured()
        
        if env_configured:
            st.success("✓ Clave Gemini cargada desde `.env`")
            user_api_key = None
        else:
            user_api_key = st.text_input(
                "Ingrese Gemini API Key:",
                type="password",
                key="gemini_api_key_input",
                help="Clave de Google AI Studio para comunicarse con la API de Gemini."
            )
            if not user_api_key:
                st.warning("⚠️ Requiere Gemini API Key.")
                
        api_key_to_use = user_api_key if not env_configured else None
        ai_client = ExegesisGeminiClient(api_key=api_key_to_use)
        
        # Opciones de modelo para Gemini
        selected_model = st.selectbox(
            "Modelo de Gemini:",
            options=["gemini-1.5-pro", "gemini-1.5-flash", "gemini-2.5-flash", "gemini-2.5-pro"],
            index=0
        )
    
    st.markdown("---")
    st.subheader("⚙️ Configuración del Análisis")
    
    # Profundidad de Exégesis
    exegesis_depth = st.selectbox(
        "Profundidad de Exégesis:",
        options=["Académica Profesional (Recomendada)", "Pastoral y Homilética", "Resumida y Esencial"],
        index=0
    )
    
    # Enfoque Hermenéutico Principal
    hermeneutic_focus = st.selectbox(
        "Enfoque Principal:",
        options=["Integral (5 Columnas)", "Linguístico y Crítica Textual", "Histórico-Cultural", "Teología Canónica", "Homilética y Sermonario"],
        index=0
    )
    
    # Temperatura del modelo
    model_temp = st.slider(
        "Precisión Creativa (Temperatura):",
        min_value=0.1,
        max_value=0.7,
        value=0.3,
        step=0.05,
        help="Temperaturas más bajas garantizan exégesis más rigurosas y apegadas al significado histórico-léxico."
    )
    
    st.markdown("---")
    st.markdown(
        """
        <div style='background-color: rgba(212, 175, 55, 0.05); padding: 12px; border-radius: 8px; border: 1px solid rgba(212, 175, 55, 0.15);'>
            <h4 style='color: #D4AF37; margin-top: 0;'>💡 Metodología Integrada</h4>
            <p style='font-size: 0.8rem; margin: 0; color: #E2E8F0;'>
                Este asistente aplica metodologías exegéticas formales para analizar los textos bíblicos considerando gramática, contexto, canonicidad y aplicación teológica.
            </p>
        </div>
        """,
        unsafe_allow_html=True
    )

# ==================== CONTENIDO PRINCIPAL ====================

# Banner superior premium
st.markdown(
    """
    <div class="premium-header">
        <h1>BIBLICAL EXEGESIS BOT</h1>
        <p>Erudición académica, lingüística y teológica al servicio de una exégesis rigurosa y pastoral de las Sagradas Escrituras.</p>
    </div>
    """,
    unsafe_allow_html=True
)

# Definir pestañas interactivas
tab_chat, tab_study, tab_vocab = st.tabs([
    "💬 Chat Exegético", 
    "📖 Estudio Estructurado", 
    "🔍 Analizador de Vocablos"
])

# ----------------- PESTAÑA 1: CHAT EXEGÉTICO -----------------
with tab_chat:
    st.markdown("### Conversación Académica Directa")
    st.caption("Pregunta libremente sobre gramática, contexto, variantes de manuscritos o temas doctrinales de cualquier pasaje.")
    
    # Mostrar historial de chat con diseño personalizado
    for message in st.session_state.messages:
        role_class = "chat-bubble-user" if message["role"] == "user" else "chat-bubble-assistant"
        role_icon = "👤" if message["role"] == "user" else "📖"
        role_name = "Tú" if message["role"] == "user" else "Exégeta"
        
        with st.chat_message(message["role"]):
            st.markdown(f"**{role_icon} {role_name}**")
            st.markdown(message["content"])
            
    # Entrada del Chat
    if prompt := st.chat_input("Escribe tu consulta teológica (ej. ¿Qué significa 'monogenes' en Juan 1:18? o Explica el trasfondo de Amós 5)"):
        # Mostrar el mensaje del usuario en el chat
        with st.chat_message("user"):
            st.markdown(f"**👤 Tú**")
            st.markdown(prompt)
            
        # Añadir al historial
        st.session_state.messages.append({"role": "user", "content": prompt})
        
        # Generar respuesta con streaming si el cliente está configurado
        if ai_client.is_configured():
            with st.chat_message("assistant"):
                st.markdown(f"**📖 Exégeta**")
                
                # Crear el prompt del usuario inyectando el contexto y las configuraciones elegidas
                structured_prompt = f"""
                [Configuraciones de la consulta]
                - Profundidad requerida: {exegesis_depth}
                - Enfoque metodológico principal: {hermeneutic_focus}
                
                [Consulta del Usuario]
                {prompt}
                """
                
                # Placeholder para streaming
                message_placeholder = st.empty()
                full_response = ""
                
                try:
                    # Stream call
                    for chunk in ai_client.get_completion_stream(
                        system_prompt=SYSTEM_PROMPT,
                        user_prompt=structured_prompt,
                        model=selected_model,
                        temperature=model_temp
                    ):
                        full_response += chunk
                        message_placeholder.markdown(full_response + "▌")
                    message_placeholder.markdown(full_response)
                    
                    # Guardar respuesta en historial
                    st.session_state.messages.append({"role": "assistant", "content": full_response})
                except Exception as e:
                    st.error(f"Error al procesar la solicitud: {str(e)}")
        else:
            st.error(f"⚠️ La clave de API de {ai_provider} no está configurada. Por favor, ingrésela en la barra lateral.")

# ----------------- PESTAÑA 2: ESTUDIO ESTRUCTURADO -----------------
with tab_study:
    st.markdown("### Generador de Exégesis Multidimensional")
    st.caption("Introduce un pasaje bíblico para obtener un estudio sistemático y estructurado en base a nuestra metodología de 5 columnas.")
    
    col1, col2 = st.columns([1, 2])
    
    with col1:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-title">📖 Configurar Pasaje</div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        with st.form("study_form"):
            ref_input = st.text_input(
                "Pasaje Bíblico a Analizar:",
                placeholder="ej. Romanos 12:1-2 o Génesis 1:1-3",
                help="Escriba el libro, capítulo y versículos del pasaje que desea estudiar a fondo."
            )
            
            context_notes = st.text_area(
                "Notas o Enfoque Especial (Opcional):",
                placeholder="ej. Prestar especial atención a la estructura literaria, o analizar el significado de las raíces gramaticales específicas en este texto.",
                height=150
            )
            
            submit_study = st.form_submit_button("Generar Exégesis Completa")
            
        # Analizar preliminarmente la referencia si se introduce
        if ref_input:
            parsed = parse_bible_reference(ref_input)
            if parsed["valid"]:
                st.info(f"✓ Referencia interpretada: **{parsed['book']}** | Cap. **{parsed['chapter']}** | Vers. **{parsed['verses']}**")
            else:
                st.warning("⚠️ Referencia libre. Intentaremos analizarla de igual forma.")
                
    with col2:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-title">📝 Reporte Exegético Terminado</div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        if submit_study:
            if not ref_input:
                st.error("Por favor, introduzca un pasaje bíblico válido para iniciar el estudio.")
            elif not ai_client.is_configured():
                st.error(f"⚠️ La clave de API de {ai_provider} no está configurada. Ingrésela en la barra lateral.")
            else:
                # Armar prompt de estudio
                study_prompt = f"""
                Realiza una exégesis exhaustiva y rigurosa del siguiente pasaje bíblico:
                
                REFERENCIA: {ref_input}
                PROFUNDIDAD: {exegesis_depth}
                ENFOQUE PRINCIPAL: {hermeneutic_focus}
                """
                if context_notes:
                    study_prompt += f"\nENFOQUE ADICIONAL REQUERIDO POR EL USUARIO: {context_notes}\n"
                
                study_prompt += """
                Sigue de manera muy estricta el Método de 5 Columnas detallado en las directrices del sistema:
                1. Contexto Literario y Estructural
                2. Análisis Textual y Lingüístico (Hebr/Grie)
                3. Contexto Histórico y Cultural
                4. Síntesis Teológica y Canónica
                5. Aplicación Homilética y Pastoral
                
                Proporciona un resultado impecable, detallado y listo para el estudio teológico formal.
                """
                
                # Ejecutar llamada con barra de progreso
                with st.spinner("Realizando análisis lingüístico, histórico y teológico..."):
                    try:
                        exegesis_result = ai_client.get_completion(
                            system_prompt=SYSTEM_PROMPT,
                            user_prompt=study_prompt,
                            model=selected_model,
                            temperature=model_temp
                        )
                        
                        st.session_state.current_exegesis = exegesis_result
                        st.session_state.current_ref = ref_input
                        
                    except Exception as e:
                        st.error(f"Error durante el análisis: {str(e)}")
                        
        # Mostrar el estudio si ya está generado en el estado de sesión
        if st.session_state.current_exegesis:
            # Botones de exportación
            col_exp_1, col_exp_2 = st.columns([1, 1])
            with col_exp_1:
                export_text = format_exegesis_export(
                    reference=st.session_state.current_ref,
                    depth=exegesis_depth,
                    focus=hermeneutic_focus,
                    content=st.session_state.current_exegesis
                )
                st.download_button(
                    label="⬇️ Descargar Reporte (.md)",
                    data=export_text,
                    file_name=f"exegesis_{st.session_state.current_ref.replace(' ', '_').replace(':', '_')}.md",
                    mime="text/markdown"
                )
            with col_exp_2:
                with st.spinner("Compilando PDF..."):
                    pdf_data = generate_exegesis_pdf(
                        reference=st.session_state.current_ref,
                        depth=exegesis_depth,
                        focus=hermeneutic_focus,
                        content=st.session_state.current_exegesis
                    )
                st.download_button(
                    label="⬇️ Descargar Reporte (.pdf)",
                    data=pdf_data,
                    file_name=f"exegesis_{st.session_state.current_ref.replace(' ', '_').replace(':', '_')}.pdf",
                    mime="application/pdf"
                )
            
            st.markdown("---")
            # Mostrar contenido del análisis
            st.markdown(st.session_state.current_exegesis)
        else:
            st.info("Configure el pasaje bíblico en la columna de la izquierda y presione 'Generar Exégesis Completa' para ver los resultados aquí.")

# ----------------- PESTAÑA 3: ANALIZADOR DE VOCABLOS -----------------
with tab_vocab:
    st.markdown("### Analizador Lingüístico de Términos (Hebreo / Griego)")
    st.caption("Introduce un término o concepto bíblico clave para examinar su raíz original, etimología, rango semántico y relevancia teológica.")
    
    col_term_in, col_term_out = st.columns([1, 2])
    
    with col_term_in:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-title">🔍 Vocablo a Investigar</div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        term_to_analyze = st.text_input(
            "Término, palabra o concepto:",
            placeholder="ej. Hesed, Shalom, Logos, Kenosis, Justificación, Gracia",
            help="Puedes escribir el término transliterado, en español, o directamente en caracteres originales si cuentas con teclado hebreo/griego."
        )
        
        analyze_term_btn = st.button("Analizar Vocablo")
        
        st.markdown(
            """
            <div style='margin-top: 15px; font-size: 0.85rem; color: #94A3B8;'>
                <p><strong>Ejemplos recomendados para probar:</strong></p>
                <ul>
                    <li><code>Hesed</code> (Hebreo: Fidelidad amorosa pactada)</li>
                    <li><code>Logos</code> (Griego: Verbo, Palabra, Razón)</li>
                    <li><code>Kenosis</code> (Griego: Vaciamiento de sí mismo)</li>
                    <li><code>Shalom</code> (Hebreo: Paz total, plenitud)</li>
                    <li><code>Ekklesia</code> (Griego: Asamblea congregada, Iglesia)</li>
                </ul>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
    with col_term_out:
        st.markdown(
            """
            <div class="glass-card">
                <div class="card-title">📖 Resultado del Análisis Léxico</div>
            </div>
            """, 
            unsafe_allow_html=True
        )
        
        if analyze_term_btn:
            if not term_to_analyze:
                st.error("Por favor, introduzca un término para analizar.")
            elif not ai_client.is_configured():
                st.error(f"⚠️ La clave de API de {ai_provider} no está configurada. Ingrésela en la barra lateral.")
            else:
                vocab_prompt = f"""
                Realiza un análisis léxico, semántico e histórico riguroso de la siguiente palabra o concepto bíblico:
                
                TÉRMINO O CONCEPTO: {term_to_analyze}
                
                Estructura la respuesta meticulosamente de la siguiente forma:
                1. **Etimología y Raíz**: Idioma original (hebreo, arameo o griego), ortografía en caracteres originales (con vocales/acentos), transliteración fonética y número de Strong si corresponde.
                2. **Rango Semántico**: Lista con viñetas de todas las acepciones y matices posibles del término.
                3. **Uso Canónico Clave**: Ejemplos destacados de su aparición en el texto bíblico (Antiguo Testamento/Septuaginta o Nuevo Testamento) y cómo cambia su sentido en diferentes contextos.
                4. **Carga Teológica y Relevancia**: Significado teológico del concepto dentro del canon general y su importancia para la doctrina bíblica.
                5. **Resumen visual**: Una pequeña tabla markdown que resuma: Término, Transliteración, Significado Central y Pasaje Clave.
                
                Utiliza siempre un formato visual limpio, elegante e ideal para seminaristas.
                """
                
                with st.spinner(f"Analizando léxico de '{term_to_analyze}'..."):
                    try:
                        vocab_result = ai_client.get_completion(
                            system_prompt=SYSTEM_PROMPT,
                            user_prompt=vocab_prompt,
                            model=selected_model,
                            temperature=0.25 # Baja temperatura para máxima precisión lingüística
                        )
                        st.markdown(vocab_result)
                        
                        # Opción de descargar análisis
                        col_vocab_dl1, col_vocab_dl2 = st.columns([1, 1])
                        with col_vocab_dl1:
                            st.download_button(
                                label="⬇️ Descargar Análisis (.md)",
                                data=format_exegesis_export(f"Análisis de Vocablo: {term_to_analyze}", "Lingüístico", "Léxico", vocab_result),
                                file_name=f"vocab_{term_to_analyze.replace(' ', '_')}.md",
                                mime="text/markdown"
                            )
                        with col_vocab_dl2:
                            with st.spinner("Compilando PDF..."):
                                vocab_pdf_data = generate_exegesis_pdf(
                                    reference=f"Análisis de Vocablo: {term_to_analyze}",
                                    depth="Lingüístico / Semántico",
                                    focus="Análisis Léxico de Término",
                                    content=vocab_result
                                )
                            st.download_button(
                                label="⬇️ Descargar Análisis (.pdf)",
                                data=vocab_pdf_data,
                                file_name=f"vocab_{term_to_analyze.replace(' ', '_')}.pdf",
                                mime="application/pdf"
                            )
                    except Exception as e:
                        st.error(f"Error al analizar el vocablo: {str(e)}")
        else:
            st.info("Escriba un término a la izquierda y presione 'Analizar Vocablo' para ver el estudio léxico aquí.")

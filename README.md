# Biblical Exegesis Bot (Asesor Teológico) 📖✨

Un bot interactivo de exégesis bíblica premium de nivel profesional desarrollado en **Streamlit** e integrado con **OpenAI (GPT-4o)**. Ofrece análisis profundos, lingüísticos (hebreo y griego antiguos), contextuales, canónicos e históricos para académicos, pastores, seminaristas y personas interesadas en el estudio serio de las Sagradas Escrituras.

---

## 🌟 Características Principales

*   **Diseño Premium con Estética Excepcional:** Interfaz oscura sofisticada con acentos dorados (`#D4AF37`), tarjetas difuminadas estilo **glassmorphism** y micro-animaciones fluidas e interactivas.
*   **Método de Exégesis Multidimensional (5 Columnas):** Generación automática de análisis estructurados que incluyen:
    1.  *Contexto Literario y Estructural:* Género, bosquejo literario y progresión argumentativa.
    2.  *Análisis Lingüístico:* Estudio riguroso de palabras en lenguas originales (hebreo/griego), crítica textual y desgloses gramaticales.
    3.  *Contexto Histórico-Cultural:* El trasfondo geográfico, sociopolítico e ideológico del pasaje.
    4.  *Síntesis Teológica y Canónica:* Relaciones temáticas generales, tipologías y teología del pacto.
    5.  *Aplicación Homilética:* Principios homiléticos atemporales y bosquejos para sermones/clases.
*   **Chat Académico Interactivo:** Realiza consultas en streaming fluido con memoria contextual sobre temas doctrinales difíciles o variantes textuales complejas.
*   **Analizador de Vocablos (Diccionario):** Permite profundizar en raíces específicas (ej. *Hesed, Shalom, Logos, Kenosis*) y devuelve etimologías detalladas, números de Strong, usos bíblicos y significados teológicos.
*   **Exportación de Reportes:** Permite descargar los estudios directamente en formato Markdown (`.md`) estructurado académicamente con un solo clic.

---

## 📂 Estructura del Proyecto

```text
biblical-exegesis-bot/
├── .streamlit/
│   └── config.toml        # Configuración visual de Streamlit (Tema Oscuro + Oro)
├── app.py                 # Aplicación principal y UI interactiva
├── system_prompt.py       # Prompt del sistema especializado de exégesis académica
├── openai_client.py       # Enlace con OpenAI API con soporte de Streaming
├── utils.py               # Estilos personalizados (CSS), utilidades y exportación
├── requirements.txt       # Librerías necesarias de Python
├── .env.example           # Plantilla para configuración de entorno
├── Dockerfile             # Configuración optimizada para contenedor de producción
└── README.md              # Este archivo con instrucciones
```

---

## ⚙️ Instalación y Uso Local

### Requisitos Previos

*   Python 3.10 o superior instalado en el sistema.
*   Una API Key de OpenAI activa.

### Pasos de Configuración

1.  **Navegar al directorio de la aplicación:**
    ```bash
    cd biblical-exegesis-bot
    ```

2.  **Crear y activar un entorno virtual (Recomendado):**
    ```bash
    # En Windows (PowerShell)
    python -m venv venv
    .\venv\Scripts\Activate.ps1

    # En macOS/Linux
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar las dependencias necesarias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configurar variables de entorno:**
    *   Duplica el archivo `.env.example` y renombralo a `.env`:
        ```bash
        cp .env.example .env
        ```
    *   Abre el archivo `.env` en tu editor favorito e ingresa tu API Key:
        ```env
        OPENAI_API_KEY=tu_api_key_real_de_openai
        OPENAI_MODEL=gpt-4o
        ```

5.  **Iniciar la aplicación Streamlit:**
    ```bash
    streamlit run app.py
    ```
    La aplicación se abrirá automáticamente en tu navegador predeterminado en `http://localhost:8501`.

---

## 🐳 Ejecución con Docker

Si prefieres ejecutar el bot dentro de un contenedor Docker aislado, puedes hacerlo de la siguiente forma:

### Construir la imagen Docker:
```bash
docker build -t biblical-exegesis-bot .
```

### Ejecutar el contenedor:
*Pasando tu API key como variable de entorno:*
```bash
docker run -d -p 8501:8501 -e OPENAI_API_KEY="tu_api_key_real" --name exegesis_bot biblical-exegesis-bot
```

*O bien, si ya tienes un archivo `.env` configurado:*
```bash
docker run -d -p 8501:8501 --env-file .env --name exegesis_bot biblical-exegesis-bot
```

Accede a la aplicación en `http://localhost:8501`.

---

## 🎓 Metodología Teológica Empleada

Este sistema no genera respuestas aleatorias. Está estructurado para emular los procesos formales de estudio teológico:
*   **Fidelidad a las lenguas originales:** Proporciona los caracteres en alfabeto hebreo/griego con transliteración para asegurar la transparencia semántica.
*   **Balance hermenéutico:** No toma partido dogmático ciego; expone los debates teológicos prominentes citando las diferentes corrientes cuando el texto es controversial o debatible.
*   **Enfoque no moralista:** Se prioriza la exégesis (extraer el significado del texto según su autor original) sobre la eiségesis (insertar significados modernos al texto), garantizando aplicaciones teológicas fundamentadas y responsables.

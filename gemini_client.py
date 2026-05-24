# gemini_client.py
import os
import google.generativeai as genai
from dotenv import load_dotenv

# Cargar variables de entorno del archivo .env
load_dotenv()

class ExegesisGeminiClient:
    """
    Cliente especializado de Google Gemini (AI Studio) para realizar consultas de exégesis bíblica.
    Soporta la clave de API desde el entorno (.env) o ingresada dinámicamente por el usuario.
    """
    def __init__(self, api_key: str = None):
        # Intentar obtener la clave de API en el siguiente orden de prioridad:
        # 1. Clave pasada explícitamente en el constructor (desde la UI).
        # 2. Clave de la variable de entorno.
        raw_key = api_key or os.getenv("GEMINI_API_KEY")
        
        self.api_key = None
        self.configured = False
        
        if raw_key:
            cleaned_key = raw_key.strip()
            if cleaned_key and cleaned_key != "your_gemini_api_key_here":
                self.api_key = cleaned_key
                try:
                    # Configurar la API de Google Generative AI
                    genai.configure(api_key=self.api_key)
                    self.configured = True
                except Exception:
                    self.configured = False
                    
        self.default_model = os.getenv("GEMINI_MODEL", "gemini-1.5-pro")

    def is_configured(self) -> bool:
        """Verifica si la clave de API de Gemini está debidamente configurada."""
        return self.configured

    def get_completion_stream(self, system_prompt: str, user_prompt: str, model: str = None, temperature: float = 0.3):
        """
        Realiza una llamada en streaming a la API de Gemini y produce fragmentos en tiempo real.
        """
        if not self.is_configured():
            raise ValueError(
                "La clave de API de Google Gemini no está configurada. "
                "Por favor, configure el archivo .env o ingrese su clave en la barra lateral."
            )

        model_name = model or self.default_model

        try:
            # Configurar el modelo pasándole las instrucciones de sistema (system_prompt)
            model_instance = genai.GenerativeModel(
                model_name=model_name,
                system_instruction=system_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature
                )
            )
            
            # Generar contenido en streaming
            response = model_instance.generate_content(user_prompt, stream=True)
            for chunk in response:
                if chunk.text is not None:
                    yield chunk.text
        except Exception as e:
            raise RuntimeError(f"Error al conectar con la API de Google Gemini: {str(e)}")

    def get_completion(self, system_prompt: str, user_prompt: str, model: str = None, temperature: float = 0.3) -> str:
        """
        Llamada síncrona/estándar a la API de Google Gemini. Devuelve el texto completo de la respuesta.
        """
        if not self.is_configured():
            raise ValueError(
                "La clave de API de Google Gemini no está configurada. "
                "Por favor, configure el archivo .env o ingrese su clave en la barra lateral."
            )

        model_name = model or self.default_model

        try:
            # Configurar el modelo pasándole las instrucciones de sistema (system_prompt)
            model_instance = genai.GenerativeModel(
                model_name=model_name,
                system_instruction=system_prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature
                )
            )
            
            # Generar contenido síncrono
            response = model_instance.generate_content(user_prompt, stream=False)
            return response.text
        except Exception as e:
            raise RuntimeError(f"Error al conectar con la API de Google Gemini: {str(e)}")

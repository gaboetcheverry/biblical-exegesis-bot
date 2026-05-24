# openai_client.py
import os
from openai import OpenAI
from dotenv import load_dotenv

# Cargar variables de entorno del archivo .env
load_dotenv()

class ExegesisOpenAIClient:
    """
    Cliente especializado de OpenAI para realizar consultas de exégesis bíblica.
    Soporta la clave de API desde el entorno (.env) o ingresada dinámicamente por el usuario.
    """
    def __init__(self, api_key: str = None):
        # Intentar obtener la clave de API en el siguiente orden de prioridad:
        # 1. Clave pasada explícitamente en el constructor (desde la UI).
        # 2. Clave de la variable de entorno.
        raw_key = api_key or os.getenv("OPENAI_API_KEY")
        
        # Limpiar y validar que no sea una clave de marcador de posición o vacía
        self.api_key = None
        if raw_key:
            cleaned_key = raw_key.strip()
            if cleaned_key and cleaned_key != "your_openai_api_key_here":
                self.api_key = cleaned_key
                
        self.default_model = os.getenv("OPENAI_MODEL", "gpt-4o")
        
        self.client = None
        if self.api_key:
            self.client = OpenAI(api_key=self.api_key)

    def is_configured(self) -> bool:
        """Verifica si la clave de API está configurada."""
        return self.client is not None

    def get_completion_stream(self, system_prompt: str, user_prompt: str, model: str = None, temperature: float = 0.3):
        """
        Realiza una llamada streaming a la API de OpenAI y produce fragmentos en tiempo real.
        El valor predeterminado de temperatura es bajo (0.3) para priorizar la precisión exegética y el rigor léxico.
        """
        if not self.is_configured():
            raise ValueError(
                "La clave de API de OpenAI no está configurada. "
                "Por favor, configure el archivo .env o ingrese su clave de API en la barra lateral."
            )

        model_name = model or self.default_model

        try:
            response = self.client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature,
                stream=True
            )
            for chunk in response:
                content = chunk.choices[0].delta.content
                if content is not None:
                    yield content
        except Exception as e:
            raise RuntimeError(f"Error al conectar con la API de OpenAI: {str(e)}")

    def get_completion(self, system_prompt: str, user_prompt: str, model: str = None, temperature: float = 0.3) -> str:
        """
        Llamada síncrona/estándar a la API de OpenAI. Devuelve la respuesta de texto completa.
        """
        if not self.is_configured():
            raise ValueError(
                "La clave de API de OpenAI no está configurada. "
                "Por favor, configure el archivo .env o ingrese su clave de API en la barra lateral."
            )

        model_name = model or self.default_model

        try:
            response = self.client.chat.completions.create(
                model=model_name,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                temperature=temperature,
                stream=False
            )
            return response.choices[0].message.content
        except Exception as e:
            raise RuntimeError(f"Error al conectar con la API de OpenAI: {str(e)}")

# Placeholder for Playwright integration
"""
Módulo de servicios para automatización web con Playwright
Preparado para integración futura con el sistema administrativo
"""

import asyncio
from typing import List, Dict, Optional
from dataclasses import dataclass
from datetime import datetime
import logging

# Configuración de logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ConfiguracionAutomatizacion:
    """Clase para almacenar la configuración de una automatización"""
    id: int
    nombre: str
    url_login: str
    url_destino: Optional[str]
    descripcion: Optional[str]
    campos_login: List[Dict[str, str]]
    acciones_post_login: List[Dict[str, str]]

class AutomatizacionService:
    """Servicio principal para manejar automatizaciones web"""
    
    def __init__(self):
        self.browser = None
        self.page = None
        self.is_initialized = False
    
    async def inicializar_browser(self, headless: bool = True):
        """
        Inicializar el navegador Playwright
        Args:
            headless: Si el navegador debe ejecutarse en modo headless
        """
        try:
            # Importación dinámica para evitar errores si Playwright no está instalado
            from playwright.async_api import async_playwright
            
            self.playwright = await async_playwright().start()
            self.browser = await self.playwright.chromium.launch(
                headless=headless,
                args=['--no-sandbox', '--disable-dev-shm-usage']
            )
            self.page = await self.browser.new_page()
            self.is_initialized = True
            logger.info("Navegador Playwright inicializado correctamente")
            
        except ImportError:
            logger.error("Playwright no está instalado. Ejecuta: pip install playwright && playwright install")
            raise
        except Exception as e:
            logger.error(f"Error al inicializar el navegador: {str(e)}")
            raise
    
    async def cerrar_browser(self):
        """Cerrar el navegador y liberar recursos"""
        try:
            if self.browser:
                await self.browser.close()
            if hasattr(self, 'playwright'):
                await self.playwright.stop()
            self.is_initialized = False
            logger.info("Navegador cerrado correctamente")
        except Exception as e:
            logger.error(f"Error al cerrar el navegador: {str(e)}")
    
    async def ejecutar_automatizacion(self, configuracion: ConfiguracionAutomatizacion) -> Dict[str, any]:
        """
        Ejecutar una automatización completa
        Args:
            configuracion: Configuración de la automatización a ejecutar
        Returns:
            Dict con el resultado de la ejecución
        """
        if not self.is_initialized:
            await self.inicializar_browser()
        
        resultado = {
            'exitoso': False,
            'mensaje': '',
            'timestamp': datetime.now().isoformat(),
            'configuracion_id': configuracion.id,
            'pasos_ejecutados': []
        }
        
        try:
            # Paso 1: Navegar a la URL de login
            await self._navegar_a_login(configuracion.url_login)
            resultado['pasos_ejecutados'].append('Navegación a login exitosa')
            
            # Paso 2: Ejecutar campos de login
            await self._ejecutar_campos_login(configuracion.campos_login)
            resultado['pasos_ejecutados'].append('Campos de login completados')
            
            # Paso 3: Ejecutar acciones post-login
            await self._ejecutar_acciones_post_login(configuracion.acciones_post_login)
            resultado['pasos_ejecutados'].append('Acciones post-login completadas')
            
            # Paso 4: Navegar a URL destino si existe
            if configuracion.url_destino:
                await self._navegar_a_destino(configuracion.url_destino)
                resultado['pasos_ejecutados'].append('Navegación a destino completada')
            
            resultado['exitoso'] = True
            resultado['mensaje'] = 'Automatización ejecutada exitosamente'
            logger.info(f"Automatización {configuracion.nombre} ejecutada correctamente")
            
        except Exception as e:
            resultado['mensaje'] = f"Error en la automatización: {str(e)}"
            logger.error(f"Error en automatización {configuracion.nombre}: {str(e)}")
        
        return resultado
    
    async def _navegar_a_login(self, url_login: str):
        """Navegar a la URL de login"""
        try:
            await self.page.goto(url_login, wait_until='networkidle')
            logger.info(f"Navegación exitosa a: {url_login}")
        except Exception as e:
            logger.error(f"Error al navegar a {url_login}: {str(e)}")
            raise
    
    async def _ejecutar_campos_login(self, campos_login: List[Dict[str, str]]):
        """Ejecutar los campos de login configurados"""
        for campo in campos_login:
            try:
                selector = campo['selector_html']
                valor = campo.get('valor_dinamico', '')
                
                # Esperar a que el elemento esté disponible
                await self.page.wait_for_selector(selector, timeout=10000)
                
                # Limpiar el campo y escribir el valor
                await self.page.fill(selector, valor)
                logger.info(f"Campo {selector} completado con valor: {valor}")
                
            except Exception as e:
                logger.error(f"Error al completar campo {selector}: {str(e)}")
                raise
    
    async def _ejecutar_acciones_post_login(self, acciones: List[Dict[str, str]]):
        """Ejecutar las acciones post-login configuradas"""
        for accion in acciones:
            try:
                tipo_accion = accion['tipo_accion']
                selector = accion['selector_html']
                valor = accion.get('valor_dinamico', '')
                
                # Esperar a que el elemento esté disponible
                await self.page.wait_for_selector(selector, timeout=10000)
                
                if tipo_accion == 'fill':
                    await self.page.fill(selector, valor)
                    logger.info(f"Acción fill completada en {selector}")
                    
                elif tipo_accion == 'click':
                    await self.page.click(selector)
                    logger.info(f"Acción click completada en {selector}")
                    
                elif tipo_accion == 'upload':
                    # Para uploads, el valor debe ser la ruta del archivo
                    await self.page.set_input_files(selector, valor)
                    logger.info(f"Acción upload completada en {selector}")
                
                # Pequeña pausa entre acciones
                await asyncio.sleep(1)
                
            except Exception as e:
                logger.error(f"Error en acción {tipo_accion} en {selector}: {str(e)}")
                raise
    
    async def _navegar_a_destino(self, url_destino: str):
        """Navegar a la URL destino después del login"""
        try:
            await self.page.goto(url_destino, wait_until='networkidle')
            logger.info(f"Navegación exitosa a destino: {url_destino}")
        except Exception as e:
            logger.error(f"Error al navegar a destino {url_destino}: {str(e)}")
            raise
    
    async def tomar_screenshot(self, ruta_archivo: str):
        """Tomar una captura de pantalla de la página actual"""
        try:
            await self.page.screenshot(path=ruta_archivo)
            logger.info(f"Screenshot guardado en: {ruta_archivo}")
        except Exception as e:
            logger.error(f"Error al tomar screenshot: {str(e)}")
    
    async def obtener_texto_elemento(self, selector: str) -> str:
        """Obtener el texto de un elemento específico"""
        try:
            elemento = await self.page.query_selector(selector)
            if elemento:
                return await elemento.text_content()
            return ""
        except Exception as e:
            logger.error(f"Error al obtener texto del elemento {selector}: {str(e)}")
            return ""

# Función de utilidad para crear configuración desde la base de datos
def crear_configuracion_desde_db(url_automatizacion) -> ConfiguracionAutomatizacion:
    """
    Crear una configuración de automatización desde un objeto de base de datos
    Args:
        url_automatizacion: Objeto URLAutomatizacion de SQLAlchemy
    Returns:
        ConfiguracionAutomatizacion
    """
    campos_login = [
        {
            'selector_html': campo.selector_html,
            'valor_dinamico': campo.valor_dinamico or ''
        }
        for campo in url_automatizacion.campos_login
    ]
    
    acciones_post_login = [
        {
            'tipo_accion': accion.tipo_accion,
            'selector_html': accion.selector_html,
            'valor_dinamico': accion.valor_dinamico or ''
        }
        for accion in url_automatizacion.acciones_post_login
    ]
    
    return ConfiguracionAutomatizacion(
        id=url_automatizacion.id,
        nombre=url_automatizacion.nombre,
        url_login=url_automatizacion.url_login,
        url_destino=url_automatizacion.url_destino,
        descripcion=url_automatizacion.descripcion,
        campos_login=campos_login,
        acciones_post_login=acciones_post_login
    ) 
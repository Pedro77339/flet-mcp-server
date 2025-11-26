"""
Controles de video para Flet 0.28.3
- VideoImage: Control simple para mostrar frames de video con manejo de memoria
- VideoPlayer: Control completo con reproducción, streaming y gestión avanzada
"""
import base64
import flet as ft
from typing import Optional, Callable
from collections import deque
import threading
import time


class VideoImage:
    """
    Control de imagen optimizado para mostrar frames de video.
    Soporta actualización de frames con manejo eficiente de memoria.
    
    Métodos disponibles:
    - update_frame_simple(): Sin compresión (más rápido, más memoria)
    - update_frame_compressed(): Con compresión JPEG (menos memoria, más CPU)
    """
    
    def __init__(
        self,
        page: ft.Page,
        width: int = 640,
        height: int = 480,
        fit: ft.ImageFit = ft.ImageFit.CONTAIN,
        max_buffer_frames: int = 5,
        auto_cleanup: bool = True,
        cleanup_interval: int = 100
    ):
        """
        Args:
            page: Página de Flet
            width: Ancho del control
            height: Alto del control
            fit: Modo de ajuste de imagen
            max_buffer_frames: Máximo de frames en buffer (para limpieza)
            auto_cleanup: Limpieza automática de memoria
            cleanup_interval: Cada cuántos frames hacer limpieza automática
        """
        self.page = page
        self.width = width
        self.height = height
        self.fit = fit
        self.max_buffer_frames = max_buffer_frames
        self.auto_cleanup = auto_cleanup
        self.cleanup_interval = cleanup_interval
        
        # Buffer de frames (solo para tracking, no almacenamos los datos)
        self.frame_buffer = deque(maxlen=max_buffer_frames)
        self.frame_count = 0
        self.last_frame_base64 = None
        
        # Crear el widget Image
        self.image_widget = ft.Image(
            width=width,
            height=height,
            fit=fit
        )
        
        # Estadísticas
        self.stats = {
            'frames_updated': 0,
            'frames_dropped': 0,
            'memory_cleanups': 0
        }
    
    def get_widget(self) -> ft.Image:
        """Obtener el widget Image para agregar a la página"""
        return self.image_widget
    
    def update_frame_simple(
        self,
        frame_base64: str,
        update_page: bool = True
    ) -> bool:
        """
        Actualizar frame SIN compresión (método simple).
        Más rápido pero usa más memoria.
        
        Args:
            frame_base64: Frame codificado en base64 (PNG o JPEG)
            update_page: Si actualizar la página automáticamente
            
        Returns:
            True si se actualizó correctamente
        """
        try:
            # Actualizar el widget
            self.image_widget.src_base64 = frame_base64
            self.last_frame_base64 = frame_base64
            
            # Tracking del buffer
            self.frame_buffer.append(time.time())
            self.frame_count += 1
            self.stats['frames_updated'] += 1
            
            # Limpieza automática si está habilitada
            if self.auto_cleanup and self.frame_count % self.cleanup_interval == 0:
                self._cleanup_memory()
            
            # Actualizar página si se solicita
            if update_page:
                self.page.update()
            
            return True
            
        except Exception as e:
            self.stats['frames_dropped'] += 1
            print(f"Error actualizando frame: {e}")
            return False
    
    def update_frame_compressed(
        self,
        frame_data,
        quality: int = 80,
        update_page: bool = True,
        use_pil: bool = True
    ) -> bool:
        """
        Actualizar frame CON compresión JPEG (método optimizado).
        Usa menos memoria pero requiere más CPU.
        
        Args:
            frame_data: Puede ser:
                - numpy array (cv2/numpy)
                - bytes de imagen
                - PIL Image
            quality: Calidad JPEG (1-100, recomendado 70-85)
            update_page: Si actualizar la página automáticamente
            use_pil: Usar PIL si está disponible (más eficiente)
            
        Returns:
            True si se actualizó correctamente
        """
        try:
            # Intentar importar librerías de compresión
            frame_base64 = None
            
            # Método 1: PIL (recomendado)
            if use_pil:
                try:
                    from PIL import Image
                    import io
                    
                    # Convertir a PIL Image si es necesario
                    if isinstance(frame_data, bytes):
                        pil_image = Image.open(io.BytesIO(frame_data))
                    elif hasattr(frame_data, 'shape'):  # numpy array
                        import numpy as np
                        pil_image = Image.fromarray(frame_data)
                    else:
                        pil_image = frame_data
                    
                    # Comprimir a JPEG
                    buffer = io.BytesIO()
                    pil_image.save(buffer, format='JPEG', quality=quality, optimize=True)
                    frame_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
                    
                except ImportError:
                    use_pil = False
            
            # Método 2: OpenCV (alternativa)
            if not frame_base64:
                try:
                    import cv2
                    import numpy as np
                    
                    # Convertir a numpy array si es necesario
                    if isinstance(frame_data, bytes):
                        nparr = np.frombuffer(frame_data, np.uint8)
                        frame_array = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                    elif hasattr(frame_data, 'shape'):
                        frame_array = frame_data
                    else:
                        raise ValueError("Formato de frame no soportado")
                    
                    # Comprimir a JPEG
                    encode_params = [cv2.IMWRITE_JPEG_QUALITY, quality]
                    _, buffer = cv2.imencode('.jpg', frame_array, encode_params)
                    frame_base64 = base64.b64encode(buffer.tobytes()).decode('utf-8')
                    
                except ImportError:
                    raise ImportError(
                        "Se requiere PIL o OpenCV para compresión. "
                        "Instala con: pip install pillow opencv-python"
                    )
            
            # Actualizar el frame usando el método simple
            return self.update_frame_simple(frame_base64, update_page)
            
        except Exception as e:
            self.stats['frames_dropped'] += 1
            print(f"Error comprimiendo frame: {e}")
            return False
    
    def _cleanup_memory(self):
        """Limpiar memoria liberando referencias antiguas"""
        try:
            # Limpiar buffer antiguo (deque ya maneja esto automáticamente)
            old_size = len(self.frame_buffer)
            self.frame_buffer.clear()
            
            # Forzar garbage collection si hay muchos frames
            if self.frame_count > 1000:
                import gc
                gc.collect()
            
            self.stats['memory_cleanups'] += 1
            
        except Exception as e:
            print(f"Error en limpieza de memoria: {e}")
    
    def clear_buffer(self):
        """Limpiar buffer de frames manualmente"""
        self.frame_buffer.clear()
        self.frame_count = 0
    
    def cleanup(self):
        """Liberar TODA la memoria y recursos"""
        self.clear_buffer()
        self.last_frame_base64 = None
        self.image_widget.src_base64 = None
        
        # Forzar garbage collection
        import gc
        gc.collect()
    
    def get_stats(self) -> dict:
        """Obtener estadísticas de uso"""
        return {
            **self.stats,
            'buffer_size': len(self.frame_buffer),
            'total_frames': self.frame_count
        }


class VideoPlayer:
    """
    Control completo de video con reproducción, streaming y gestión avanzada.
    Soporta carga desde URL, archivo local y streaming de frames.
    """
    
    def __init__(
        self,
        page: ft.Page,
        width: int = 640,
        height: int = 480,
        autoplay: bool = False,
        max_buffer_frames: int = 30,
        on_loaded: Optional[Callable] = None,
        on_play: Optional[Callable] = None,
        on_pause: Optional[Callable] = None,
        on_ended: Optional[Callable] = None,
        on_error: Optional[Callable[[str], None]] = None,
        on_time_update: Optional[Callable[[float], None]] = None
    ):
        """
        Args:
            page: Página de Flet
            width: Ancho del control
            height: Alto del control
            autoplay: Reproducir automáticamente al cargar
            max_buffer_frames: Máximo de frames en buffer
            on_loaded: Callback cuando el video termina de cargar
            on_play: Callback cuando inicia la reproducción
            on_pause: Callback cuando se pausa
            on_ended: Callback cuando el video termina
            on_error: Callback cuando hay un error (recibe mensaje)
            on_time_update: Callback cada frame (recibe tiempo actual)
        """
        self.page = page
        self.width = width
        self.height = height
        self.autoplay = autoplay
        self.max_buffer_frames = max_buffer_frames
        
        # Callbacks
        self.on_loaded = on_loaded
        self.on_play = on_play
        self.on_pause = on_pause
        self.on_ended = on_ended
        self.on_error = on_error
        self.on_time_update = on_time_update
        
        # Estado interno
        self.is_playing = False
        self.is_paused = False
        self.current_time = 0.0
        self.duration = 0.0
        self.volume = 1.0
        
        # Video source
        self.video_source = None
        self.video_capture = None
        
        # Usar VideoImage internamente para mostrar frames
        self.video_image = VideoImage(
            page=page,
            width=width,
            height=height,
            max_buffer_frames=max_buffer_frames,
            auto_cleanup=True
        )
        
        # Threading para reproducción
        self.playback_thread = None
        self.stop_event = threading.Event()
        
        # Estadísticas
        self.stats = {
            'frames_rendered': 0,
            'frames_dropped': 0,
            'playback_time': 0.0
        }
    
    def get_widget(self) -> ft.Image:
        """Obtener el widget Image para agregar a la página"""
        return self.video_image.get_widget()
    
    def load_video(self, source: str):
        """
        Cargar video desde URL o archivo local.
        
        Args:
            source: URL o ruta de archivo
        """
        try:
            self.video_source = source
            
            # Intentar abrir con OpenCV si está disponible
            try:
                import cv2
                self.video_capture = cv2.VideoCapture(source)
                
                if not self.video_capture.isOpened():
                    raise ValueError(f"No se pudo abrir el video: {source}")
                
                # Obtener duración
                fps = self.video_capture.get(cv2.CAP_PROP_FPS)
                frame_count = self.video_capture.get(cv2.CAP_PROP_FRAME_COUNT)
                if fps > 0:
                    self.duration = frame_count / fps
                
                # Callback de carga
                if self.on_loaded:
                    self.on_loaded()
                
                # Autoplay si está habilitado
                if self.autoplay:
                    self.play()
                    
            except ImportError:
                # Si no hay OpenCV, solo guardar la fuente
                # El usuario deberá usar update_frame() manualmente
                if self.on_loaded:
                    self.on_loaded()
                    
        except Exception as e:
            error_msg = f"Error cargando video: {str(e)}"
            if self.on_error:
                self.on_error(error_msg)
            else:
                print(error_msg)
    
    def play(self):
        """Iniciar reproducción"""
        if self.is_playing:
            return
        
        if not self.video_capture:
            if self.on_error:
                self.on_error("No hay video cargado")
            return
        
        self.is_playing = True
        self.is_paused = False
        self.stop_event.clear()
        
        # Iniciar thread de reproducción
        self.playback_thread = threading.Thread(
            target=self._playback_loop,
            daemon=True
        )
        self.playback_thread.start()
        
        if self.on_play:
            self.on_play()
    
    def pause(self):
        """Pausar reproducción"""
        if not self.is_playing:
            return
        
        self.is_paused = True
        
        if self.on_pause:
            self.on_pause()
    
    def resume(self):
        """Reanudar reproducción"""
        if not self.is_paused:
            return
        
        self.is_paused = False
        
        if self.on_play:
            self.on_play()
    
    def stop(self):
        """Detener reproducción y volver al inicio"""
        self.is_playing = False
        self.is_paused = False
        self.stop_event.set()
        self.current_time = 0.0
        
        if self.video_capture:
            try:
                import cv2
                self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, 0)
            except ImportError:
                pass
    
    def seek(self, seconds: float):
        """
        Ir a posición específica en segundos.
        
        Args:
            seconds: Tiempo en segundos
        """
        if not self.video_capture:
            return
        
        try:
            import cv2
            fps = self.video_capture.get(cv2.CAP_PROP_FPS)
            if fps > 0:
                frame_number = int(seconds * fps)
                self.video_capture.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
            self.current_time = seconds
        except ImportError:
            if self.on_error:
                self.on_error("OpenCV no está instalado. Instala con: pip install opencv-python")
        except Exception as e:
            if self.on_error:
                self.on_error(f"Error en seek: {str(e)}")
    
    def update_frame(self, frame_base64: str):
        """
        Actualizar frame individual (para streaming).
        
        Args:
            frame_base64: Frame codificado en base64
        """
        self.video_image.update_frame_simple(frame_base64, update_page=True)
        self.stats['frames_rendered'] += 1
    
    def encode_frame(self, frame, quality: int = 80) -> str:
        """
        Convertir numpy array o PIL Image a base64 JPEG.
        
        Args:
            frame: numpy array o PIL Image
            quality: Calidad JPEG (1-100)
            
        Returns:
            String base64 del frame comprimido
        """
        try:
            # Intentar importar librerías de compresión
            frame_base64 = None
            
            # Método 1: PIL (recomendado)
            try:
                from PIL import Image
                import io
                
                # Convertir a PIL Image si es necesario
                if isinstance(frame, bytes):
                    pil_image = Image.open(io.BytesIO(frame))
                elif hasattr(frame, 'shape'):  # numpy array
                    import numpy as np
                    pil_image = Image.fromarray(frame)
                else:
                    pil_image = frame
                
                # Comprimir a JPEG
                buffer = io.BytesIO()
                pil_image.save(buffer, format='JPEG', quality=quality, optimize=True)
                frame_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
                
            except ImportError:
                # Método 2: OpenCV (alternativa)
                try:
                    import cv2
                    import numpy as np
                    
                    # Convertir a numpy array si es necesario
                    if isinstance(frame, bytes):
                        nparr = np.frombuffer(frame, dtype=np.uint8)
                        frame_array = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
                    elif hasattr(frame, 'shape'):
                        frame_array = frame
                    else:
                        raise ValueError("Formato de frame no soportado")
                    
                    # Comprimir a JPEG
                    encode_params = [cv2.IMWRITE_JPEG_QUALITY, quality]
                    _, buffer = cv2.imencode('.jpg', frame_array, encode_params)
                    frame_base64 = base64.b64encode(buffer.tobytes()).decode('utf-8')
                    
                except ImportError:
                    raise ImportError(
                        "Se requiere PIL o OpenCV para compresión. "
                        "Instala con: pip install pillow opencv-python"
                    )
            
            return frame_base64
            
        except Exception as e:
            if self.on_error:
                self.on_error(f"Error codificando frame: {str(e)}")
            raise
    
    def set_volume(self, volume: float):
        """
        Establecer volumen (0.0 a 1.0).
        
        Args:
            volume: Volumen entre 0.0 y 1.0
        """
        self.volume = max(0.0, min(1.0, volume))
    
    def get_current_time(self) -> float:
        """Obtener tiempo actual en segundos"""
        return self.current_time
    
    def get_duration(self) -> float:
        """Obtener duración total del video en segundos"""
        return self.duration
    
    def clear_buffer(self):
        """Limpiar buffer de frames antiguos"""
        self.video_image.clear_buffer()
    
    def cleanup(self):
        """Liberar TODA la memoria y recursos (CRÍTICO)"""
        # Detener reproducción
        self.stop()
        
        # Esperar a que termine el thread
        if self.playback_thread and self.playback_thread.is_alive():
            self.stop_event.set()
            self.playback_thread.join(timeout=1.0)
        
        # Liberar captura de video
        if self.video_capture:
            try:
                import cv2
                self.video_capture.release()
            except:
                pass
            self.video_capture = None
        
        # Limpiar VideoImage
        self.video_image.cleanup()
        
        # Limpiar referencias
        self.video_source = None
        
        # Forzar garbage collection
        import gc
        gc.collect()
    
    def _playback_loop(self):
        """Loop interno de reproducción"""
        try:
            import cv2
            
            fps = self.video_capture.get(cv2.CAP_PROP_FPS)
            if fps <= 0:
                fps = 30.0  # Default
            
            frame_delay = 1.0 / fps
            
            while not self.stop_event.is_set() and self.is_playing:
                if self.is_paused:
                    time.sleep(0.1)
                    continue
                
                ret, frame = self.video_capture.read()
                
                if not ret:
                    # Fin del video
                    self.is_playing = False
                    if self.on_ended:
                        self.on_ended()
                    break
                
                # Convertir BGR a RGB si es necesario
                frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                
                # Redimensionar si es necesario
                if frame_rgb.shape[1] != self.width or frame_rgb.shape[0] != self.height:
                    frame_rgb = cv2.resize(frame_rgb, (self.width, self.height))
                
                # Actualizar frame usando compresión
                self.video_image.update_frame_compressed(
                    frame_rgb,
                    quality=80,
                    update_page=True
                )
                
                self.stats['frames_rendered'] += 1
                
                # Actualizar tiempo actual
                frame_pos = self.video_capture.get(cv2.CAP_PROP_POS_FRAMES)
                self.current_time = frame_pos / fps
                
                # Callback de tiempo
                if self.on_time_update:
                    self.on_time_update(self.current_time)
                
                # Delay para mantener FPS
                time.sleep(frame_delay)
                
        except Exception as e:
            error_msg = f"Error en reproducción: {str(e)}"
            if self.on_error:
                self.on_error(error_msg)
            else:
                print(error_msg)
            self.is_playing = False


class VideoStreamHandler:
    """
    Manejador optimizado para streaming de video en tiempo real.
    Maneja automáticamente timing, buffering y limpieza de memoria.
    """
    
    def __init__(
        self,
        video_player: VideoPlayer,
        fps: float = 30.0,
        buffer_size: int = 30,
        auto_cleanup: bool = True
    ):
        """
        Args:
            video_player: Instancia de VideoPlayer
            fps: Frames por segundo objetivo
            buffer_size: Tamaño del buffer circular
            auto_cleanup: Limpieza automática de memoria
        """
        self.video_player = video_player
        self.fps = fps
        self.buffer_size = buffer_size
        self.auto_cleanup = auto_cleanup
        
        self.is_active = False
        self.frame_delay = 1.0 / fps
        self.last_frame_time = 0.0
        
        self.stats = {
            'frames_sent': 0,
            'frames_dropped': 0,
            'cleanups': 0
        }
    
    def send_frame(self, frame):
        """
        Enviar frame al video player (maneja timing automáticamente).
        
        Args:
            frame: numpy array o PIL Image
        """
        if not self.is_active:
            return
        
        current_time = time.time()
        
        # Control de FPS
        if current_time - self.last_frame_time < self.frame_delay:
            self.stats['frames_dropped'] += 1
            return
        
        # Enviar frame usando compresión
        success = self.video_player.video_image.update_frame_compressed(
            frame,
            quality=80,
            update_page=True
        )
        
        if success:
            self.stats['frames_sent'] += 1
            self.last_frame_time = current_time
            
            # Limpieza automática
            if self.auto_cleanup and self.stats['frames_sent'] % 100 == 0:
                self.video_player.clear_buffer()
                self.stats['cleanups'] += 1
    
    def start(self):
        """Iniciar el handler de streaming"""
        self.is_active = True
        self.last_frame_time = time.time()
    
    def stop(self):
        """Detener el streaming de forma segura"""
        self.is_active = False
    
    def cleanup(self):
        """Liberar todos los recursos"""
        self.stop()
        self.video_player.cleanup()
    
    def set_fps(self, fps: float):
        """Cambiar FPS objetivo en tiempo real"""
        self.fps = fps
        self.frame_delay = 1.0 / fps
    
    def get_stats(self) -> dict:
        """Obtener estadísticas (frames enviados, dropped, memoria usada)"""
        video_stats = self.video_player.video_image.get_stats()
        return {
            **self.stats,
            **video_stats,
            'fps': self.fps,
            'is_active': self.is_active
        }


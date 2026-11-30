# Módulo: Inyecta datos de configuración compartidos en el contexto de las plantillas.
from .estados import normalizar_estados
from .models import ConfiguracionCartera


# Añade al contexto global las etiquetas y colores de estado que usan las plantillas.
def estados_modulos(request):
    # Lee la personalización persistida y normaliza valores faltantes o inválidos antes de compartirlos con las plantillas.
    configurados = ConfiguracionCartera.objects.filter(pk=1).values_list(
        'estados_visualizacion', flat=True,
    ).first()
    usuario = request.user
    return {
        'estados_visualizacion': normalizar_estados(configurados),
        'usuario_es_guardia': (
            usuario.is_authenticated
            and usuario.groups.filter(name__iexact='Guardia').exists()
        ),
    }

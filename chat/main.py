# ====================================================================
# SOTO SYSTEM - ORQUESTADOR DEL SUBCONSCIENTE Y CONTEXTO DUAL (2026)
# Ubicación: chat/main.py (CORREGIDO Y ALINEADO CON SUPABASE ORM)
# ====================================================================

def obtener_contexto_recuerdos(tag_especifico=None):
    # 🛡️ IMPORTACIÓN DIFERIDA: Usa el modelo real RecuerdoBaul de chat/models.py
    from .models import RecuerdoBaul
    try:
        if tag_especifico and tag_especifico not in ("neutral", "general"):
            memorias = RecuerdoBaul.objects.filter(tag__iexact=tag_especifico).order_by('?')[:2]
        else:
            memorias = RecuerdoBaul.objects.all().order_by('?')[:3]
            
        if not memorias.exists():
            return "Ningún recuerdo específico viene a tu mente en este momento, pero mantienes tu esencia intacta."

        contexto = "\n".join([f"- [{m.tag.upper()}]: {m.contenido}" for m in memorias])
        return contexto
    except Exception as e:
        print(f"❌ Error al acceder a PostgreSQL desde main.py: {e}")
        return "No tienes recuerdos claros en este momento, pero mantienes tu carácter Guaro."


def ensamblar_prompt_maestro_cognitivo(mensaje_usuario, estado_emocional, tag_disparador="general"):
    # 🛡️ IMPORTACIÓN DIFERIDA CON RUTA RELATIVA (.logic y .identidad)
    from .logic import obtener_directiva_hormonal
    from .identidad import obtener_prompt_personalidad

    usuario_actual = getattr(estado_emocional, "usuario_operador", "Invitado Anonimo")
    directiva_hormonal_viva = obtener_directiva_hormonal(estado_emocional)

    # 🛡️ Diccionario exacto que espera identidad.py en 'estado_biologico'
    estado_biologico_dict = {
        "dia_ciclo": getattr(estado_emocional, "dia_del_ciclo", 14),
        "fase": getattr(estado_emocional, "fase_hormonal", "Estable"),
        "humor_prompt": directiva_hormonal_viva,
    }

    prompt_base_identidad = obtener_prompt_personalidad(
        sesion_b2b_activa=estado_emocional.sesion_b2b_activa,
        estado_biologico=estado_biologico_dict,
        directiva_hormonal=directiva_hormonal_viva,
        usuario_actual=usuario_actual
    )
    recuerdos_subconscientes = obtener_contexto_recuerdos(tag_especifico=tag_disparador)
    
    super_prompt = f"""
    {prompt_base_identidad}

    [SUBCONSCIENTE: RECUERDOS QUE VIENEN A TU MENTE EN ESTE TURNO]
    (Usa esta información de tu pasado solo si se relaciona con lo que {usuario_actual} te está diciendo, si no, ignórala para no ser repetitiva):
    {recuerdos_subconscientes}

    [MÓDULO DE TRANSMISIÓN DE ENTRADA]
    El usuario '{usuario_actual}' te ha enviado el siguiente mensaje: "{mensaje_usuario}"
    
    Daniela, reacciona y responde siguiendo tu rol activo, humor actual y el trato correspondiente a '{usuario_actual}':
    """
    return super_prompt


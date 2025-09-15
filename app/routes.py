# Flask routes (admin panel)
from flask import Blueprint, render_template, request, redirect, url_for, flash, jsonify
from app import db
from app.models import URLAutomatizacion, CampoLogin, AccionPostLogin, ColumnaDisponible, ReporteCabecera, ReporteColumnasDetalle, Sucursal, ClientePaciente, InformacionCapturada, ConsultaPoliza

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
def index():
    """Página principal - Listado de URLs configuradas"""
    try:
        # Intentar ordenar por fecha_creacion si existe
        urls = URLAutomatizacion.query.order_by(URLAutomatizacion.fecha_creacion.desc()).all()
    except Exception:
        # Si la columna no existe, ordenar por ID
        urls = URLAutomatizacion.query.order_by(URLAutomatizacion.id.desc()).all()
    return render_template('index.html', urls=urls)

@main_bp.route('/crear_url', methods=['GET', 'POST'])
def crear_url():
    """Crear una nueva URL de automatización"""
    if request.method == 'POST':
        try:
            nueva_url = URLAutomatizacion(
                nombre=request.form['nombre'],
                url_login=request.form['url_login'],
                url_destino=request.form['url_destino'],
                descripcion=request.form['descripcion']
            )
            db.session.add(nueva_url)
            db.session.commit()
            flash('URL de automatización creada exitosamente', 'success')
            return redirect(url_for('main.index'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear la URL: {str(e)}', 'error')
    
    return render_template('crear_url.html')

@main_bp.route('/agregar_campo_login/<id_url>', methods=['GET', 'POST'])
def agregar_campo_login(id_url):
    """Añadir campos de login para una URL específica"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    
    if request.method == 'POST':
        try:
            nuevo_campo = CampoLogin(
                id_url=id_url,
                selector_html=request.form['selector_html'],
                valor_dinamico=request.form['valor_dinamico']
            )
            db.session.add(nuevo_campo)
            db.session.commit()
            flash('Campo de login agregado exitosamente', 'success')
            return redirect(url_for('main.ver_url', id_url=id_url))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al agregar campo: {str(e)}', 'error')
    
    return render_template('agregar_campo_login.html', url_automatizacion=url_automatizacion)

@main_bp.route('/agregar_accion/<id_url>', methods=['GET', 'POST'])
def agregar_accion(id_url):
    """Añadir acciones post-login para una URL específica"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    
    if request.method == 'POST':
        try:
            nueva_accion = AccionPostLogin(
                id_url=id_url,
                tipo_accion=request.form['tipo_accion'],
                selector_html=request.form['selector_html'],
                valor_dinamico=request.form['valor_dinamico']
            )
            db.session.add(nueva_accion)
            db.session.commit()
            flash('Acción agregada exitosamente', 'success')
            return redirect(url_for('main.ver_url', id_url=id_url))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al agregar acción: {str(e)}', 'error')
    
    return render_template('agregar_accion.html', url_automatizacion=url_automatizacion)

@main_bp.route('/ver_url/<id_url>')
def ver_url(id_url):
    """Ver detalles de una URL específica"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    return render_template('ver_url.html', url_automatizacion=url_automatizacion)

@main_bp.route('/editar_url/<id_url>', methods=['POST'])
def editar_url(id_url):
    """Editar una URL de automatización"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    
    try:
        # Actualizar los campos
        url_automatizacion.nombre = request.form['nombre'].strip()
        url_automatizacion.url_login = request.form['url_login'].strip()
        url_automatizacion.url_destino = request.form['url_destino'].strip() if request.form['url_destino'].strip() else None
        url_automatizacion.descripcion = request.form['descripcion'].strip() if request.form['descripcion'].strip() else None
        
        db.session.commit()
        flash('URL actualizada exitosamente', 'success')
        return redirect(url_for('main.ver_url', id_url=id_url))
    except Exception as e:
        db.session.rollback()
        flash(f'Error al actualizar la URL: {str(e)}', 'error')
        return redirect(url_for('main.ver_url', id_url=id_url))

@main_bp.route('/ejecutar/<id_url>')
def ejecutar(id_url):
    """Endpoint placeholder para ejecutar la automatización"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    flash('Función de ejecución preparada para integración con Playwright', 'info')
    return redirect(url_for('main.ver_url', id_url=id_url))

@main_bp.route('/eliminar_url/<id_url>', methods=['POST'])
def eliminar_url(id_url):
    """Eliminar una URL de automatización"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    try:
        db.session.delete(url_automatizacion)
        db.session.commit()
        flash('URL eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar URL: {str(e)}', 'error')
    
    return redirect(url_for('main.index'))

@main_bp.route('/eliminar_campo/<id_campo>', methods=['POST'])
def eliminar_campo(id_campo):
    """Eliminar un campo de login"""
    campo = CampoLogin.query.get_or_404(id_campo)
    id_url = campo.id_url
    try:
        db.session.delete(campo)
        db.session.commit()
        flash('Campo eliminado exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar campo: {str(e)}', 'error')
    
    return redirect(url_for('main.ver_url', id_url=id_url))

@main_bp.route('/eliminar_accion/<id_accion>', methods=['POST'])
def eliminar_accion(id_accion):
    """Eliminar una acción post-login"""
    accion = AccionPostLogin.query.get_or_404(id_accion)
    id_url = accion.id_url
    try:
        db.session.delete(accion)
        db.session.commit()
        flash('Acción eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar acción: {str(e)}', 'error')
    
    return redirect(url_for('main.ver_url', id_url=id_url))

# ===== RUTAS PARA GESTIONAR COLUMNAS DISPONIBLES =====

@main_bp.route('/columnas_disponibles')
def listar_columnas_disponibles():
    """Listar todas las columnas disponibles"""
    columnas = ColumnaDisponible.query.order_by(ColumnaDisponible.nombre_columna_bd).all()
    return render_template('columnas_disponibles.html', columnas=columnas)

@main_bp.route('/crear_columna_disponible', methods=['GET', 'POST'])
def crear_columna_disponible():
    """Crear una nueva columna disponible"""
    if request.method == 'POST':
        try:
            nueva_columna = ColumnaDisponible(
                nombre_columna_bd=request.form['nombre_columna_bd'],
                descripcion=request.form['descripcion'],
                tipo_dato=request.form['tipo_dato']
            )
            db.session.add(nueva_columna)
            db.session.commit()
            flash('Columna disponible creada exitosamente', 'success')
            return redirect(url_for('main.listar_columnas_disponibles'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear columna: {str(e)}', 'error')
    
    # Pasar los tipos de datos permitidos al template
    tipos_datos = ColumnaDisponible.TIPOS_DATOS_PERMITIDOS
    return render_template('crear_columna_disponible.html', tipos_datos=tipos_datos)

@main_bp.route('/editar_columna_disponible/<id_columna>', methods=['GET', 'POST'])
def editar_columna_disponible(id_columna):
    """Editar una columna disponible"""
    columna = ColumnaDisponible.query.get_or_404(id_columna)
    
    if request.method == 'POST':
        try:
            columna.nombre_columna_bd = request.form['nombre_columna_bd']
            columna.descripcion = request.form['descripcion']
            columna.tipo_dato = request.form['tipo_dato']
            
            db.session.commit()
            flash('Columna actualizada exitosamente', 'success')
            return redirect(url_for('main.listar_columnas_disponibles'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar columna: {str(e)}', 'error')
    
    # Pasar los tipos de datos permitidos al template
    tipos_datos = ColumnaDisponible.TIPOS_DATOS_PERMITIDOS
    return render_template('editar_columna_disponible.html', columna=columna, tipos_datos=tipos_datos)

@main_bp.route('/eliminar_columna_disponible/<id_columna>', methods=['POST'])
def eliminar_columna_disponible(id_columna):
    """Eliminar una columna disponible"""
    columna = ColumnaDisponible.query.get_or_404(id_columna)
    try:
        db.session.delete(columna)
        db.session.commit()
        flash('Columna eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar columna: {str(e)}', 'error')
    
    return redirect(url_for('main.listar_columnas_disponibles'))

# ===== RUTAS PARA EL DISEÑADOR DE REPORTES =====

@main_bp.route('/disenador_reportes')
def disenador_reportes():
    """Página principal del diseñador de reportes"""
    reportes = ReporteCabecera.query.order_by(ReporteCabecera.fecha_creacion.desc()).all()
    return render_template('disenador_reportes.html', reportes=reportes)

@main_bp.route('/crear_reporte', methods=['GET', 'POST'])
def crear_reporte():
    """Crear un nuevo reporte"""
    if request.method == 'POST':
        try:
            # Crear el reporte cabecera
            nuevo_reporte = ReporteCabecera(
                nombre_reporte=request.form['nombre_reporte'],
                descripcion=request.form['descripcion']
            )
            db.session.add(nuevo_reporte)
            db.session.flush()  # Para obtener el ID
            
            # Procesar las columnas seleccionadas (respetando el orden enviado por el formulario)
            columnas_seleccionadas = request.form.getlist('columnas_seleccionadas')
            nombres_excel = request.form.getlist('nombres_excel')
            filtros = request.form.getlist('filtros')
            colores = request.form.getlist('colores')
            ordenes = request.form.getlist('orden')
            
            for i, (columna_id, nombre_excel, filtro, color) in enumerate(zip(columnas_seleccionadas, nombres_excel, filtros, colores)):
                if columna_id and nombre_excel:
                    columna_disponible = ColumnaDisponible.query.get(columna_id)
                    if columna_disponible:
                        detalle = ReporteColumnasDetalle(
                            id_reporte=nuevo_reporte.id_reporte,
                            nombre_columna_bd=columna_disponible.nombre_columna_bd,
                            nombre_excel=nombre_excel,
                            orden=int(ordenes[i]) if i < len(ordenes) and ordenes[i].isdigit() else (i + 1),
                            filtro=filtro,
                            color=color
                        )
                        db.session.add(detalle)
            
            db.session.commit()
            flash('Reporte creado exitosamente', 'success')
            return redirect(url_for('main.disenador_reportes'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear reporte: {str(e)}', 'error')
    
    # Obtener columnas disponibles para el formulario
    columnas_disponibles = ColumnaDisponible.query.order_by(ColumnaDisponible.nombre_columna_bd).all()
    return render_template('crear_reporte.html', columnas_disponibles=columnas_disponibles)

@main_bp.route('/ver_reporte/<id_reporte>')
def ver_reporte(id_reporte):
    """Ver detalles de un reporte"""
    reporte = ReporteCabecera.query.get_or_404(id_reporte)
    return render_template('ver_reporte.html', reporte=reporte)

@main_bp.route('/editar_reporte/<id_reporte>', methods=['GET', 'POST'])
def editar_reporte(id_reporte):
    """Editar un reporte existente"""
    reporte = ReporteCabecera.query.get_or_404(id_reporte)
    
    if request.method == 'POST':
        try:
            # Actualizar cabecera del reporte
            reporte.nombre_reporte = request.form['nombre_reporte']
            reporte.descripcion = request.form['descripcion']
            
            # Eliminar detalles existentes
            for detalle in reporte.columnas_detalle:
                db.session.delete(detalle)
            
            # Procesar las columnas seleccionadas (respetando el orden enviado por el formulario)
            columnas_seleccionadas = request.form.getlist('columnas_seleccionadas')
            nombres_excel = request.form.getlist('nombres_excel')
            filtros = request.form.getlist('filtros')
            colores = request.form.getlist('colores')
            ordenes = request.form.getlist('orden')
            
            for i, (columna_id, nombre_excel, filtro, color) in enumerate(zip(columnas_seleccionadas, nombres_excel, filtros, colores)):
                if columna_id and nombre_excel:
                    columna_disponible = ColumnaDisponible.query.get(columna_id)
                    if columna_disponible:
                        detalle = ReporteColumnasDetalle(
                            id_reporte=reporte.id_reporte,
                            nombre_columna_bd=columna_disponible.nombre_columna_bd,
                            nombre_excel=nombre_excel,
                            orden=int(ordenes[i]) if i < len(ordenes) and ordenes[i].isdigit() else (i + 1),
                            filtro=filtro,
                            color=color
                        )
                        db.session.add(detalle)
            
            db.session.commit()
            flash('Reporte actualizado exitosamente', 'success')
            return redirect(url_for('main.disenador_reportes'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar reporte: {str(e)}', 'error')
    
    # Obtener columnas disponibles para el formulario
    columnas_disponibles = ColumnaDisponible.query.order_by(ColumnaDisponible.nombre_columna_bd).all()
    
    # Obtener IDs de columnas ya seleccionadas en el reporte
    columnas_seleccionadas_ids = [detalle.nombre_columna_bd for detalle in reporte.columnas_detalle]
    
    return render_template('editar_reporte.html', 
                         reporte=reporte, 
                         columnas_disponibles=columnas_disponibles,
                         columnas_seleccionadas_ids=columnas_seleccionadas_ids)

@main_bp.route('/eliminar_reporte/<id_reporte>', methods=['POST'])
def eliminar_reporte(id_reporte):
    """Eliminar un reporte"""
    reporte = ReporteCabecera.query.get_or_404(id_reporte)
    try:
        db.session.delete(reporte)
        db.session.commit()
        flash('Reporte eliminado exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar reporte: {str(e)}', 'error')
    
    return redirect(url_for('main.disenador_reportes'))

# ===== RUTAS PARA GESTIONAR SUCURSALES =====

@main_bp.route('/sucursales')
def listar_sucursales():
    """Listar todas las sucursales"""
    sucursales = Sucursal.query.order_by(Sucursal.Nombre).all()
    return render_template('sucursales.html', sucursales=sucursales)

@main_bp.route('/crear_sucursal', methods=['GET', 'POST'])
def crear_sucursal():
    """Crear una nueva sucursal"""
    if request.method == 'POST':
        try:
            nueva_sucursal = Sucursal(
                Codigo=request.form['codigo'],
                Nombre=request.form['nombre'],
                Direccion=request.form['direccion'],
                Activo=request.form.get('activo', '1') == '1'
            )
            db.session.add(nueva_sucursal)
            db.session.commit()
            flash('Sucursal creada exitosamente', 'success')
            return redirect(url_for('main.listar_sucursales'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear sucursal: {str(e)}', 'error')
    
    return render_template('crear_sucursal.html')

@main_bp.route('/editar_sucursal/<id_sucursal>', methods=['GET', 'POST'])
def editar_sucursal(id_sucursal):
    """Editar una sucursal existente"""
    sucursal = Sucursal.query.get_or_404(id_sucursal)
    
    if request.method == 'POST':
        try:
            sucursal.Codigo = request.form['codigo']
            sucursal.Nombre = request.form['nombre']
            sucursal.Direccion = request.form['direccion']
            sucursal.Activo = request.form.get('activo', '1') == '1'
            
            db.session.commit()
            flash('Sucursal actualizada exitosamente', 'success')
            return redirect(url_for('main.listar_sucursales'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar sucursal: {str(e)}', 'error')
    
    return render_template('editar_sucursal.html', sucursal=sucursal)

@main_bp.route('/eliminar_sucursal/<id_sucursal>', methods=['POST'])
def eliminar_sucursal(id_sucursal):
    """Eliminar una sucursal"""
    sucursal = Sucursal.query.get_or_404(id_sucursal)
    try:
        db.session.delete(sucursal)
        db.session.commit()
        flash('Sucursal eliminada exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar sucursal: {str(e)}', 'error')
    
    return redirect(url_for('main.listar_sucursales'))

@main_bp.route('/api/sucursales')
def api_sucursales():
    """API para obtener sucursales en formato JSON"""
    try:
        sucursales = Sucursal.query.filter_by(Activo=True).order_by(Sucursal.Nombre).all()
        return jsonify([sucursal.to_dict() for sucursal in sucursales])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/sucursal/<id_sucursal>')
def api_sucursal(id_sucursal):
    """API para obtener una sucursal específica en formato JSON"""
    try:
        sucursal = Sucursal.query.get_or_404(id_sucursal)
        return jsonify(sucursal.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500 

# ===== RUTAS PARA GESTIONAR CLIENTE PACIENTE =====

@main_bp.route('/clientes_pacientes')
def listar_clientes_pacientes():
    """Listar todos los clientes pacientes"""
    clientes_pacientes = ClientePaciente.query.order_by(ClientePaciente.CedulaCliente).all()
    return render_template('clientes_pacientes.html', clientes_pacientes=clientes_pacientes)

@main_bp.route('/crear_cliente_paciente', methods=['GET', 'POST'])
def crear_cliente_paciente():
    """Crear un nuevo cliente paciente"""
    if request.method == 'POST':
        try:
            nuevo_cliente_paciente = ClientePaciente(
                CedulaCliente=request.form['cedula_cliente'],
                CedulaPaciente=request.form['cedula_paciente'],
                NumeroPersona=request.form['numero_persona'],
                Relacion=request.form['relacion'],
                Region=request.form['region'],
                Producto=request.form['producto'],
                NumeroContrato=request.form['numero_contrato'],
                CodigoPlan=request.form['codigo_plan'],
                Nivel=request.form['nivel'],
                Activo=request.form.get('activo', '1') == '1'
            )
            db.session.add(nuevo_cliente_paciente)
            db.session.commit()
            flash('Cliente Paciente creado exitosamente', 'success')
            return redirect(url_for('main.listar_clientes_pacientes'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear cliente paciente: {str(e)}', 'error')
    
    return render_template('crear_cliente_paciente.html')

@main_bp.route('/editar_cliente_paciente/<id_cliente_paciente>', methods=['GET', 'POST'])
def editar_cliente_paciente(id_cliente_paciente):
    """Editar un cliente paciente existente"""
    cliente_paciente = ClientePaciente.query.get_or_404(id_cliente_paciente)
    
    if request.method == 'POST':
        try:
            cliente_paciente.CedulaCliente = request.form['cedula_cliente']
            cliente_paciente.CedulaPaciente = request.form['cedula_paciente']
            cliente_paciente.NumeroPersona = request.form['numero_persona']
            cliente_paciente.Relacion = request.form['relacion']
            cliente_paciente.Region = request.form['region']
            cliente_paciente.Producto = request.form['producto']
            cliente_paciente.NumeroContrato = request.form['numero_contrato']
            cliente_paciente.CodigoPlan = request.form['codigo_plan']
            cliente_paciente.Nivel = request.form['nivel']
            cliente_paciente.Activo = request.form.get('activo', '1') == '1'
            
            db.session.commit()
            flash('Cliente Paciente actualizado exitosamente', 'success')
            return redirect(url_for('main.listar_clientes_pacientes'))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar cliente paciente: {str(e)}', 'error')
    
    return render_template('editar_cliente_paciente.html', cliente_paciente=cliente_paciente)

@main_bp.route('/eliminar_cliente_paciente/<id_cliente_paciente>', methods=['POST'])
def eliminar_cliente_paciente(id_cliente_paciente):
    """Eliminar un cliente paciente"""
    cliente_paciente = ClientePaciente.query.get_or_404(id_cliente_paciente)
    try:
        db.session.delete(cliente_paciente)
        db.session.commit()
        flash('Cliente Paciente eliminado exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar cliente paciente: {str(e)}', 'error')
    
    return redirect(url_for('main.listar_clientes_pacientes'))

@main_bp.route('/api/clientes_pacientes')
def api_clientes_pacientes():
    """API para obtener clientes pacientes en formato JSON"""
    try:
        clientes_pacientes = ClientePaciente.query.filter_by(Activo=True).order_by(ClientePaciente.CedulaCliente).all()
        return jsonify([cliente_paciente.to_dict() for cliente_paciente in clientes_pacientes])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/cliente_paciente/<id_cliente_paciente>')
def api_cliente_paciente(id_cliente_paciente):
    """API para obtener un cliente paciente específico en formato JSON"""
    try:
        cliente_paciente = ClientePaciente.query.get_or_404(id_cliente_paciente)
        return jsonify(cliente_paciente.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== RUTAS PARA GESTIONAR INFORMACIÓN CAPTURADA =====

@main_bp.route('/informacion_capturada/<id_url>')
def listar_informacion_capturada(id_url):
    """Listar información capturada para una URL específica"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    informacion_capturada = InformacionCapturada.query.filter_by(IdUrl=id_url, Activo=True).order_by(InformacionCapturada.Orden).all()
    return render_template('informacion_capturada.html', url_automatizacion=url_automatizacion, informacion_capturada=informacion_capturada)

@main_bp.route('/agregar_campo_captura/<id_url>', methods=['GET', 'POST'])
def agregar_campo_captura(id_url):
    """Agregar campo de información a capturar"""
    url_automatizacion = URLAutomatizacion.query.get_or_404(id_url)
    
    if request.method == 'POST':
        try:
            nuevo_campo = InformacionCapturada(
                IdUrl=id_url,
                NombreCampo=request.form['nombre_campo'],
                ValorCampo=request.form['valor_campo'],
                TipoCampo=request.form['tipo_campo'],
                SelectorCSS=request.form['selector_css'],
                BotonEnvio=request.form['boton_envio'],
                Orden=int(request.form['orden']),
                Obligatorio=request.form.get('obligatorio', '0') == '1'
            )
            db.session.add(nuevo_campo)
            db.session.commit()
            flash('Campo de información agregado exitosamente', 'success')
            return redirect(url_for('main.listar_informacion_capturada', id_url=id_url))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al agregar campo: {str(e)}', 'error')
    
    return render_template('agregar_campo_captura.html', url_automatizacion=url_automatizacion)

@main_bp.route('/editar_campo_captura/<id_campo>', methods=['GET', 'POST'])
def editar_campo_captura(id_campo):
    """Editar campo de información capturada"""
    campo = InformacionCapturada.query.get_or_404(id_campo)
    
    if request.method == 'POST':
        try:
            campo.NombreCampo = request.form['nombre_campo']
            campo.ValorCampo = request.form['valor_campo']
            campo.TipoCampo = request.form['tipo_campo']
            campo.SelectorCSS = request.form['selector_css']
            campo.BotonEnvio = request.form['boton_envio']
            campo.Orden = int(request.form['orden'])
            campo.Obligatorio = request.form.get('obligatorio', '0') == '1'
            
            db.session.commit()
            flash('Campo actualizado exitosamente', 'success')
            return redirect(url_for('main.listar_informacion_capturada', id_url=campo.IdUrl))
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al actualizar campo: {str(e)}', 'error')
    
    return render_template('editar_campo_captura.html', campo=campo)

@main_bp.route('/eliminar_campo_captura/<id_campo>', methods=['POST'])
def eliminar_campo_captura(id_campo):
    """Eliminar campo de información capturada"""
    campo = InformacionCapturada.query.get_or_404(id_campo)
    id_url = campo.IdUrl
    try:
        db.session.delete(campo)
        db.session.commit()
        flash('Campo eliminado exitosamente', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error al eliminar campo: {str(e)}', 'error')
    
    return redirect(url_for('main.listar_informacion_capturada', id_url=id_url))

@main_bp.route('/api/informacion_capturada/<id_url>')
def api_informacion_capturada(id_url):
    """API para obtener información capturada en formato JSON"""
    try:
        informacion = InformacionCapturada.query.filter_by(IdUrl=id_url, Activo=True).order_by(InformacionCapturada.Orden).all()
        return jsonify([campo.to_dict() for campo in informacion])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# ===== RUTAS PARA CONSULTAS DE PÓLIZAS =====

@main_bp.route('/consultas_polizas')
def listar_consultas_polizas():
    """Listar todas las consultas de pólizas"""
    consultas = ConsultaPoliza.query.order_by(ConsultaPoliza.FechaCreacion.desc()).all()
    return render_template('consultas_polizas.html', consultas=consultas)

@main_bp.route('/nueva_consulta_poliza', methods=['GET', 'POST'])
def nueva_consulta_poliza():
    """Crear una nueva consulta de póliza"""
    if request.method == 'POST':
        try:
            # Obtener datos del formulario
            aseguradora = request.form['aseguradora'].strip()
            cedula = request.form['cedula'].strip()
            nombre_cliente = request.form['nombre_cliente'].strip()
            
            # Crear consulta en la base de datos
            nueva_consulta = ConsultaPoliza(
                NombreAseguradora=aseguradora,
                CedulaCliente=cedula,
                NombreCliente=nombre_cliente
            )
            db.session.add(nueva_consulta)
            db.session.commit()
            
            # Enviar a RabbitMQ
            from app.rabbitmq_service import RabbitMQService
            with RabbitMQService() as rabbit:
                success = rabbit.send_policy_query(aseguradora, cedula, nombre_cliente)
                if success:
                    flash('Consulta enviada exitosamente a RabbitMQ', 'success')
                else:
                    flash('Consulta guardada pero error al enviar a RabbitMQ', 'warning')
            
            return redirect(url_for('main.listar_consultas_polizas'))
            
        except ValueError as e:
            db.session.rollback()
            flash(f'Error de validación: {str(e)}', 'error')
        except Exception as e:
            db.session.rollback()
            flash(f'Error al crear consulta: {str(e)}', 'error')
    
    return render_template('nueva_consulta_poliza.html')

@main_bp.route('/consulta_lote_polizas', methods=['GET', 'POST'])
def consulta_lote_polizas():
    """Crear consulta en lote para múltiples pólizas"""
    if request.method == 'POST':
        try:
            aseguradora = request.form['aseguradora'].strip()
            
            # Procesar archivo CSV/Excel o datos manuales
            if 'archivo' in request.files and request.files['archivo'].filename:
                # Procesar archivo
                import pandas as pd
                archivo = request.files['archivo']
                df = pd.read_excel(archivo) if archivo.filename.endswith('.xlsx') else pd.read_csv(archivo)
                
                clientes = []
                for _, row in df.iterrows():
                    cedula = str(row['cedula']).strip()
                    nombre = str(row['nombre']).strip()
                    
                    # Crear consulta en BD
                    consulta = ConsultaPoliza(
                        NombreAseguradora=aseguradora,
                        CedulaCliente=cedula,
                        NombreCliente=nombre
                    )
                    db.session.add(consulta)
                    clientes.append({'cedula': cedula, 'nombre': nombre})
                
                db.session.commit()
                
            else:
                # Procesar datos manuales
                cedulas = request.form.getlist('cedula[]')
                nombres = request.form.getlist('nombre[]')
                
                clientes = []
                for cedula, nombre in zip(cedulas, nombres):
                    if cedula.strip() and nombre.strip():
                        consulta = ConsultaPoliza(
                            NombreAseguradora=aseguradora,
                            CedulaCliente=cedula.strip(),
                            NombreCliente=nombre.strip()
                        )
                        db.session.add(consulta)
                        clientes.append({'cedula': cedula.strip(), 'nombre': nombre.strip()})
                
                db.session.commit()
            
            # Enviar lote a RabbitMQ
            if clientes:
                from app.rabbitmq_service import RabbitMQService
                with RabbitMQService() as rabbit:
                    success = rabbit.send_batch_query(aseguradora, clientes)
                    if success:
                        flash(f'Lote de {len(clientes)} consultas enviado exitosamente', 'success')
                    else:
                        flash('Consultas guardadas pero error al enviar a RabbitMQ', 'warning')
            
            return redirect(url_for('main.listar_consultas_polizas'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Error al procesar lote: {str(e)}', 'error')
    
    return render_template('consulta_lote_polizas.html')

@main_bp.route('/api/consultas_polizas')
def api_consultas_polizas():
    """API para obtener consultas de pólizas en formato JSON"""
    try:
        consultas = ConsultaPoliza.query.order_by(ConsultaPoliza.FechaCreacion.desc()).all()
        return jsonify([consulta.to_dict() for consulta in consultas])
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/consulta_poliza/<id_consulta>')
def api_consulta_poliza(id_consulta):
    """API para obtener una consulta específica en formato JSON"""
    try:
        consulta = ConsultaPoliza.query.get_or_404(id_consulta)
        return jsonify(consulta.to_dict())
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@main_bp.route('/api/rabbitmq_status')
def api_rabbitmq_status():
    """API para obtener el estado de RabbitMQ"""
    try:
        from app.rabbitmq_service import RabbitMQService
        with RabbitMQService() as rabbit:
            info = rabbit.get_queue_info()
            return jsonify(info)
    except Exception as e:
        return jsonify({'error': str(e), 'status': 'error'}), 500 
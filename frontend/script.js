/**
 * Script principal con autenticación  
 */

let usuarioActual = null;

document.addEventListener('DOMContentLoaded', function() {
    initializeApp();
    checkSavedSession();
});

function initializeApp() {
    setupNavigation();
    setupForms();
    setupAuthForms();
    loadInitialData();
    checkApiStatusOnLoad();
    updateUIForAuthState();
}

function checkSavedSession() {
    const savedUser = localStorage.getItem('usuarioTecnoWeb');
    if (savedUser) {
        try {
            usuarioActual = JSON.parse(savedUser);
            updateUIForAuthState();
        } catch (e) {
            console.error('Error al restaurar sesión:', e);
            localStorage.removeItem('usuarioTecnoWeb');
        }
    }
}

function updateUIForAuthState() {
    if (usuarioActual) {
        document.getElementById('nav-login').style.display = 'none';
        document.getElementById('nav-registro').style.display = 'none';
        document.getElementById('nav-proyectos').style.display = 'block';
        document.getElementById('nav-donaciones').style.display = 'block';
        document.getElementById('nav-perfil').style.display = 'block';
        document.getElementById('nav-logout').style.display = 'block';
        
        if (usuarioActual.rol === 'admin') {
            document.getElementById('nav-admin').style.display = 'block';
        }
        
        const formCrearProyecto = document.getElementById('formCrearProyecto');
        if (formCrearProyecto && usuarioActual.rol === 'creador') {
            formCrearProyecto.style.display = 'block';
        } else if (formCrearProyecto) {
            formCrearProyecto.style.display = 'none';
        }
    } else {
        document.getElementById('nav-login').style.display = 'block';
        document.getElementById('nav-registro').style.display = 'block';
        document.getElementById('nav-proyectos').style.display = 'none';
        document.getElementById('nav-donaciones').style.display = 'none';
        document.getElementById('nav-perfil').style.display = 'none';
        document.getElementById('nav-admin').style.display = 'none';
        document.getElementById('nav-logout').style.display = 'none';
        
        showSection('inicio');
    }
}

function setupNavigation() {
    const navLinks = document.querySelectorAll('.navbar a[data-section]');
    
    navLinks.forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            
            const section = link.getAttribute('data-section');
            
            if (!canAccessSection(section)) {
                alert('Debes iniciar sesión para acceder aquí');
                showSection('login');
                return;
            }
            
            showSection(section);
            
            navLinks.forEach(l => l.parentElement.classList.remove('active'));
            link.parentElement.classList.add('active');
        });
    });
}

function canAccessSection(section) {
    const seccionesPublicas = ['inicio', 'login', 'registro', 'proyectos'];
    
    if (seccionesPublicas.includes(section)) {
        return true;
    }
    
    if (!usuarioActual) {
        return false;
    }
    
    if (section === 'admin' && usuarioActual.rol !== 'admin') {
        return false;
    }
    
    return true;
}

function showSection(sectionId) {
    const sections = document.querySelectorAll('.section');
    sections.forEach(section => {
        section.classList.remove('active');
        section.style.display = 'none';
    });
    
    const selectedSection = document.getElementById(sectionId);
    if (selectedSection) {
        selectedSection.classList.add('active');
        selectedSection.style.display = 'block';
        
        if (sectionId === 'proyectos' && usuarioActual) {
            loadProyectos();
        }
        if (sectionId === 'donaciones' && usuarioActual) {
            loadDonaciones();
        }
        if (sectionId === 'perfil' && usuarioActual) {
            mostrarPerfilUsuario();
        }
        if (sectionId === 'admin' && usuarioActual?.rol === 'admin') {
            changeAdminTab('usuarios');
        }
    }
}

function setupForms() {
    const proyectoForm = document.getElementById('proyectoForm');
    if (proyectoForm) {
        proyectoForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await crearProyecto();
        });
    }
    
    const donacionForm = document.getElementById('donacionForm');
    if (donacionForm) {
        donacionForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await crearDonacion();
        });
    }
}

function setupAuthForms() {
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await realizarLogin();
        });
    }
    
    const usuarioForm = document.getElementById('usuarioForm');
    if (usuarioForm) {
        usuarioForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            await crearUsuario();
        });
    }
}

async function realizarLogin() {
    const email = document.getElementById('emailLogin').value;
    const password = document.getElementById('passwordLogin').value;
    
    try {
        const usuarios = await apiRequest('GET', API_CONFIG.ENDPOINTS.USUARIOS);
        
        const usuario = usuarios.find(u => u.email === email && u.contraseña === password);
        
        if (!usuario) {
            alert('Email o contraseña incorrectos');
            return;
        }
        
        usuarioActual = usuario;
        localStorage.setItem('usuarioTecnoWeb', JSON.stringify(usuario));
        
        updateUIForAuthState();
        
        document.getElementById('loginForm').reset();
        
        showSection('inicio');
        alert(`¡Bienvenido ${usuario.nombre}!`);
    } catch (error) {
        alert('Error al iniciar sesión: ' + error.message);
    }
}

function logout(e) {
    e.preventDefault();
    
    if (confirm('¿Estás seguro de que deseas salir?')) {
        usuarioActual = null;
        localStorage.removeItem('usuarioTecnoWeb');
        updateUIForAuthState();
        alert('Sesión cerrada correctamente');
    }
}

async function crearUsuario() {
    const nombre = document.getElementById('nombreUsuario').value;
    const email = document.getElementById('emailUsuario').value;
    const contraseña = document.getElementById('passwordUsuario').value;
    const rol = document.getElementById('rolUsuario').value || 'donador';
    const institucion = document.getElementById('institucionUsuario').value || null;
    const bio = document.getElementById('bioUsuario').value || null;
    const tipo_cuenta = document.getElementById('tipoCuentaUsuario').value || null;
    const cuenta = document.getElementById('cuentaUsuario').value || null;
    
    try {
        const data = { nombre, email, contraseña, rol, institucion, bio, tipo_cuenta, cuenta };
        await apiRequest('POST', API_CONFIG.ENDPOINTS.USUARIOS, data);
        alert('✅ Cuenta creada exitosamente. Por favor inicia sesión.');
        document.getElementById('usuarioForm').reset();
        showSection('login');
    } catch (error) {
        alert('❌ Error al crear usuario: ' + error.message);
    }
}

function mostrarPerfilUsuario() {
    if (!usuarioActual) return;
    
    const html = `
        <div class="profile-card">
            <div class="profile-header">
                <div class="profile-info">
                    <h3>${usuarioActual.nombre}</h3>
                    <p>${usuarioActual.email}</p>
                    <p>${usuarioActual.institucion || '-'}</p>
                </div>
                <span class="profile-badge">${usuarioActual.rol.toUpperCase()}</span>
            </div>
            
            <div class="profile-section">
                <h4>📝 Biografía</h4>
                <p>${usuarioActual.bio || 'Sin biografía'}</p>
            </div>
            
            ${usuarioActual.tipo_cuenta ? `
            <div class="profile-section">
                <h4>💰 Información Bancaria</h4>
                <p><strong>Tipo:</strong> ${usuarioActual.tipo_cuenta}</p>
                <p><strong>Cuenta:</strong> ${usuarioActual.cuenta}</p>
            </div>
            ` : ''}
            
            <div class="profile-section">
                <button class="btn btn-primary" onclick="alert('Funcionalidad próximamente')">Editar Perfil (Próximamente)</button>
            </div>
        </div>
    `;
    
    document.getElementById('perfilContent').innerHTML = html;
}

function changeAdminTab(tab) {
    document.querySelectorAll('.tab-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    if (event?.target) {
        event.target.classList.add('active');
    }
    
    if (tab === 'usuarios') loadAdminUsuarios();
    if (tab === 'proyectos') loadAdminProyectos();
    if (tab === 'donaciones') loadAdminDonaciones();
}

async function loadAdminUsuarios() {
    const content = document.getElementById('adminContent');
    try {
        const usuarios = await apiRequest('GET', API_CONFIG.ENDPOINTS.USUARIOS);
        
        if (!usuarios.length) {
            content.innerHTML = '<p>No hay usuarios</p>';
            return;
        }
        
        let html = '<table><tr><th>ID</th><th>Nombre</th><th>Email</th><th>Rol</th><th>Institución</th><th>Acciones</th></tr>';
        usuarios.forEach(user => {
            html += `
                <tr>
                    <td>${user.id}</td>
                    <td>${user.nombre}</td>
                    <td>${user.email}</td>
                    <td><span class="badge">${user.rol}</span></td>
                    <td>${user.institucion || '-'}</td>
                    <td>
                        <button class="btn btn-small btn-danger" onclick="eliminarUsuario(${user.id})">Eliminar</button>
                    </td>
                </tr>
            `;
        });
        html += '</table>';
        content.innerHTML = html;
    } catch (error) {
        content.innerHTML = `<p class="error">Error: ${error.message}</p>`;
    }
}

async function loadAdminProyectos() {
    const content = document.getElementById('adminContent');
    try {
        const proyectos = await apiRequest('GET', API_CONFIG.ENDPOINTS.PROYECTOS);
        
        if (!proyectos.length) {
            content.innerHTML = '<p>No hay proyectos</p>';
            return;
        }
        
        let html = '<table><tr><th>ID</th><th>Título</th><th>Creador</th><th>Objetivo</th><th>Recaudado</th><th>Estado</th><th>Acciones</th></tr>';
        proyectos.forEach(p => {
            html += `
                <tr>
                    <td>${p.id}</td>
                    <td>${p.titulo}</td>
                    <td>${p.creador_id}</td>
                    <td>$${(p.monto_objetivo / 100).toFixed(2)}</td>
                    <td>$${(p.monto_recaudado / 100).toFixed(2)}</td>
                    <td><span class="badge">${p.estado}</span></td>
                    <td>
                        <button class="btn btn-small btn-danger" onclick="eliminarProyecto(${p.id})">Eliminar</button>
                    </td>
                </tr>
            `;
        });
        html += '</table>';
        content.innerHTML = html;
    } catch (error) {
        content.innerHTML = `<p class="error">Error: ${error.message}</p>`;
    }
}

async function loadAdminDonaciones() {
    const content = document.getElementById('adminContent');
    try {
        const donaciones = await apiRequest('GET', API_CONFIG.ENDPOINTS.DONACIONES);
        
        if (!donaciones.length) {
            content.innerHTML = '<p>No hay donaciones</p>';
            return;
        }
        
        let html = '<table><tr><th>ID</th><th>Proyecto</th><th>Donador</th><th>Monto</th><th>Estado</th><th>Acciones</th></tr>';
        donaciones.forEach(d => {
            html += `
                <tr>
                    <td>${d.id}</td>
                    <td>${d.proyecto_id}</td>
                    <td>${d.donador_id}</td>
                    <td>$${(d.monto / 100).toFixed(2)}</td>
                    <td><span class="badge">${d.estado}</span></td>
                    <td>
                        <button class="btn btn-small btn-danger" onclick="eliminarDonacion(${d.id})">Eliminar</button>
                    </td>
                </tr>
            `;
        });
        html += '</table>';
        content.innerHTML = html;
    } catch (error) {
        content.innerHTML = `<p class="error">Error: ${error.message}</p>`;
    }
}

async function eliminarUsuario(id) {
    if (!confirm('¿Está seguro de eliminar este usuario?')) return;
    try {
        await apiRequest('DELETE', `${API_CONFIG.ENDPOINTS.USUARIOS}/${id}`);
        alert('Usuario eliminado');
        changeAdminTab('usuarios');
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function eliminarProyecto(id) {
    if (!confirm('¿Está seguro de eliminar este proyecto?')) return;
    try {
        await apiRequest('DELETE', `${API_CONFIG.ENDPOINTS.PROYECTOS}/${id}`);
        alert('Proyecto eliminado');
        changeAdminTab('proyectos');
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function eliminarDonacion(id) {
    if (!confirm('¿Está seguro de eliminar esta donación?')) return;
    try {
        await apiRequest('DELETE', `${API_CONFIG.ENDPOINTS.DONACIONES}/${id}`);
        alert('Donación eliminada');
        changeAdminTab('donaciones');
    } catch (error) {
        alert('Error: ' + error.message);
    }
}

async function loadProyectos() {
    const contentArea = document.getElementById('proyectos-content');
    try {
        const proyectos = await apiRequest('GET', API_CONFIG.ENDPOINTS.PROYECTOS);
        
        if (!proyectos.length) {
            contentArea.innerHTML = '<p>No hay proyectos disponibles</p>';
            return;
        }
        
        let html = '';
        proyectos.forEach(proyecto => {
            const porcentaje = (proyecto.monto_recaudado / proyecto.monto_objetivo * 100).toFixed(1);
            const imagenHtml = proyecto.imagen_url ? `<img src="${proyecto.imagen_url}" alt="${proyecto.titulo}" class="proyecto-imagen">` : '<div class="proyecto-imagen-placeholder">Sin imagen</div>';
            const cuentaInfo = proyecto.cuenta_recepcion ? `<p><strong>💰 Recibir en:</strong> ${proyecto.tipo_cuenta}</p>` : '';
            
            html += `
                <div class="proyecto-card">
                    ${imagenHtml}
                    <h3>${proyecto.titulo}</h3>
                    <p class="categoria"><span class="badge-category">${proyecto.categoria}</span></p>
                    <p class="descripcion">${proyecto.descripcion.substring(0, 150)}...</p>
                    ${cuentaInfo}
                    
                    <div class="meta-info">
                        <p><strong>Objetivo:</strong> $${(proyecto.monto_objetivo / 100).toFixed(2)}</p>
                        <p><strong>Recaudado:</strong> $${(proyecto.monto_recaudado / 100).toFixed(2)}</p>
                        <p><strong>👥 Donantes:</strong> ${proyecto.numero_donantes}</p>
                    </div>
                    
                    <div class="progress-bar">
                        <div class="progress" style="width: ${Math.min(porcentaje, 100)}%"></div>
                    </div>
                    <p class="progress-text">${porcentaje}% completado</p>
                    
                    <div class="actions">
                        <button class="btn btn-small btn-primary" onclick="verProyecto(${proyecto.id})">Ver Detalles</button>
                        <button class="btn btn-small btn-success" onclick="donarProyecto(${proyecto.id})">Donar Ahora</button>
                    </div>
                </div>
            `;
        });
        contentArea.innerHTML = html;
    } catch (error) {
        contentArea.innerHTML = `<p class="error">Error al cargar proyectos: ${error.message}</p>`;
    }
}

async function crearProyecto() {
    const titulo = document.getElementById('tituloProyecto').value;
    const descripcion = document.getElementById('descripcionProyecto').value;
    const categoria = document.getElementById('categoriaProyecto').value;
    const montoObjetivo = parseInt(document.getElementById('montoObjetivoProyecto').value * 100);
    const imagen_url = document.getElementById('imagenProyecto').value || null;
    const url_github = document.getElementById('urlGithubProyecto').value || null;
    const url_doc = document.getElementById('urlDocProyecto').value || null;
    const tipo_cuenta = document.getElementById('tipoCuentaProyecto').value;
    const cuenta_recepcion = document.getElementById('cuentaRecepcionProyecto').value;
    
    try {
        const data = { 
            titulo, descripcion, categoria, monto_objetivo: montoObjetivo,
            imagen_url, url_github, url_doc, tipo_cuenta, cuenta_recepcion,
            creador_id: usuarioActual.id
        };
        await apiRequest('POST', API_CONFIG.ENDPOINTS.PROYECTOS, data);
        alert('✅ ¡Proyecto publicado exitosamente!');
        document.getElementById('proyectoForm').reset();
        loadProyectos();
    } catch (error) {
        alert('❌ Error al crear proyecto: ' + error.message);
    }
}

async function loadDonaciones() {
    const contentArea = document.getElementById('donaciones-content');
    const proyectoSelect = document.getElementById('proyectoIdDonacion');
    
    if (proyectoSelect) {
        try {
            const proyectos = await apiRequest('GET', API_CONFIG.ENDPOINTS.PROYECTOS);
            let optionsHtml = '<option value="">Selecciona un proyecto...</option>';
            proyectos.forEach(p => {
                optionsHtml += `<option value="${p.id}" data-cuenta="${p.cuenta_recepcion}" data-tipo="${p.tipo_cuenta}">${p.titulo} - $${(p.monto_objetivo / 100).toFixed(2)}</option>`;
            });
            proyectoSelect.innerHTML = optionsHtml;
            
            proyectoSelect.addEventListener('change', function() {
                const selectedOption = this.options[this.selectedIndex];
                const detalleDiv = document.getElementById('detalleProyectoDonacion');
                if (this.value) {
                    const cuenta = selectedOption.getAttribute('data-cuenta');
                    const tipo = selectedOption.getAttribute('data-tipo');
                    detalleDiv.style.display = 'block';
                    document.getElementById('cuentaPara').innerHTML = `<strong>💳 ${tipo}:</strong> ${cuenta}`;
                } else {
                    detalleDiv.style.display = 'none';
                }
            });
        } catch (error) {
            console.error('Error al cargar proyectos:', error);
        }
    }
    
    try {
        const donaciones = await apiRequest('GET', API_CONFIG.ENDPOINTS.DONACIONES);
        
        if (!donaciones.length) {
            contentArea.innerHTML = '<p>No hay donaciones realizadas</p>';
            return;
        }
        
        let html = '<table><tr><th>ID</th><th>Proyecto</th><th>Monto</th><th>Comprobante</th><th>Estado</th><th>Fecha</th></tr>';
        donaciones.forEach(donacion => {
            const comprobante = donacion.comprobante_url ? `<a href="${donacion.comprobante_url}" target="_blank">Ver</a>` : 'No subido';
            html += `
                <tr>
                    <td>${donacion.id}</td>
                    <td>${donacion.proyecto_id}</td>
                    <td>$${(donacion.monto / 100).toFixed(2)}</td>
                    <td>${comprobante}</td>
                    <td><span class="badge-${donacion.estado}">${donacion.estado}</span></td>
                    <td>${new Date(donacion.fecha_creacion).toLocaleDateString()}</td>
                </tr>
            `;
        });
        html += '</table>';
        contentArea.innerHTML = html;
    } catch (error) {
        contentArea.innerHTML = `<p class="error">Error al cargar donaciones: ${error.message}</p>`;
    }
}

async function crearDonacion() {
    const proyectoId = parseInt(document.getElementById('proyectoIdDonacion').value);
    const monto = parseInt(document.getElementById('montoDonacion').value * 100);
    const mensaje = document.getElementById('mensajeDonacion').value || null;
    const comprobante_url = document.getElementById('comprobanteDonacion').value || null;
    
    try {
        const data = { 
            proyecto_id: proyectoId, monto, mensaje, comprobante_url,
            donador_id: usuarioActual.id
        };
        await apiRequest('POST', API_CONFIG.ENDPOINTS.DONACIONES, data);
        alert('✅ ¡Donación registrada exitosamente! Gracias por apoyar este proyecto.');
        document.getElementById('donacionForm').reset();
        loadDonaciones();
        loadProyectos();
    } catch (error) {
        alert('❌ Error al realizar donación: ' + error.message);
    }
}

function verProyecto(id) {
    alert('Ver detalles del proyecto ' + id + ' - Funcionalidad próxima');
}

function donarProyecto(id) {
    if (!usuarioActual) {
        alert('Debes iniciar sesión para donar');
        showSection('login');
        return;
    }
    showSection('donaciones');
    setTimeout(() => {
        const select = document.getElementById('proyectoIdDonacion');
        if (select) {
            select.value = id;
            select.dispatchEvent(new Event('change'));
        }
    }, 100);
}

function updateFormFields() {
    const rol = document.getElementById('rolUsuario').value;
    const formaCuentas = document.getElementById('formaCuentas');
    formaCuentas.style.display = rol === 'creador' ? 'grid' : 'none';
}

function loadInitialData() {
    const apiUrlInput = document.getElementById('apiUrl');
    if (apiUrlInput) {
        apiUrlInput.value = API_CONFIG.BASE_URL;
    }
}

async function checkApiStatusOnLoad() {
    const status = await checkApiStatus();
    console.log('Estado del API:', status);
}

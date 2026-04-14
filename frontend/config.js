/**
 * Configuración del Cliente - TecnoWeb
 */

const API_CONFIG = {
    // URL base del API - cambia según tu entorno
    BASE_URL: localStorage.getItem('apiUrl') || 'http://localhost:8000',
    
    // Endpoints
    ENDPOINTS: {
        USUARIOS: '/api/v1/usuarios',
        PROYECTOS: '/api/v1/proyectos',
        DONACIONES: '/api/v1/donaciones',
        HEALTH: '/health'
    },
    
    // Timeout para las peticiones (ms)
    TIMEOUT: 5000,
    
    // Headers por defecto
    HEADERS: {
        'Content-Type': 'application/json'
    }
};

/**
 * Función auxiliar para hacer peticiones HTTP
 */
async function apiRequest(method, endpoint, data = null) {
    try {
        const url = `${API_CONFIG.BASE_URL}${endpoint}`;
        const options = {
            method: method,
            headers: API_CONFIG.HEADERS
        };
        
        if (data && (method === 'POST' || method === 'PUT')) {
            options.body = JSON.stringify(data);
        }
        
        const response = await fetch(url, options);
        
        if (!response.ok) {
            throw new Error(`HTTP ${response.status}: ${response.statusText}`);
        }
        
        return await response.json();
    } catch (error) {
        console.error('Error en petición HTTP:', error);
        throw error;
    }
}

/**
 * Función para verificar el estado del API
 */
async function checkApiStatus() {
    try {
        const response = await apiRequest('GET', API_CONFIG.ENDPOINTS.HEALTH);
        return response;
    } catch (error) {
        return { status: 'offline', message: 'No se puede conectar al API' };
    }
}

/**
 * Función para guardar configuración
 */
function saveConfig(newUrl) {
    localStorage.setItem('apiUrl', newUrl);
    API_CONFIG.BASE_URL = newUrl;
    console.log('Configuración guardada:', newUrl);
}

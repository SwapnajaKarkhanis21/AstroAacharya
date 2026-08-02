// Admin Authentication
const ADMIN_API_BASE = '/api';

async function adminAPICall(endpoint, options = {}) {
    const token = localStorage.getItem('adminToken');
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(`${ADMIN_API_BASE}${endpoint}`, {
        ...options,
        headers,
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || error.error || 'API call failed');
    }
    
    return response.json();
}

async function adminLogin(email, password) {
    const response = await adminAPICall('/auth/admin-login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
    localStorage.setItem('adminToken', response.token);
    localStorage.setItem('admin', JSON.stringify(response.admin));
    return response;
}

function adminLogout() {
    localStorage.removeItem('adminToken');
    localStorage.removeItem('admin');
    window.location.href = '/admin/';
}

function isAdminAuthenticated() {
    return localStorage.getItem('adminToken') !== null;
}

function requireAdminAuth() {
    if (!isAdminAuthenticated()) {
        window.location.href = '/admin/';
    }
}

// Login form handler
document.addEventListener('DOMContentLoaded', () => {
    const loginForm = document.getElementById('loginForm');
    if (loginForm) {
        loginForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const email = document.getElementById('email').value;
            const password = document.getElementById('password').value;
            
            try {
                await adminLogin(email, password);
                window.location.href = '/admin/dashboard';
            } catch (error) {
                alert('Login failed: ' + error.message);
            }
        });
    }
    
    // Logout handler
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            adminLogout();
        });
    }
    
    // Check authentication for protected pages
    const protectedPages = ['dashboard', 'users', 'reports', 'experts', 'payments', 'datasets', 'translations', 'analytics'];
    const currentPath = window.location.pathname;
    
    if (protectedPages.some(page => currentPath.includes(page))) {
        requireAdminAuth();
    }
});

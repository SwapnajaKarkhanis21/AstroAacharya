// Expert Authentication
const EXPERT_API_BASE = '/api';

async function expertAPICall(endpoint, options = {}) {
    const token = localStorage.getItem('expertToken');
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(`${EXPERT_API_BASE}${endpoint}`, {
        ...options,
        headers,
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || error.error || 'API call failed');
    }
    
    return response.json();
}

async function expertLogin(email, password) {
    const response = await expertAPICall('/auth/expert-login', {
        method: 'POST',
        body: JSON.stringify({ email, password }),
    });
    localStorage.setItem('expertToken', response.token);
    localStorage.setItem('expert', JSON.stringify(response.expert));
    return response;
}

function expertLogout() {
    localStorage.removeItem('expertToken');
    localStorage.removeItem('expert');
    window.location.href = '/expert/';
}

function isExpertAuthenticated() {
    return localStorage.getItem('expertToken') !== null;
}

function requireExpertAuth() {
    if (!isExpertAuthenticated()) {
        window.location.href = '/expert/';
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
                await expertLogin(email, password);
                window.location.href = '/expert/dashboard';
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
            expertLogout();
        });
    }
    
    // Check authentication for protected pages
    const protectedPages = ['dashboard', 'consultations', 'reports', 'remedies', 'profile'];
    const currentPath = window.location.pathname;
    
    if (protectedPages.some(page => currentPath.includes(page))) {
        requireExpertAuth();
    }
});

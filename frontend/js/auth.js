// API Configuration
const API_BASE_URL = '/api';

// API Helper Functions
async function apiCall(endpoint, options = {}) {
    const token = localStorage.getItem('token');
    const headers = {
        'Content-Type': 'application/json',
        ...options.headers,
    };
    
    if (token) {
        headers['Authorization'] = `Bearer ${token}`;
    }
    
    const response = await fetch(`${API_BASE_URL}${endpoint}`, {
        ...options,
        headers,
    });
    
    if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || error.error || 'API call failed');
    }
    
    return response.json();
}

// Authentication API
const authAPI = {
    async login(email, password) {
        return apiCall('/auth/login', {
            method: 'POST',
            body: JSON.stringify({ email, password }),
        });
    },
    
    async register(data) {
        return apiCall('/auth/register', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },
    
    logout() {
        localStorage.removeItem('token');
        localStorage.removeItem('user');
        window.location.href = '/user/';
    },
};

// Check authentication status
function isAuthenticated() {
    return localStorage.getItem('token') !== null;
}

// Redirect if not authenticated
function requireAuth() {
    if (!isAuthenticated()) {
        window.location.href = '/user/';
    }
}

// Load user data
async function loadUserData() {
    try {
        const user = JSON.parse(localStorage.getItem('user'));
        if (user) {
            const userNameEl = document.getElementById('userName');
            if (userNameEl) {
                userNameEl.textContent = user.name;
            }
        }
    } catch (error) {
        console.error('Error loading user data:', error);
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
                const response = await authAPI.login(email, password);
                localStorage.setItem('token', response.token);
                localStorage.setItem('user', JSON.stringify(response.user));
                window.location.href = '/user/dashboard';
            } catch (error) {
                alert('Login failed: ' + error.message);
            }
        });
    }
    
    // Register form handler
    const registerForm = document.getElementById('registerForm');
    if (registerForm) {
        registerForm.addEventListener('submit', async (e) => {
            e.preventDefault();
            
            const password = document.getElementById('password').value;
            const confirmPassword = document.getElementById('confirmPassword').value;
            
            if (password !== confirmPassword) {
                alert('Passwords do not match');
                return;
            }
            
            const data = {
                name: document.getElementById('name').value,
                email: document.getElementById('email').value,
                phone: document.getElementById('phone').value,
                password: password,
                preferred_language: document.getElementById('language').value,
            };
            
            try {
                const response = await authAPI.register(data);
                localStorage.setItem('token', response.token);
                localStorage.setItem('user', JSON.stringify(response));
                window.location.href = '/user/dashboard';
            } catch (error) {
                alert('Registration failed: ' + error.message);
            }
        });
    }
    
    // Logout handler
    const logoutBtn = document.getElementById('logoutBtn');
    if (logoutBtn) {
        logoutBtn.addEventListener('click', (e) => {
            e.preventDefault();
            authAPI.logout();
        });
    }
    
    // Check authentication for protected pages
    const protectedPages = ['dashboard', 'profile', 'reports', 'consultations', 'assistant'];
    const currentPath = window.location.pathname;
    
    if (protectedPages.some(page => currentPath.includes(page))) {
        requireAuth();
    }
});

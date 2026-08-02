// API Configuration
// window.API_BASE_URL is set by config.js (loaded before this file).
// Falls back to '/api' for plain browser use without config.js.
const API_BASE_URL = window.API_BASE_URL || '/api';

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

// User API
const userAPI = {
    async getProfile() {
        return apiCall('/users/profile');
    },
    
    async updateProfile(data) {
        return apiCall('/users/profile', {
            method: 'PUT',
            body: JSON.stringify(data),
        });
    },
    
    async updateBirthDetails(data) {
        return apiCall('/users/birth-details', {
            method: 'PUT',
            body: JSON.stringify(data),
        });
    },
    
    async getReports(reportType = null) {
        const params = reportType ? `?report_type=${reportType}` : '';
        return apiCall(`/reports${params}`);
    },
    
    async getConsultations() {
        return apiCall('/consultations');
    },
};

// Reports API
const reportsAPI = {
    async generateNumerologyReport(data) {
        return apiCall('/reports/numerology', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },
    
    async generateAstrologyReport(data) {
        return apiCall('/reports/astrology', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },
    
    async getReport(reportId) {
        return apiCall(`/reports/${reportId}`);
    },
    
    async downloadReport(reportId) {
        const token = localStorage.getItem('token');
        window.open(`${API_BASE_URL}/reports/${reportId}/download?token=${token}`, '_blank');
    },
    
    async regenerateReport(reportId, language) {
        return apiCall(`/reports/${reportId}/regenerate`, {
            method: 'POST',
            body: JSON.stringify({ language }),
        });
    },
};

// Payments API
const paymentsAPI = {
    async getQRCode(reportType) {
        return apiCall(`/payments/qr?report_type=${reportType}`);
    },
    
    async uploadScreenshot(file, reportType) {
        const formData = new FormData();
        formData.append('file', file);
        formData.append('report_type', reportType);
        
        const token = localStorage.getItem('token');
        const response = await fetch(`${API_BASE_URL}/payments/upload`, {
            method: 'POST',
            headers: {
                'Authorization': `Bearer ${token}`,
            },
            body: formData,
        });
        
        if (!response.ok) {
            const error = await response.json();
            throw new Error(error.detail || error.error || 'Upload failed');
        }
        
        return response.json();
    },
    
    async getPaymentStatus(paymentId) {
        return apiCall(`/payments/${paymentId}`);
    },
    
    async getPayments() {
        return apiCall('/payments');
    },
};

// Consultations API
const consultationsAPI = {
    async getExperts() {
        return apiCall('/consultations/experts');
    },
    
    async getAvailableSlots(expertId, date) {
        return apiCall(`/consultations/slots?expert_id=${expertId}&date=${date}`);
    },
    
    async bookConsultation(data) {
        return apiCall('/consultations/book', {
            method: 'POST',
            body: JSON.stringify(data),
        });
    },
    
    async cancelConsultation(consultationId) {
        return apiCall(`/consultations/${consultationId}/cancel`, {
            method: 'POST',
        });
    },
};

// Assistant API
const assistantAPI = {
    async query(query, language = 'en') {
        return apiCall('/assistant/query', {
            method: 'POST',
            body: JSON.stringify({ query, language }),
        });
    },
    
    async getHistory(limit = 10) {
        return apiCall(`/assistant/history?limit=${limit}`);
    },
};

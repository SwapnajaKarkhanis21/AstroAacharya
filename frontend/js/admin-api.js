// Admin API Functions

async function loadDashboardStats() {
    try {
        const response = await adminAPICall('/admin/analytics');
        document.getElementById('totalUsers').textContent = response.total_users;
        document.getElementById('totalReports').textContent = response.total_reports;
        document.getElementById('totalConsultations').textContent = response.total_consultations;
        document.getElementById('totalRevenue').textContent = `₹${response.total_revenue}`;
        document.getElementById('pendingPayments').textContent = response.pending_payments;
        document.getElementById('activeConsultations').textContent = response.active_consultations;
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}

async function loadRecentActivity() {
    try {
        const response = await adminAPICall('/admin/reports?page=1&limit=5');
        const activityList = document.getElementById('recentActivity');
        
        if (response.reports.length === 0) {
            activityList.innerHTML = '<p class="empty-state">No recent activity</p>';
            return;
        }
        
        activityList.innerHTML = response.reports.map(report => `
            <div class="activity-item">
                <h4>${report.report_type.charAt(0).toUpperCase() + report.report_type.slice(1)} Report</h4>
                <p>User ID: ${report.user_id}</p>
                <p>Generated: ${new Date(report.generated_at).toLocaleString()}</p>
                <p>Status: ${report.status}</p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading recent activity:', error);
    }
}

async function loadPendingVerifications() {
    try {
        const response = await adminAPICall('/admin/payments/pending');
        const verificationList = document.getElementById('pendingVerifications');
        
        if (response.payments.length === 0) {
            verificationList.innerHTML = '<p class="empty-state">No pending verifications</p>';
            return;
        }
        
        verificationList.innerHTML = response.payments.map(payment => `
            <div class="verification-item">
                <h4>Payment #${payment.id}</h4>
                <p>User ID: ${payment.user_id}</p>
                <p>Type: ${payment.report_type}</p>
                <p>Amount: ₹${payment.amount}</p>
                <p>Date: ${new Date(payment.created_at).toLocaleString()}</p>
                <button class="btn btn-primary" onclick="openVerificationModal(${payment.id})">Verify</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading pending verifications:', error);
    }
}

async function loadUsers(page = 1) {
    try {
        const response = await adminAPICall(`/admin/users?page=${page}&limit=20`);
        const tableBody = document.getElementById('usersTableBody');
        
        if (response.users.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="9" class="empty-state">No users found</td></tr>';
            return;
        }
        
        tableBody.innerHTML = response.users.map(user => `
            <tr>
                <td>${user.id}</td>
                <td>${user.name}</td>
                <td>${user.email}</td>
                <td>${user.phone || '-'}</td>
                <td>${user.preferred_language}</td>
                <td>${user.is_active ? 'Active' : 'Inactive'}</td>
                <td>${user.report_count || 0}</td>
                <td>${new Date(user.created_at).toLocaleDateString()}</td>
                <td>
                    <button class="btn btn-secondary" onclick="viewUser(${user.id})">View</button>
                </td>
            </tr>
        `).join('');
        
        document.getElementById('pageInfo').textContent = `Page ${page}`;
    } catch (error) {
        console.error('Error loading users:', error);
    }
}

async function loadExperts() {
    try {
        const response = await adminAPICall('/admin/experts');
        const tableBody = document.getElementById('expertsTableBody');
        
        if (response.experts.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="8" class="empty-state">No experts found</td></tr>';
            return;
        }
        
        tableBody.innerHTML = response.experts.map(expert => `
            <tr>
                <td>${expert.id}</td>
                <td>${expert.name}</td>
                <td>${expert.email}</td>
                <td>${expert.specialization}</td>
                <td>${expert.phone || '-'}</td>
                <td>${expert.experience_years || 0} years</td>
                <td>${expert.is_active ? 'Active' : 'Inactive'}</td>
                <td>
                    <button class="btn btn-secondary" onclick="toggleExpertStatus(${expert.id})">
                        ${expert.is_active ? 'Deactivate' : 'Activate'}
                    </button>
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading experts:', error);
    }
}

async function loadPendingPayments() {
    try {
        const response = await adminAPICall('/admin/payments/pending');
        const paymentsList = document.getElementById('pendingPayments');
        
        if (response.payments.length === 0) {
            paymentsList.innerHTML = '<p class="empty-state">No pending payments</p>';
            return;
        }
        
        paymentsList.innerHTML = response.payments.map(payment => `
            <div class="payment-card">
                <h4>Payment #${payment.id}</h4>
                <p>User ID: ${payment.user_id}</p>
                <p>Type: ${payment.report_type}</p>
                <p>Amount: ₹${payment.amount}</p>
                <p>Date: ${new Date(payment.created_at).toLocaleString()}</p>
                <span class="status pending">Pending</span>
                <br><br>
                <button class="btn btn-primary" onclick="openVerificationModal(${payment.id})">Verify</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading pending payments:', error);
    }
}

async function loadAllPayments(page = 1) {
    try {
        const response = await adminAPICall(`/admin/payments?page=${page}&limit=20`);
        const tableBody = document.getElementById('paymentsTableBody');
        
        if (response.payments.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="7" class="empty-state">No payments found</td></tr>';
            return;
        }
        
        tableBody.innerHTML = response.payments.map(payment => `
            <tr>
                <td>${payment.id}</td>
                <td>${payment.user_id}</td>
                <td>${payment.report_type}</td>
                <td>₹${payment.amount}</td>
                <td><span class="status ${payment.status}">${payment.status}</span></td>
                <td>${new Date(payment.created_at).toLocaleDateString()}</td>
                <td>
                    ${payment.status === 'uploaded' ? '<button class="btn btn-primary" onclick="openVerificationModal(' + payment.id + ')">Verify</button>' : '-'}
                </td>
            </tr>
        `).join('');
    } catch (error) {
        console.error('Error loading payments:', error);
    }
}

// Verification Modal
function openVerificationModal(paymentId) {
    document.getElementById('paymentId').value = paymentId;
    document.getElementById('verificationModal').style.display = 'block';
}

// Verification form handler
document.getElementById('verificationForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const paymentId = parseInt(document.getElementById('paymentId').value);
    const verified = document.querySelector('input[name="verified"]:checked').value === 'true';
    const notes = document.getElementById('notes').value;
    
    try {
        await adminAPICall(`/admin/payments/${paymentId}/verify`, {
            method: 'PUT',
            body: JSON.stringify({ verified, notes }),
        });
        alert('Payment verification submitted');
        document.getElementById('verificationModal').style.display = 'none';
        loadPendingPayments();
        loadAllPayments();
    } catch (error) {
        alert('Verification failed: ' + error.message);
    }
});

// Expert form handler
document.getElementById('expertForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        email: document.getElementById('expertEmail').value,
        password: document.getElementById('expertPassword').value,
        name: document.getElementById('expertName').value,
        specialization: document.getElementById('expertSpecialization').value,
        phone: document.getElementById('expertPhone').value,
        experience_years: parseInt(document.getElementById('expertExperience').value) || 0,
        bio: document.getElementById('expertBio').value,
    };
    
    try {
        await adminAPICall('/admin/experts', {
            method: 'POST',
            body: JSON.stringify(data),
        });
        alert('Expert added successfully');
        document.getElementById('expertModal').style.display = 'none';
        loadExperts();
    } catch (error) {
        alert('Failed to add expert: ' + error.message);
    }
});

// Modal helpers
function openModal(modalId) {
    document.getElementById(modalId).style.display = 'block';
}

// Close modal handlers
document.querySelectorAll('.close').forEach(closeBtn => {
    closeBtn.addEventListener('click', () => {
        closeBtn.closest('.modal').style.display = 'none';
    });
});

window.onclick = function(event) {
    if (event.target.classList.contains('modal')) {
        event.target.style.display = 'none';
    }
};

// Export functions to window
window.openVerificationModal = openVerificationModal;
window.toggleExpertStatus = async (expertId) => {
    try {
        await adminAPICall(`/admin/experts/${expertId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ is_active: true }),
        });
        loadExperts();
    } catch (error) {
        alert('Failed to update expert status: ' + error.message);
    }
};

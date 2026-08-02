// Expert API Functions

async function loadDashboardStats() {
    try {
        const response = await expertAPICall('/experts/consultations');
        const consultations = response.consultations;
        
        document.getElementById('totalConsultations').textContent = consultations.length;
        document.getElementById('pendingConsultations').textContent = consultations.filter(c => c.status === 'pending').length;
        document.getElementById('completedConsultations').textContent = consultations.filter(c => c.status === 'completed').length;
        document.getElementById('inProgressConsultations').textContent = consultations.filter(c => c.status === 'in_progress').length;
    } catch (error) {
        console.error('Error loading dashboard stats:', error);
    }
}

async function loadUpcomingConsultations() {
    try {
        const response = await expertAPICall('/consultations/upcoming');
        const upcomingList = document.getElementById('upcomingConsultations');
        
        if (response.consultations.length === 0) {
            upcomingList.innerHTML = '<p class="empty-state">No upcoming consultations</p>';
            return;
        }
        
        upcomingList.innerHTML = response.consultations.map(consultation => `
            <div class="consultation-item">
                <h4>Consultation #${consultation.id}</h4>
                <p>User ID: ${consultation.user_id}</p>
                <p>Date: ${consultation.scheduled_date}</p>
                <p>Time: ${consultation.scheduled_time}</p>
                <p>Status: <span class="status ${consultation.status}">${consultation.status}</span></p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading upcoming consultations:', error);
    }
}

async function loadRecentActivity() {
    try {
        const response = await expertAPICall('/experts/consultations');
        const consultations = response.consultations.slice(0, 5);
        const activityList = document.getElementById('recentActivity');
        
        if (consultations.length === 0) {
            activityList.innerHTML = '<p class="empty-state">No recent activity</p>';
            return;
        }
        
        activityList.innerHTML = consultations.map(consultation => `
            <div class="activity-item">
                <h4>Consultation #${consultation.id}</h4>
                <p>Status: ${consultation.status}</p>
                <p>Updated: ${new Date(consultation.updated_at).toLocaleString()}</p>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading recent activity:', error);
    }
}

async function loadConsultations(status = null) {
    try {
        let endpoint = '/experts/consultations';
        if (status) {
            endpoint += `?status=${status}`;
        }
        
        const response = await expertAPICall(endpoint);
        const consultationsList = document.getElementById('consultationsList');
        
        if (response.consultations.length === 0) {
            consultationsList.innerHTML = '<p class="empty-state">No consultations found</p>';
            return;
        }
        
        consultationsList.innerHTML = response.consultations.map(consultation => `
            <div class="consultation-item">
                <h4>Consultation #${consultation.id}</h4>
                <p>User: ${consultation.user_name}</p>
                <p>Scheduled: ${consultation.scheduled_date} at ${consultation.scheduled_time}</p>
                <p>Status: <span class="status ${consultation.status}">${consultation.status}</span></p>
                <p>Notes: ${consultation.notes || 'None'}</p>
                <button class="btn btn-primary" onclick="openConsultationModal(${consultation.id})">View Details</button>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading consultations:', error);
    }
}

function filterConsultations(status) {
    loadConsultations(status === 'all' ? null : status);
}

// Consultation Modal
let currentConsultationId = null;

function openConsultationModal(consultationId) {
    currentConsultationId = consultationId;
    document.getElementById('consultationId').value = consultationId;
    document.getElementById('consultationModal').style.display = 'block';
    loadConsultationDetails(consultationId);
    loadConsultationNotes(consultationId);
}

async function loadConsultationDetails(consultationId) {
    try {
        const response = await expertAPICall('/experts/consultations');
        const consultation = response.consultations.find(c => c.id === consultationId);
        
        if (consultation) {
            document.getElementById('consultationDetails').innerHTML = `
                <p><strong>User:</strong> ${consultation.user_name}</p>
                <p><strong>Scheduled:</strong> ${consultation.scheduled_date} at ${consultation.scheduled_time}</p>
                <p><strong>Status:</strong> ${consultation.status}</p>
                <p><strong>Notes:</strong> ${consultation.notes || 'None'}</p>
            `;
        }
    } catch (error) {
        console.error('Error loading consultation details:', error);
    }
}

async function loadConsultationNotes(consultationId) {
    try {
        const response = await expertAPICall(`/experts/consultations/${consultationId}/notes`);
        const existingNotes = document.getElementById('existingNotes');
        
        if (response.notes.length === 0) {
            existingNotes.innerHTML = '<p class="empty-state">No notes yet</p>';
            return;
        }
        
        existingNotes.innerHTML = response.notes.map(note => `
            <div class="note-item">
                <span class="note-type">${note.note_type}</span>
                <p>${note.note}</p>
                <small>${new Date(note.created_at).toLocaleString()}</small>
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading consultation notes:', error);
    }
}

async function updateStatus(newStatus) {
    if (!currentConsultationId) return;
    
    try {
        await expertAPICall(`/experts/consultations/${currentConsultationId}/status`, {
            method: 'PUT',
            body: JSON.stringify({ status: newStatus }),
        });
        alert('Status updated successfully');
        document.getElementById('consultationModal').style.display = 'none';
        loadConsultations();
    } catch (error) {
        alert('Failed to update status: ' + error.message);
    }
}

// Note form handler
document.getElementById('noteForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const consultationId = parseInt(document.getElementById('consultationId').value);
    const note = document.getElementById('noteContent').value;
    const noteType = document.getElementById('noteType').value;
    
    try {
        await expertAPICall(`/experts/consultations/${consultationId}/notes`, {
            method: 'POST',
            body: JSON.stringify({ note, note_type: noteType }),
        });
        alert('Note added successfully');
        document.getElementById('noteContent').value = '';
        loadConsultationNotes(consultationId);
    } catch (error) {
        alert('Failed to add note: ' + error.message);
    }
});

// Profile form handler
document.getElementById('profileForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        phone: document.getElementById('phone').value,
        experience_years: parseInt(document.getElementById('experience').value) || 0,
        bio: document.getElementById('bio').value,
    };
    
    try {
        await expertAPICall('/experts/profile', {
            method: 'PUT',
            body: JSON.stringify(data),
        });
        alert('Profile updated successfully');
    } catch (error) {
        alert('Failed to update profile: ' + error.message);
    }
});

async function loadProfile() {
    try {
        const response = await expertAPICall('/experts/profile');
        const expert = response;
        
        document.getElementById('name').value = expert.name;
        document.getElementById('email').value = expert.email;
        document.getElementById('phone').value = expert.phone || '';
        document.getElementById('specialization').value = expert.specialization;
        document.getElementById('experience').value = expert.experience_years || 0;
        document.getElementById('bio').value = expert.bio || '';
    } catch (error) {
        console.error('Error loading profile:', error);
    }
}

// Modal helpers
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
window.filterConsultations = filterConsultations;
window.openConsultationModal = openConsultationModal;
window.updateStatus = updateStatus;

// Tab switching
document.querySelectorAll('.tab-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.querySelectorAll('.tab-btn').forEach(b => b.classList.remove('active'));
        document.querySelectorAll('.tab-content').forEach(c => c.classList.remove('active'));
        
        btn.classList.add('active');
        document.getElementById(`${btn.dataset.tab}-tab`).classList.add('active');
    });
});

// Modal handling
function openModal(modalId) {
    document.getElementById(modalId).style.display = 'flex';
}

function closeModal(modalId) {
    document.getElementById(modalId).style.display = 'none';
}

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

// Show numerology form
function showNumerologyForm() {
    openModal('numerologyModal');
}

// Show astrology form
function showAstrologyForm() {
    openModal('astrologyModal');
}

// Show combined form
function showCombinedForm() {
    alert('Combined report generation will be available soon!');
}

// Numerology form handler
document.getElementById('numerologyForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById('numName').value,
        birth_date: document.getElementById('numBirthDate').value,
        language: document.getElementById('numLanguage').value,
    };
    
    try {
        const response = await reportsAPI.generateNumerologyReport(data);
        alert('Report generated successfully!');
        closeModal('numerologyModal');
        loadMyReports();
    } catch (error) {
        alert('Report generation failed: ' + error.message);
    }
});

// Astrology form handler
document.getElementById('astrologyForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const data = {
        name: document.getElementById('astroName').value,
        birth_date: document.getElementById('astroBirthDate').value,
        birth_time: document.getElementById('astroBirthTime').value,
        birth_place: document.getElementById('astroBirthPlace').value,
        latitude: parseFloat(document.getElementById('astroLatitude').value),
        longitude: parseFloat(document.getElementById('astroLongitude').value),
        language: document.getElementById('astroLanguage').value,
    };
    
    try {
        const response = await reportsAPI.generateAstrologyReport(data);
        alert('Report generated successfully!');
        closeModal('astrologyModal');
        loadMyReports();
    } catch (error) {
        alert('Report generation failed: ' + error.message);
    }
});

// Load my reports
async function loadMyReports() {
    try {
        const response = await userAPI.getReports();
        const reportsList = document.getElementById('myReportsList');
        
        if (response.reports.length === 0) {
            reportsList.innerHTML = '<p class="empty-state">No reports generated yet</p>';
            return;
        }
        
        reportsList.innerHTML = response.reports.map(report => `
            <div class="report-item">
                <h4>${report.report_type.charAt(0).toUpperCase() + report.report_type.slice(1)} Report</h4>
                <p>Generated: ${new Date(report.generated_at).toLocaleDateString()}</p>
                <p>Language: ${report.language}</p>
                <p>Status: ${report.status}</p>
                ${report.status === 'completed' ? `
                    <button class="btn btn-secondary" onclick="reportsAPI.downloadReport(${report.id})">Download PDF</button>
                ` : ''}
            </div>
        `).join('');
    } catch (error) {
        console.error('Error loading reports:', error);
    }
}

// Load reports on page load
document.addEventListener('DOMContentLoaded', () => {
    loadMyReports();
});

// Export functions to window
window.showNumerologyForm = showNumerologyForm;
window.showAstrologyForm = showAstrologyForm;
window.showCombinedForm = showCombinedForm;
window.loadMyReports = loadMyReports;

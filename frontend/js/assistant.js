// Chat form handler
document.getElementById('assistantForm')?.addEventListener('submit', async (e) => {
    e.preventDefault();
    
    const query = document.getElementById('query').value;
    const language = 'en'; // Can be made dynamic based on user preference
    
    // Add user message to chat
    addMessage(query, 'user');
    
    // Clear input
    document.getElementById('query').value = '';
    
    try {
        const response = await assistantAPI.query(query, language);
        addMessage(response.response, 'assistant');
    } catch (error) {
        addMessage('Sorry, I encountered an error. Please try again.', 'assistant');
    }
});

// Add message to chat
function addMessage(text, type) {
    const chatHistory = document.getElementById('chatHistory');
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${type}-message`;
    messageDiv.innerHTML = `
        <div class="message-content">
            <p>${text}</p>
        </div>
    `;
    chatHistory.appendChild(messageDiv);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

// Suggested questions
document.querySelectorAll('.suggestion-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        document.getElementById('query').value = btn.textContent;
        document.getElementById('assistantForm').dispatchEvent(new Event('submit'));
    });
});

// Load conversation history
async function loadConversationHistory() {
    try {
        const response = await assistantAPI.getHistory(10);
        const chatHistory = document.getElementById('chatHistory');
        
        // Clear existing messages except the first (greeting)
        while (chatHistory.children.length > 1) {
            chatHistory.removeChild(chatHistory.lastChild);
        }
        
        // Add historical messages
        response.history.forEach(item => {
            addMessage(item.query, 'user');
            addMessage(item.response, 'assistant');
        });
    } catch (error) {
        console.error('Error loading conversation history:', error);
    }
}

// Load history on page load
document.addEventListener('DOMContentLoaded', () => {
    loadConversationHistory();
});

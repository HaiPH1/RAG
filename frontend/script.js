const API_BASE_URL = 'http://localhost:8001';

let sessionId = null;


const chatMessages = document.getElementById('chat-messages');
const userInput = document.getElementById('user-input');
const sendButton = document.getElementById('send-button');
const clearButton = document.getElementById('clear-button');
const loading = document.getElementById('loading');


sendButton.addEventListener('click', sendMessage);


userInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
        e.preventDefault();
        sendMessage();
    }
});


clearButton.addEventListener('click', clearChat);

async function sendMessage() {
    const message = userInput.value.trim();
    
    if (!message) return;
    
    
    userInput.disabled = true;
    sendButton.disabled = true;
    loading.style.display = 'flex';
    
    
    addMessage(message, 'user');
    userInput.value = '';
    
    try {
        
        const response = await fetch(`${API_BASE_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                message: message,
                session_id: sessionId,
                topk: 3
            })
        });
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const data = await response.json();
        
        
        sessionId = data.session_id;
        
        
        addMessage(data.response, 'bot', data.sources);
        
    } catch (error) {
        console.error('Error:', error);
        addMessage(
            'Xin lỗi, đã có lỗi xảy ra. Vui lòng thử lại sau.',
            'bot'
        );
    } finally {
        
        userInput.disabled = false;
        sendButton.disabled = false;
        loading.style.display = 'none';
        userInput.focus();
    }
}

function addMessage(content, role, sources = null) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `message ${role}-message`;
    
    const messageContent = document.createElement('div');
    messageContent.className = 'message-content';
    
    const paragraph = document.createElement('p');
    paragraph.textContent = content;
    messageContent.appendChild(paragraph);
    
    
    if (sources && sources.length > 0) {
        const sourcesDiv = document.createElement('div');
        sourcesDiv.className = 'sources';
        
        const sourcesTitle = document.createElement('div');
        sourcesTitle.className = 'sources-title';
        sourcesTitle.textContent = '📚 Nguồn tham khảo:';
        sourcesDiv.appendChild(sourcesTitle);
        
        sources.forEach((source, index) => {
            const sourceItem = document.createElement('div');
            sourceItem.className = 'source-item';
            const sourceName = source.source.split('/').pop() || 'Unknown';
            sourceItem.textContent = `${index + 1}. ${sourceName}`;
            sourceItem.title = source.content;
            sourcesDiv.appendChild(sourceItem);
        });
        
        messageContent.appendChild(sourcesDiv);
    }
    
    messageDiv.appendChild(messageContent);
    chatMessages.appendChild(messageDiv);
    
    
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

async function clearChat() {
    if (sessionId) {
        try {
            await fetch(`${API_BASE_URL}/chat/${sessionId}`, {
                method: 'DELETE'
            });
        } catch (error) {
            console.error('Error clearing session:', error);
        }
    }
    
    sessionId = null;
    chatMessages.innerHTML = `
        <div class="message bot-message">
            <div class="message-content">
                <p>Xin chào! Tôi là trợ lý AI. Bạn có thể hỏi tôi bất cứ điều gì và tôi sẽ tra cứu thông tin từ kho tri thức để trả lời bạn.</p>
            </div>
        </div>
    `;
}


async function checkHealth() {
    try {
        const response = await fetch(`${API_BASE_URL}/health`);
        if (!response.ok) {
            throw new Error('API không khả dụng');
        }
    } catch (error) {
        console.error('API health check failed:', error);
        addMessage(
            '⚠️ Không thể kết nối đến API. Vui lòng kiểm tra xem server đã chạy chưa.',
            'bot'
        );
    }
}


window.addEventListener('load', checkHealth);


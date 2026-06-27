// Task selection
let currentTask = 'generate';

const taskCards = document.querySelectorAll('.task-card');
const languageSelector = document.getElementById('languageSelector');
const userInput = document.getElementById('userInput');
const generateBtn = document.getElementById('generateBtn');
const outputSection = document.getElementById('outputSection');
const output = document.getElementById('output');
const copyBtn = document.getElementById('copyBtn');

// Task card click handlers
taskCards.forEach(card => {
    card.addEventListener('click', () => {
        taskCards.forEach(c => c.classList.remove('active'));
        card.classList.add('active');
        currentTask = card.dataset.task;
        
        // Show/hide language selector for code conversion
        if (currentTask === 'convert') {
            languageSelector.style.display = 'block';
        } else {
            languageSelector.style.display = 'none';
        }
    });
});

// Generate button click handler
generateBtn.addEventListener('click', async () => {
    const input = userInput.value.trim();
    
    if (!input) {
        alert('Please enter a prompt or code.');
        return;
    }
    
    // Show loading state
    generateBtn.classList.add('loading');
    generateBtn.disabled = true;
    outputSection.style.display = 'none';
    
    try {
        const requestData = {
            user_input: input,
            task_type: currentTask
        };
        
        // Add language parameters for code conversion
        if (currentTask === 'convert') {
            const sourceLang = document.getElementById('sourceLanguage').value.trim();
            const targetLang = document.getElementById('targetLanguage').value.trim();
            
            if (!sourceLang || !targetLang) {
                alert('Please specify both source and target languages for code conversion.');
                generateBtn.classList.remove('loading');
                generateBtn.disabled = false;
                return;
            }
            
            requestData.source_language = sourceLang;
            requestData.target_language = targetLang;
        }
        
        const response = await fetch('/api/generate', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(requestData)
        });
        
        const data = await response.json();
        
        if (response.ok) {
            output.textContent = data.response;
            outputSection.style.display = 'block';
        } else {
            output.textContent = `Error: ${data.error || 'Failed to generate response'}`;
            outputSection.style.display = 'block';
        }
    } catch (error) {
        output.textContent = `Error: ${error.message}`;
        outputSection.style.display = 'block';
    } finally {
        generateBtn.classList.remove('loading');
        generateBtn.disabled = false;
    }
});

// Copy button handler
copyBtn.addEventListener('click', async () => {
    try {
        await navigator.clipboard.writeText(output.textContent);
        const originalText = copyBtn.innerHTML;
        copyBtn.innerHTML = '<span class="copy-icon">✓</span> Copied!';
        copyBtn.style.background = 'var(--success)';
        copyBtn.style.borderColor = 'var(--success)';
        
        setTimeout(() => {
            copyBtn.innerHTML = originalText;
            copyBtn.style.background = '';
            copyBtn.style.borderColor = '';
        }, 2000);
    } catch (error) {
        console.error('Failed to copy:', error);
        alert('Failed to copy to clipboard');
    }
});

// Example card click handlers
const exampleCards = document.querySelectorAll('.example-card');
exampleCards.forEach(card => {
    card.addEventListener('click', () => {
        const code = card.querySelector('code').textContent;
        userInput.value = code;
        userInput.focus();
        
        // Auto-select appropriate task based on example
        const title = card.querySelector('h4').textContent.toLowerCase();
        taskCards.forEach(card => {
            const taskName = card.querySelector('.task-name').textContent.toLowerCase();
            if (taskName.includes(title.split(' ')[0])) {
                card.click();
            }
        });
    });
});

// Keyboard shortcut: Ctrl+Enter to generate
userInput.addEventListener('keydown', (e) => {
    if (e.ctrlKey && e.key === 'Enter') {
        generateBtn.click();
    }
});

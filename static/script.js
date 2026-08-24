document.addEventListener('DOMContentLoaded', () => {
    const btnReset = document.getElementById('btn-reset');
    const btnStep = document.getElementById('btn-step');
    const actionLog = document.getElementById('action-log');
    const questText = document.getElementById('quest-text');
    const roomText = document.getElementById('room-text');

    let gameActive = false;

    function addLogEntry(text, type = 'log-entry') {
        const p = document.createElement('p');
        p.className = type;
        p.textContent = text;
        actionLog.appendChild(p);
        actionLog.scrollTop = actionLog.scrollHeight;
    }

    async function startResetGame() {
        try {
            const response = await fetch('/api/reset', { method: 'POST' });
            const data = await response.json();
            
            actionLog.innerHTML = '';
            addLogEntry(data.message, 'system-msg');
            
            questText.textContent = data.quest;
            roomText.textContent = data.room;
            
            gameActive = !data.terminal;
            btnStep.disabled = !gameActive;
        } catch (error) {
            console.error('Error starting game:', error);
            addLogEntry('Error connecting to server.', 'system-msg');
        }
    }

    async function stepGame() {
        if (!gameActive) return;
        
        btnStep.disabled = true;
        
        try {
            const response = await fetch('/api/step', { method: 'POST' });
            const data = await response.json();
            
            if (data.action) {
                addLogEntry(`Agent action: [${data.action}] -> Reward: ${data.reward}`);
            }
            
            questText.textContent = data.quest;
            roomText.textContent = data.room;
            
            if (data.terminal) {
                gameActive = false;
                addLogEntry('Quest Complete! Terminal state reached.', 'log-success');
            } else {
                btnStep.disabled = false;
            }
            
        } catch (error) {
            console.error('Error stepping game:', error);
            addLogEntry('Error communicating with agent.', 'system-msg');
            btnStep.disabled = false;
        }
    }

    btnReset.addEventListener('click', startResetGame);
    btnStep.addEventListener('click', stepGame);
});

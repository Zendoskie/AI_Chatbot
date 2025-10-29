/* DonAI client-side interactions: message sending, animations, theme */

const chat = () => document.getElementById('chat');
const input = () => document.getElementById('msg');
const sendBtn = () => document.getElementById('send');
const typing = () => document.getElementById('typing');

function appendMessage(text, role) {
  const row = document.createElement('div');
  row.className = 'msg ' + (role === 'user' ? 'msg--user' : 'msg--bot') + ' fade-in';

  const avatar = document.createElement('div');
  avatar.className = 'avatar';
  avatar.textContent = role === 'user' ? '🧑' : '🤖';

  const bubble = document.createElement('div');
  bubble.className = 'bubble';
  bubble.textContent = text;

  if (role === 'user') {
    row.appendChild(bubble);
    row.appendChild(avatar);
  } else {
    row.appendChild(avatar);
    row.appendChild(bubble);
  }

  chat().appendChild(row);
  requestAnimationFrame(() => {
    chat().scrollTop = chat().scrollHeight;
  });
}

function setSending(isSending) {
  sendBtn().disabled = isSending;
  typing().classList.toggle('hidden', !isSending);
}

async function sendMessage(e) {
  e.preventDefault();
  const text = input().value.trim();
  if (!text) return false;
  appendMessage(text, 'user');
  input().value = '';
  setSending(true);
  try {
    const res = await fetch('/api/chat/', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ message: text }),
    });
    const data = await res.json();
    appendMessage(data.reply || data.error || 'Error', 'bot');
  } catch (err) {
    appendMessage('Network error', 'bot');
  } finally {
    setSending(false);
  }
  return false;
}

// Send on Enter, Shift+Enter for newline (input is single line so we just prevent default)
document.addEventListener('DOMContentLoaded', () => {
  input().addEventListener('keydown', (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendBtn().click();
    }
  });

  // Theme toggle
  const themeToggle = document.getElementById('themeToggle');
  themeToggle?.addEventListener('click', () => {
    document.body.classList.toggle('light');
  });
});





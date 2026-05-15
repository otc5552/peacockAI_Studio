# PeacockAI Studio - Quick Start Guide

## Prerequisites

- Python 3.8+
- Node.js 16+
- Rust 1.70+ (for desktop)
- Ollama (optional, for local LLM)

## Installation

### 1. Backend Setup

```bash
# Install Python dependencies
pip install -r requirements.txt

# Check if everything is installed
python check_runtime.py
```

### 2. Frontend Setup

```bash
cd frontend
npm install
```

### 3. Tauri Desktop (Optional)

```bash
# Install Tauri
npm install -g @tauri-apps/cli

# Build desktop app
cd src-tauri
cargo tauri dev    # Development
cargo tauri build  # Production
```

## Running

### Option 1: Manual Backend + Frontend Dev

```bash
# Terminal 1: Backend
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000

# Terminal 2: Frontend
cd frontend && npm run dev

# Browser: http://localhost:5173
```

### Option 2: Desktop App (Tauri)

```bash
cd src-tauri
cargo tauri dev
# Opens desktop window with built-in backend + frontend
```

### Option 3: Production Build

```bash
# Build backend (no action needed)
# Build frontend
cd frontend && npm run build

# Build desktop
cd src-tauri && cargo tauri build
# Creates Windows EXE in src-tauri/target/release/bundle/nsis/
```

## Configuration

### Backend Settings

**Location**: `.peacock_studio/settings.json`

```json
{
  "use_ollama": true,
  "ollama_host": "http://127.0.0.1:11434",
  "use_openrouter": false,
  "openrouter_api_key": "",
  "default_ollama_model": "llama3.2:latest",
  "default_openrouter_model": "openai/gpt-4o-mini",
  "preferred_provider": "auto"
}
```

### Environment Variables

**File**: `.env`

```bash
OPENROUTER_API_KEY=your_key_here
```

## Testing

### Run All Tests

```bash
# Phase 1: Runtime verification
python check_runtime.py
python test_runtime_verification.py

# Phase 2: Streaming stability
python test_streaming_stability.py
```

### Manual Testing

1. **Small message**: "Hello, how are you?"
2. **Large message**: "Write a detailed explanation of quantum computing"
3. **Code request**: "Show me a Python function to sort a list"
4. **Provider switching**: Change in Settings modal
5. **Disconnect test**: Kill backend, reconnect should happen automatically

## Debugging

### Enable Verbose Logging

```bash
# Backend
LOGLEVEL=DEBUG python -m uvicorn backend.app:app

# Frontend (browser console)
chatService.on('message', d => console.log('Message:', d))
chatService.on('error', d => console.error('Error:', d))
```

### WebSocket Testing

```javascript
// In browser console
const ws = new WebSocket('ws://127.0.0.1:8000/ws/studio/chat')
ws.onmessage = (e) => console.log('Server:', JSON.parse(e.data))
ws.send(JSON.stringify({ op: 'ping' }))
```

### Check Backend Health

```bash
curl http://127.0.0.1:8000/health
curl http://127.0.0.1:8000/api/studio/status
```

## Troubleshooting

### Backend won't start

```bash
# Check if port 8000 is in use
lsof -i :8000

# Check Python installation
python --version
pip list | grep fastapi
```

### Frontend won't connect

```bash
# Check backend is running
curl http://127.0.0.1:8000/health

# Check WebSocket in browser console
ws://127.0.0.1:8000/ws/studio/chat

# Check browser console for errors
```

### Ollama not found

```bash
# Install Ollama: https://ollama.ai
# Pull a model
ollama pull llama3.2:latest

# Check if running
curl http://127.0.0.1:11434/api/tags
```

## Common Tasks

### Add OpenRouter Provider

1. Get API key: https://openrouter.ai
2. Settings modal → OpenRouter API Key
3. Enable "Use OpenRouter"
4. Select model from dropdown
5. Send message

### Export Chat History

```javascript
// In browser console
const sessionStorage = getSessionStorage()
const sessions = await sessionStorage.getAllSessions()
await sessionStorage.exportSession(sessions[0].id)
// Downloads JSON file
```

### Clear All Sessions

```javascript
// In browser console
const sessionStorage = getSessionStorage()
await sessionStorage.clearOldSessions()
// Or in IndexedDB DevTools
```

### Monitor Memory

```javascript
// In browser console
const tracker = getMemoryTracker()
console.log(tracker.report())
```

## Development

### Add New Service

```javascript
// frontend/src/services/myService.js
export default {
  async doSomething() {
    return apiClient.post('/api/my-endpoint', {})
  }
}
```

### Add New Hook

```javascript
// frontend/src/hooks/useMyHook.js
import { useState, useEffect } from 'react'

export function useMyHook() {
  const [state, setState] = useState()
  
  useEffect(() => {
    // Logic here
  }, [])
  
  return state
}
```

### Add New Component

```jsx
// frontend/src/components/MyComponent.jsx
export default function MyComponent(props) {
  return (
    <div>
      {/* Component content */}
    </div>
  )
}
```

## Performance Tips

1. **Keep messages short** - Long messages slow down streaming
2. **Use code blocks** - Markdown detection improves rendering
3. **Monitor memory** - Check `getMemoryTracker().report()`
4. **Clear old sessions** - Archive before they reach limit
5. **Restart periodically** - Clears memory leaks if any

## API Reference

### WebSocket (`/ws/studio/chat`)

**Send**:
```json
{
  "op": "chat",
  "content": "User message",
  "history": [{"role": "user", "content": "..."}],
  "messageId": "msg_123"
}
```

**Receive**:
```json
{
  "channel": "studio",
  "type": "chunk|status|error",
  "payload": {"text": "...", "typing": true}
}
```

### REST Endpoints

```bash
# Health check
GET /health

# Settings
GET /api/studio/settings
PUT /api/studio/settings

# Status
GET /api/studio/status

# Test providers
POST /api/studio/test/ollama
POST /api/studio/test/openrouter

# Reload
POST /api/studio/reload
```

## Security Notes

- ⚠️ Never commit `.env` with secrets
- ⚠️ `openrouter_api_key` is masked in UI
- ⚠️ Local-only by default (IndexedDB)
- ⚠️ No authentication (add in Phase 5+)
- ⚠️ Tools execution (Phase 4) needs sandboxing

## Links

- **Ollama**: https://ollama.ai
- **OpenRouter**: https://openrouter.ai
- **FastAPI Docs**: http://127.0.0.1:8000/docs
- **Tauri**: https://tauri.app

## Support

1. Check logs: `python check_runtime.py`
2. Run tests: `python test_runtime_verification.py`
3. Check console: Browser DevTools
4. Review docs: `PHASES_1-3_SUMMARY.md`

---

**Ready to chat! 🦚**

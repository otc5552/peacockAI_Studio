# Production Deployment Checklist

## Pre-Deployment Verification

### ✅ Phase 1-3 Verification
- [ ] Run `python check_runtime.py` → All green
- [ ] Run `python test_runtime_verification.py` → All pass
- [ ] Run `python test_streaming_stability.py` → All pass
- [ ] All documented in `MASTER_REPORT.md`

### ✅ Backend Checks
- [ ] `python -m uvicorn backend.app:app` starts cleanly
- [ ] `curl http://127.0.0.1:8000/health` returns 200
- [ ] `curl http://127.0.0.1:8000/api/studio/status` returns correct JSON
- [ ] WebSocket at `ws://127.0.0.1:8000/ws/studio/chat` connects
- [ ] Ollama reachable: `curl http://127.0.0.1:11434/api/tags`

### ✅ Frontend Checks
- [ ] `cd frontend && npm install` succeeds
- [ ] `npm run dev` starts on http://localhost:5173
- [ ] Chat connects to backend WebSocket
- [ ] Messages send/receive correctly
- [ ] Markdown renders properly
- [ ] Settings save/load works

### ✅ Tauri Desktop Checks
- [ ] `cargo tauri dev` builds and runs
- [ ] Backend auto-spawns
- [ ] Frontend loads in window
- [ ] Chat works end-to-end
- [ ] Settings persist to `.peacock_studio/settings.json`

---

## Security Pre-Flight

### ✅ Credentials
- [ ] No API keys in source code
- [ ] `.env` not committed to git
- [ ] `.gitignore` includes `.env`
- [ ] `openrouter_api_key` masked in UI logs

### ✅ Data Protection
- [ ] Settings file has `mode 0600` (Unix)
- [ ] No plain-text passwords anywhere
- [ ] IndexedDB isolated to origin
- [ ] No sensitive data in logs

### ✅ Dependencies
- [ ] All packages from official sources
- [ ] No deprecated packages
- [ ] No known CVEs
- [ ] requirements.txt is minimal

---

## Performance Pre-Flight

### ✅ Resource Usage
- [ ] Backend memory: < 100 MB
- [ ] Frontend memory: < 200 MB
- [ ] Chat history: < 5 MB per 1000 messages
- [ ] Startup time: < 5 seconds total

### ✅ Responsiveness
- [ ] Chat message send: < 100ms
- [ ] Streaming latency: < 500ms first chunk
- [ ] Settings save: < 1s
- [ ] Session restore: < 2s

---

## Documentation Pre-Flight

### ✅ User Docs
- [ ] QUICK_START.md complete and accurate
- [ ] Troubleshooting section present
- [ ] Configuration documented
- [ ] Examples working

### ✅ Developer Docs
- [ ] Architecture documented
- [ ] API reference complete
- [ ] Code comments present
- [ ] Integration points clear

### ✅ Phase Reports
- [ ] PHASE1_COMPLETION.md accurate
- [ ] PHASE2_COMPLETION.md accurate
- [ ] PHASE3_COMPLETION.md accurate
- [ ] PHASES_1-3_SUMMARY.md complete

---

## Release Artifacts

### ✅ Windows Build
```bash
cd src-tauri && cargo tauri build
# Check outputs:
# - src-tauri/target/release/bundle/nsis/PeacockAI\ Studio_*.exe
# - Includes installer
# - Includes auto-updater (if enabled)
```

### ✅ Source Archive
```bash
# Create release tarball
tar czf peacock_studio_v0.1.0.tar.gz \
  --exclude=node_modules \
  --exclude=target \
  --exclude=.git \
  .
```

### ✅ Documentation Package
```bash
# Gather all docs
cp MASTER_REPORT.md release/
cp QUICK_START.md release/
cp PHASES_1-3_SUMMARY.md release/
cp *.md release/
```

---

## Testing Checklist

### ✅ Functional Tests
- [ ] Start chat → sends message
- [ ] Receive response → displays correctly
- [ ] Streaming → smooth display
- [ ] Markdown → renders code blocks
- [ ] Settings → save/load works
- [ ] Switch provider → Ollama ↔ OpenRouter
- [ ] History → loads after restart
- [ ] Export → downloads JSON
- [ ] Import → restores session

### ✅ Edge Cases
- [ ] Disconnect → auto-reconnect
- [ ] Invalid JSON → error message
- [ ] Empty message → validation error
- [ ] Large message → streams properly
- [ ] Rapid messages → ordered correctly
- [ ] Session limit (50) → cleanup automatic
- [ ] Old messages (30+ days) → cleanup automatic

### ✅ Error Scenarios
- [ ] Ollama down → fallback to OpenRouter
- [ ] OpenRouter key invalid → use Ollama
- [ ] Both down → friendly error message
- [ ] Network timeout → reconnect after delay
- [ ] WebSocket disconnect → auto-reconnect

---

## Final Sign-Off

### ✅ Code Quality
- [ ] No console errors
- [ ] No memory leaks
- [ ] No broken links in docs
- [ ] No typos in critical text

### ✅ Performance
- [ ] Startup time acceptable
- [ ] Chat responsive
- [ ] No UI freezing
- [ ] Memory stable

### ✅ Security
- [ ] No credentials exposed
- [ ] No XSS vulnerabilities
- [ ] No unsafe data access
- [ ] Local-first by design

### ✅ Completeness
- [ ] All Phase 1-3 features working
- [ ] All tests passing
- [ ] Documentation complete
- [ ] Ready for user deployment

---

## Deployment Steps

### Step 1: Backend Deployment
```bash
# Install on target system
python -m pip install -r requirements.txt

# Verify
python check_runtime.py
```

### Step 2: Frontend Build
```bash
cd frontend
npm install
npm run build
# Output: dist/
```

### Step 3: Desktop Build
```bash
cd src-tauri
cargo tauri build
# Output: target/release/bundle/nsis/
```

### Step 4: Distribution
```bash
# Create release folder
mkdir peacock_ai_v0.1.0
cp src-tauri/target/release/bundle/nsis/*.exe .
cp QUICK_START.md .
cp LICENSE .
# Create installer/archive
```

### Step 5: Verification on Target System
```bash
# Run tests
python check_runtime.py

# Start backend
python -m uvicorn backend.app:app --host 127.0.0.1 --port 8000

# Start app
./PeacockAI\ Studio_v0.1.0.exe

# Test chat
- Send: "Hello"
- Expect: Response within 10 seconds
- Verify: Settings can be accessed
```

---

## Post-Deployment

### ✅ User Communication
- [ ] Release notes published
- [ ] Quick start guide available
- [ ] Support contact provided
- [ ] Known issues documented

### ✅ Monitoring
- [ ] Error logs collected
- [ ] User feedback tracked
- [ ] Performance metrics recorded
- [ ] Issues prioritized

### ✅ Next Phase Planning
- [ ] Phase 4 requirements reviewed
- [ ] Tools API design ready
- [ ] Permission system planned
- [ ] Schedule committed

---

## Rollback Plan

If critical issues discovered:

### ✅ Quick Rollback
```bash
# Revert to previous version
rm -rf ~/.peacock_studio/  # Optional: clear local data
# Reinstall previous build
```

### ✅ Communication
- [ ] Announce delay/issues
- [ ] Provide workarounds
- [ ] Set new timeline
- [ ] Gather feedback

---

## Success Criteria

| Criterion | Target | Status |
|-----------|--------|--------|
| Tests pass | 100% | ? |
| No blocker bugs | 0 | ? |
| Documentation complete | Yes | ? |
| Performance acceptable | Yes | ? |
| Security review passed | Yes | ? |
| Ready for user deployment | Yes | ? |

---

## Sign-Off

**Pre-Deployment Review**:
- [ ] All checks completed
- [ ] No blockers identified
- [ ] Ready for production
- [ ] Date: _____________

**Post-Deployment Verification**:
- [ ] Installation successful
- [ ] Core features working
- [ ] No critical issues
- [ ] Date: _____________

---

**Ready for Phase 4: Tools Runtime Integration**

See `MASTER_REPORT.md` for overall progress.

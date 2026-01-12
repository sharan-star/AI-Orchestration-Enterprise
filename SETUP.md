# Quick Setup Guide

## Prerequisites Check

Before starting, ensure you have:
- ✅ Node.js (v14+) installed
- ✅ Python (3.8+) installed
- ✅ npm or yarn installed
- ✅ pip installed

## Quick Start (3 Steps)

### Step 1: Install Python Dependencies

```bash
# From project root
pip install -r requirements.txt

# OR from ai_engine directory
cd ai_engine
pip install -r ../requirements.txt
```

### Step 2: Install Node.js Dependencies

```bash
cd ../backend
npm install
```

```bash
cd ../frontend
npm install
```

### Step 3: Start All Services

**Terminal 1 - Python AI Engine:**
```bash
cd ai_engine
python api_server.py
```
✅ Should start on http://localhost:8000

**Note:** Make sure you're in the `ai_engine` directory when running `api_server.py` to ensure proper imports.

**Terminal 2 - Node.js Backend:**
```bash
cd backend
npm start
```
✅ Should start on http://localhost:3000

**Terminal 3 - React Frontend:**
```bash
cd frontend
npm run dev
```
✅ Should start on http://localhost:5173

## Verify Installation

1. Open http://localhost:5173 in your browser
2. Click "Admin Dashboard"
3. You should see the dashboard with statistics

## Troubleshooting

### Port Already in Use

**Python AI Engine (Port 8000):**
```bash
# Option 1: Kill the process using port 8000
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Option 2: Use a different port
set PORT=8001
python api_server.py
```

**Node.js Backend (Port 3000):**
```bash
set PORT=3001
npm start
```

**React Frontend (Port 5173):**
- Edit `vite.config.js` and change the port number

### Module Not Found Errors
- Ensure you're in the correct directory
- Reinstall dependencies: `npm install` or `pip install -r requirements.txt`

### Python Import Errors
- Ensure you're running from `ai_engine` directory
- Check that all Python files are in place

## Next Steps

See README.md for detailed documentation and usage examples.


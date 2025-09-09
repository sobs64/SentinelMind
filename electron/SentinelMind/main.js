const { app, BrowserWindow, ipcMain } = require('electron');
const path = require('path');
const { spawn } = require('child_process');

let backendProcess;
let mainWindow;

function createWindow() {
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    autoHideMenuBar: true, 
    webPreferences: {
      nodeIntegration: true,
      contextIsolation: false
    }
  });

  // Load dashboard by default
  mainWindow.loadFile(path.join(__dirname, 'index.html'));
}

app.whenReady().then(() => {
  // 🚀 Start FastAPI backend on 0.0.0.0:5500 (portable across LAN/Wi-Fi)
  backendProcess = spawn(
    'uvicorn',
    ['app:app', '--reload', '--host', '0.0.0.0', '--port', '5500'],
    {
      cwd: path.join(__dirname, '../backend'),
      shell: true,
      detached: false
    }
  );

  backendProcess.stdout.on('data', (data) => {
    console.log(`[Backend]: ${data.toString()}`);
  });

  backendProcess.stderr.on('data', (data) => {
    console.error(`[Backend Error]: ${data.toString()}`);
  });

  // Wait 2s to ensure backend starts (simple + reliable)
  setTimeout(() => {
    createWindow();
  }, 2000);
});

// --- Handle navigation requests from renderer ---
ipcMain.on('open-forensicmind', () => {
  if (mainWindow) {
    mainWindow.loadFile(path.join(__dirname, '../frontend/forensicmind/index.html'));
  }
});

ipcMain.on('open-sentinelvision', () => {
  if (mainWindow) {
    mainWindow.loadFile(path.join(__dirname, '../frontend/sentinelvision/index.html'));
  }
});

ipcMain.on('go-back-dashboard', () => {
  if (mainWindow) {
    mainWindow.loadFile(path.join(__dirname, 'index.html'));
  }
});

// macOS re-activation
app.on('activate', () => {
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});

// Quit when all windows are closed
app.on('window-all-closed', () => {
  if (process.platform !== 'darwin') {
    if (backendProcess) {
      try {
        backendProcess.kill('SIGTERM');
      } catch (e) {
        console.error('Error killing backend:', e);
      }
    }
    app.quit();
  }
});

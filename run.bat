@echo off
echo ==============================================================
echo =   AI-Powered Predictive Maintenance for IoT Devices        =
echo ==============================================================

echo [1/3] Checking if models need to be trained...
if not exist "predictive_maintenance_model.pkl" (
    echo Model not found! Training the model now...
    python train_model.py
) else (
    echo Model found. Skipping training.
)

echo.
echo [2/3] Starting AI Predictive Maintenance API Server...
start "AI Server (Flask)" cmd /k "title AI API Server (Flask) & python app.py"

echo Waiting for the Flask server to initialize...
timeout /t 5 /nobreak > nul

echo.
echo [3/3] Starting Virtual Sensor Simulation...
start "Sensor Simulation" cmd /k "title IoT Sensor Simulation & python sensor_simulation.py"

echo.
echo Both terminal windows have been launched successfully!
echo You can view the real-time AI predictions in the simulation window.
echo Close both command prompt windows when you are done.
pause

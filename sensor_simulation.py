import time
import requests
import random

# Variables to simulate state
motor_running = True

# **1️⃣ Function to Simulate Sensor Data**
# Since this is a virtual simulation without actual hardware, we generate realistic random values.
def get_sensor_data(motor_state):
    if motor_state:
        # Normal running conditions
        temperature = round(random.uniform(30.0, 40.0), 1)  # Normal temp: 30-40C
        humidity = round(random.uniform(40.0, 60.0), 1)
        vibration = round(random.uniform(0.1, 1.0), 2)  # Low vibration
        current = round(random.uniform(400, 600))  # mA
        
        # Introduce a random failure chance (10%)
        if random.random() < 0.1:
            print("[!] Simulating anomaly in sensor data...")
            temperature = round(random.uniform(45.0, 60.0), 1)
            vibration = round(random.uniform(3.5, 6.0), 2)
            current = round(random.uniform(800, 1000))
    else:
        # Motor is OFF
        temperature = 25.0
        humidity = 50.0
        vibration = 0.0
        current = 0

    return temperature, humidity, vibration, current

# **2️⃣ Function to Send Data to AI Model for Prediction**
def send_data_to_ai(temperature, vibration, current):
    # Send data to Flask AI API
    api_url = "http://127.0.0.1:5000/predict"
    payload = {"temperature": temperature, "vibration": vibration, "current": current}
    
    try:
        response = requests.post(api_url, json=payload, timeout=3)
        if response.status_code == 200:
            prediction = response.json().get("Prediction", "Unknown")
            print(f"[?] AI Prediction: {prediction}")
            return prediction
        else:
            print("[!] Failed to get prediction from AI model.")
            print(f"Status Code: {response.status_code}")
            try:
                print(f"Response: {response.json()}")
            except:
                print(f"Response: {response.text}")
    except requests.exceptions.ConnectionError:
        print("[!] Connection Error: Is the Flask server (app.py) running?")
    except requests.exceptions.Timeout:
         print("[!] Timeout Error: Flask server took too long to respond.")
    except Exception as e:
        print(f"[!] Error communicating with AI Model API: {e}")
    return None

# **3️⃣ Function to Control Motor Based on AI Prediction**
def control_motor(prediction):
    global motor_running
    if prediction and "failure predicted" in prediction.lower():
        if motor_running:
            print("[!] Motor OFF - Machine failure detected!")
            motor_running = False
    else:
        if not motor_running:
            print("[OK] Motor Restarting / Running Normally")
            motor_running = True

# **4️⃣ Main Loop: Continuously Read, Predict & Act**
try:
    print("[>] Starting Virtual IoT Sensor Simulation...")
    while True:
        # Read simulated sensor data
        temperature, humidity, vibration, current = get_sensor_data(motor_running)
        print(f"[*] Sensor Data: Temp={temperature}C, Vibration={vibration}, Current={current} mA")

        if motor_running:
            # Send sensor data to AI model
            prediction = send_data_to_ai(temperature, vibration, current)

            # Control the simulated motor
            control_motor(prediction)
        else:
            print("[-] Motor is currently halted. Waiting for manual inspection...")
            time.sleep(5)
            # Simulating an inspection/fix after 2 cycles
            print("[+] Machine fixed, restarting...")
            motor_running = True

        # Wait before next reading
        time.sleep(3)

except KeyboardInterrupt:
    print("[x] Stopping System")

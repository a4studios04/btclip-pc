import serial
import time
import pyperclip # The new clipboard superpower

def start_bluetooth_server():
    com_port = 'COM3' # Keep this as COM3 since it worked!
    baud_rate = 9600
    
    print("=== BTClip PC Server (Clipboard Sync Active) ===")
    print(f"Listening on {com_port}...")
    
    try:
        ser = serial.Serial(com_port, baud_rate, timeout=1)
        last_pc_clipboard = pyperclip.paste()

        while True:
            # 1. RECEIVE: From Phone -> PC Clipboard
            if ser.in_waiting > 0:
                data = ser.readline().decode('utf-8', errors='ignore').strip()
                if data:
                    print(f"\n[+] Received from Phone: {data}")
                    pyperclip.copy(data)
                    print("    (Text copied to Windows Clipboard!)")
                    last_pc_clipboard = data # Sync internal state

            # 2. SEND: From PC Clipboard -> Phone (Bonus!)
            current_pc_clipboard = pyperclip.paste()
            if current_pc_clipboard != last_pc_clipboard:
                print(f"\n[!] New text copied on PC: {current_pc_clipboard[:20]}...")
                ser.write(f"{current_pc_clipboard}\n".encode('utf-8'))
                last_pc_clipboard = current_pc_clipboard

            time.sleep(0.5)
            
    except Exception as e:
        print(f"\n[-] Error: {e}")

if __name__ == "__main__":
    start_bluetooth_server()
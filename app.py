import json
import pywhatkit as pwk
import time
import os

JSON_FILE = "greetings.json"
WAIT_TIME = 15             
CLOSE_TIME = 3              

def send_eid_greetings():
    if not os.path.exists(JSON_FILE):
        print(f"Error: {JSON_FILE} not found. Please create it first.")
        return

    with open(JSON_FILE, "r", encoding="utf-8") as f:
        contacts = json.load(f)

    total = len(contacts)
    print(f"Loaded {total} messages. Starting automation...")

    for index, entry in enumerate(contacts):
        number = entry["number"].replace(" ", "").replace("-", "")
        message = entry["message"]
        
        print(f"[{index + 1}/{total}] Sending to {number}...")

        try:
            pwk.sendwhatmsg_instantly(
                phone_no=number,
                message=message,
                wait_time=WAIT_TIME,
                tab_close=True,
                close_time=CLOSE_TIME
            )
            print(f"✅ Success.")
            
            if index < total - 1:
                time.sleep(2) 

        except Exception as e:
            print(f"❌ Failed to send to {number}: {e}")

    print("\nAll messages processed! Eid Mubarak!")

if __name__ == "__main__":
    send_eid_greetings()
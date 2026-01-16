import time 

LOG_FILE = "alarm_log"
SECRET_KEYWORDS = { "red", "help", "urgent" }
REPEAT_THRESHOLD = 2
SPEED_THRESHOLD = 1.5

last_message = "" 
last_time = time.time() 
suspicion_score = 0

def write_log(reason):
    with open(LOG_FILE, "a",
              encoding="utf-8") as f:
        f.write(f"ALARM TRIGGERED: {reason} at {time.ctime()}\n")
        print("silent alarm activated")
        print("type normally.")

while True:
    message = input ("> ")
    current_time = time.time()

    if message.lower() == "quit":
        break   

    for keyword in SECRET_KEYWORDS:
        if keyword in message.lower():
            suspicion_score += 2
            write_log("repeated message detected")


            if current_time - last_time < SPEED_THRESHOLD:
                suspicion_score += 1
                write_log("TYPING TOO FAST")

            if suspicion_score >= REPEAT_THRESHOLD:
                write_log("‼️ suspicion threshold reached")
                suspicion_score = 0

                last_message = message
                last_time = current_time

                print("...")

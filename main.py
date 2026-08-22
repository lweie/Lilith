import core.identity as identity
import core.state as state
import time 
from datetime import datetime
from threading import Thread

def temporary_emotion_timer():
    while True:
        temporary = state.get_emotion()["temporary"]
        current_time = datetime.now()

        if temporary["start_time"] is None:
            time.sleep(1)
            continue
        start_time = datetime.strptime(temporary["start_time"],"%Y-%m-%d %H:%M:%S")
        
        if (current_time - start_time).seconds >= temporary["duration"]:
            state.clear_temporary_mood()
            
        time.sleep(1)
    
    
def main():
    
    
    temporary_time_thread = Thread(target = temporary_emotion_timer,daemon = True)
    
    temporary_time_thread.start()
    
    identity_load = identity.load_identity()
    print(f"{identity_load["name_en"]} is always here")
    
if __name__ == "__main__":
    main()
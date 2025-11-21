from queue import Queue
import time
import random

queue = Queue()

request_id = 0


def generate_request():
    global request_id
    request_id += 1
    request = f"Request {request_id}"
    queue.put(request)  


def process_request():
    if not queue.empty():
        request = queue.get()  
        time.sleep(1)          # імітація обробки
    else:
        print("Queue is empty, no requests to process.")


def main():
    try:
        while True:
            if random.random() < 0.6:
                generate_request()      
            process_request()       
            time.sleep(1.5)         # Невелика затримка між циклами
    except KeyboardInterrupt:
        print("Program stopped.")


if __name__ == "__main__":
    main()

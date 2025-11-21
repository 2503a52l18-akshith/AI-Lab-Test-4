import time
import random

def call_api():
    # Simulated API response (429 = quota exceeded)
    response_code = random.choice([200, 429])  # 429 occurs randomly
    return response_code

def call_with_retry():
    retries = 3
    for attempt in range(1, retries + 1):
        status = call_api()

        if status == 200:
            return "API call successful!"

        elif status == 429:
            print(f"Quota exceeded. Retrying... (Attempt {attempt})")
            time.sleep(2)  # Wait before retrying

    return "Failed: API quota exceeded after multiple retries."

print(call_with_retry())

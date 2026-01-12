import requests
import time

def test_generation():
    url = 'http://127.0.0.1:5000/generate'
    payload = {
        'type': 'pyramid',
        'size': 5,
        'symbol': '*'
    }
    
    try:
        response = requests.post(url, json=payload, timeout=5)
        response.raise_for_status()
        data = response.json()
        
        print("Status Code:", response.status_code)
        if 'pattern' in data:
            print("Pattern Received:")
            print('\n'.join(data['pattern']))
            return True
        else:
            print("Error in response:", data)
            return False
            
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return False

if __name__ == "__main__":
    # Give the server a moment to be completely ready if this is run immediately after start
    print("Testing pattern generation...")
    success = test_generation()
    if success:
        print("TEST PASSED")
    else:
        print("TEST FAILED")

import requests

def fetch_token():
    print("Fetching token...")
    try:
        response = requests.post("http://10.3.10.104:3000/api/token", timeout=5)
        response.raise_for_status()
        print(f"status code: {response.status_code}")
        return response.json().get("token")
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred fetching token: {e}")
        return None
    except:
        print("an unexpected error occurred fetching token")

def verify_token(token):
    print("Verifying token...")
    headers = {"Authorization": f"Bearer {token}"}
    try:
        response = requests.post("http://10.3.10.104:3000/api/verify", headers=headers, timeout=5)
        response.raise_for_status()
        print(f"status code: {response.status_code}")
        token_secret = {"token": response.json().get("token"), "secret": response.json().get("secret")}
    
        return token_secret
    except requests.exceptions.RequestException as e:
        print(f"An error occurred verifying token: {e}")
        return None
    except:
        print("an unexpected error occurred verifying token")

def fetch_flag(token_secret):
    print("Fetching flag...")
    headers = {"Authorization": f"Bearer {token_secret['token']}"}
    body = {"secret": token_secret['secret']}
    try:
        response = requests.post("http://10.3.10.104:3000/api/flag", headers=headers, json=body, timeout=5)
        response.raise_for_status()
        print(f"status code: {response.status_code}")
        return response.json().get("flag")
    
    except requests.exceptions.RequestException as e:
        print(f"An error occurred fetching flag: {e}")
        return None
    except:
        print("an unexpected error occurred fetching flag")

if __name__ == "__main__":

    flag = fetch_flag(verify_token(fetch_token()))    

    print(f"Flag fetched successfully: {flag}")
    
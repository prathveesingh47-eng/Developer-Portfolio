import requests
import json

url = "https://jsonplaceholder.typicode.com/posts/1"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    with open("api_response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("API Request Successful!")
    print(json.dumps(data, indent=4))

except requests.exceptions.RequestException as error:
    print("API Request Failed:", error)

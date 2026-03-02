import requests

url = "http://127.0.0.1:5000/register"
data = {
    "username": "admin",
    "password": "admin123",
    "role": "admin"
}

response = requests.post(url, json=data)

# Debugging: Print the raw response
print("Response Status Code:", response.status_code)
print("Response Text:", response.text)  # Print response content

try:
    print(response.json())  # Should return "User registered successfully"
except requests.exceptions.JSONDecodeError:
    print("Failed to decode JSON response. The server might not be running or returned an invalid response.")

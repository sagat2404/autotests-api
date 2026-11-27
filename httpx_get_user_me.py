import httpx

login_payload = {
    "email": "user@example.com",
    "password": "string"
}

login_response = httpx.post('http://localhost:8000/api/v1/authentication/login', json=login_payload)
login_response_data = login_response.json()

user_access_token = login_response_data['token']['accessToken']

headers = {'Authorization': f'Bearer {user_access_token}'}

get_user_info = httpx.get('http://localhost:8000/api/v1/users/me', headers=headers)

print("Status code: ", get_user_info.status_code)
print("User info: ", get_user_info.json())

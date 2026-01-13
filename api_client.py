import requests
from config import BASE_URL, API_TOKEN

HEADERS = {
    "api_token": "1v9fUFV3l+4XZ+laMwCP8ha0HCRawfN6qQWGhVZ+rKP9ohdUBgez1Y/2cOI2Kq88P4g/eOxl1oGcZ/NG4jpERh8GGE7lHJiR1Olm0npUg0guxfPBpffculxO0yUrgdy85EX/ugGDXYEuo+voLyoraQ==",
    "User-Id": "9bc90a13-4c7a-45e6-b51d-839bc3a5a209",
    "Content-Type": "application/json"
}


def get_all_folders():
    url = BASE_URL + "/Drive/Folders"
    print("REQUEST:", url)

    response = requests.get(url, headers=HEADERS)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)
    return response


def create_folder(folder_name):
    url = BASE_URL + "/Drive/Folders"

    body = {
        "title": folder_name
    }

    print("REQUEST:", url)
    print("BODY:", body)

    response = requests.post(url, headers=HEADERS, json=body)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)

    return response


def rename_folder(folder_id, new_name):
    url = BASE_URL + f"/Drive/Folders/{folder_id}"

    body = {
        "title": new_name
    }

    print("REQUEST:", url)
    print("BODY:", body)

    response = requests.put(url, headers=HEADERS, json=body)

    print("STATUS:", response.status_code)
    print("RESPONSE:", response.text)
    return response

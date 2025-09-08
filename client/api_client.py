import requests

class APIClient:
    def __init__(self, base_url):
        self.base_url = base_url

    def send_face_data(self, face_name):

        try:
            response = requests.post(self.base_url, data={"face": face_name})
            return response.status_code == 200
        except requests.exceptions.RequestException:
            print("failed to send data to API")
            return False
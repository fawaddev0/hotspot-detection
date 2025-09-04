'''
1. Grab the image from the images/ folder
2. Pass it to picwish api
3. Save the image returned from the api
4. Delete the original image with watermark
'''

import os
import requests
import time

API_KEY = 'API-KEY'
SERVER_URL = 'NGROK-URL'
os.makedirs("trimmed_images", exist_ok=True)

def remove_watermark(image_path):
    filename = image_path.split("/")[-1]
    headers = {'X-API-KEY': API_KEY}
    data = {'callback_url': f"{SERVER_URL}?filename={filename}"}
    files = {'file': open(image_path, 'rb')}
    url = 'https://techhk.aoscdn.com/api/tasks/visual/external/watermark-remove'

    # Create a task
    response = requests.post(url, headers=headers, data=data, files=files)

    response_json = response.json()
    if 'status' in response_json and response_json['status'] == 200:
        # Task successful. Recorded in the database with task ID.
        print(f'Result(successful): {response_json}')
    else:
        # Request from user server failed. Please record the relevant error logs.
        print(f'Error: Failed to get the result,{response.text}')


def main():
    # 1. Grab the image from the images/ folder
    images_dir = os.path.join(os.path.dirname(__file__), "images")

    for image_file in os.listdir(images_dir):
        image_path = os.path.join(images_dir, image_file)

        # 2. Remove the watermark
        remove_watermark(image_path)

        # 3 Add a delay of 1 second
        time.sleep(0.5)

        # 4. Delete the original image with watermark
        os.remove(image_path)


if __name__ == "__main__":
    main()

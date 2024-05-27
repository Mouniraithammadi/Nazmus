import csv
import requests
from tqdm import tqdm 
from remove_background import remove_back
def download_image(url, filename):
    response = requests.get(url)
    if response.status_code == 200:
        with open(filename, 'wb') as f:
            f.write(response.content)
        return True
    else:
        print(f"Failed to download image from {url}")
        return False

def main(csv_file):
    with open(csv_file, 'r', newline='') as file:
        reader = csv.DictReader(file)
        
        g_count = 1
        
        
        
        for row in tqdm(reader):
            url = row['url']
            image_type = row['type']
            if url:
                image_jpg = f"dh/images/{image_type}_{g_count}.jpg"
                image_png = f"dh/images/{image_type}_{g_count}_2.png"
                download_image(url, image_jpg)
                remove_back(image_jpg ,image_png )
                g_count += 1

if __name__ == "__main__":
    csv_file_path = "images.csv"  # Replace with the path to your CSV file
    main(csv_file_path)

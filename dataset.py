import kaggle
import zipfile
import os
if __name__=="__main__":
  
  # Set the Kaggle dataset identifier
  dataset = 'aithammadiabdellatif/nazmus'  # Replace with your dataset identifier
  
  # Define the download directory
  download_dir = '../dataset'  # Replace with your download directory
  
  # Download the dataset
  kaggle.api.dataset_download_files(dataset, path=download_dir, unzip=True)
  
  print(f"Dataset downloaded and extracted to {download_dir}")

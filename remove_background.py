
from rembg import remove 
from PIL import Image 
import os
from tqdm import tqdm
def remove_back(input_path , output_path):

    input = Image.open(input_path) 
        

    output = remove(input) 
        
    
    output.save(output_path) 


input_paths = [f"dh2/images/{path}" for path in os.listdir("dh2/images") ]
extn = lambda path: f".{path.split('.')[-1]}"
output_paths = [f"dh2/images/{path.replace(extn(path) , '_2.png' )}" for path in os.listdir("dh2/images") ]

for i in tqdm(range(len(input_paths))):
    remove_back(input_paths[i] , output_paths[i])
    
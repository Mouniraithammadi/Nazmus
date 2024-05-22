
from rembg import remove 
from PIL import Image 
import os
from tqdm import tqdm
def remove_back(input_path , output_path):

    input = Image.open(input_path) 
        

    output = remove(input) 
        
    
    output.save(output_path) 

if __name__ =="__main__":
    input_paths = [f"dh/images/{path}" for path in os.listdir("dh/images") ]
    extn = lambda path: f".{path.split('.')[-1]}"
    output_paths = [f"dh/images/{path.replace(extn(path) , '_2.png' )}" for path in os.listdir("dh/images") ]
    print("adding images without background for more search perfermence ...")
    for i in tqdm(range(len(input_paths))):
        remove_back(input_paths[i] , output_paths[i])

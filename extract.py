
# %%


import os
import zipfile
from tqdm import tqdm


DATA_PATH = './data'

class ExtractFromZip:
    
    def __init__(self):
        
        pass
    
    def extract_zip(self, zip_file_path, extract_to):
        if not os.path.exists(zip_file_path):
            raise FileNotFoundError(f" O Arquivo {zip_file_path} não existe!")
            
        with zipfile.ZipFile(zip_file_path,'r') as zip_file:
            zip_file.extractall(extract_to)        
            

    def extract_ano(self,ano):
        
        folder = f"{DATA_PATH}/{ano}"
        
        files = [i for i in os.listdir(folder) if i.endswith('.zip')]
        for file in files:
            extract_to = os.path.join(folder,file.replace('.zip',''))
            zip_file_path = os.path.join(folder, file)
            self.extract_zip(zip_file_path, extract_to)
            print(f"Arquivo do ano {ano} extraido com sucesso...")
        
        
    def extract_anos(self, anos):
        for ano in tqdm(anos):
            self.extract_ano(ano)
            
# %%

extractor = ExtractFromZip()
extractor.extract_anos([2023])

        
# %%

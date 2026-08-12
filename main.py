import os
import shutil

#put path of thr folder we want to organize in FOLDER_PATH
FOLDER_PATH=os.getcwd()


File_type ={
    'Video':['.mp4', '.mkv', '.avi', '.mov', '.flv', '.wmv'],
    'Audio':['.mp3', '.wav', '.aac', '.flac', '.ogg'],
    'Image':['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff'],
    'Document':['.pdf', '.doc', '.docx', '.txt', '.ppt', '.pptx', '.xls', '.xlsx','.csv'],
    'Archive':['.zip', '.rar', '.tar', '.gz', '.7z'],
    'Executable':['.exe', '.msi', '.bat', '.sh'],
    
}
for folder in File_type.keys():        #iterating dictionary to create folders for each file_type
     
     folder_path=os.path.join(FOLDER_PATH, folder)#joined new sub folders in the main folder path 
     if not os.path.exists(folder_path):
         os.makedirs(folder_path)
for file in os.listdir(FOLDER_PATH):
     file_path=os.path.join(FOLDER_PATH, file)


     if os.path.isdir(file_path):
         continue
     file_ext=os.path.splitext(file)[1].lower()

     
     for folder, extensions in File_type.items():
          if file_ext.lower() in extensions:
               shutil.move(file_path, os.path.join(FOLDER_PATH, folder, file))
               
print("Files have been organized successfully.")          
          
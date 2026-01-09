#!/usr/bin/env python3

import os
from pathlib import Path
import shutil
import logging


logging.basicConfig(level=logging.INFO,format='%(asctime)s - %(levelname)s - %(message)s')


def main():
   fileList = os.listdir()
   
#  check if directories exist and create if not exists
   zipDir = Path(f'{Path.cwd()}/zip')
   if not zipDir.is_dir():
       zipDir.mkdir(parents=True, exist_ok=True)
    
   videoDir = Path(f'{Path.cwd()}/video')
   if not videoDir.is_dir():
        videoDir.mkdir(parents=True, exist_ok=True)
        
        
   pictureDir = Path(f'{Path.cwd()}/picture')
   if not pictureDir.is_dir():
        pictureDir.mkdir(parents=True, exist_ok=True)
        
   audioDir = Path(f'{Path.cwd()}/audio')
   if not audioDir.is_dir():
        audioDir.mkdir(parents=True, exist_ok=True)
        
   fileDir = Path(f'{Path.cwd()}/file')
   if not fileDir.is_dir():
        fileDir.mkdir(parents=True, exist_ok=True)
        
   otherDir = Path(f'{Path.cwd()}/other')
   if not otherDir.is_dir():
        otherDir.mkdir(parents=True, exist_ok=True)
        

   def moveFile(src,destination):
        try:
           shutil.move(src,destination)
        except FileNotFoundError:
           logging.error("Error: The source file or destination directory was not found.")
        except PermissionError:
           logging.error("Error: Permission denied. Check file permissions.")
        except Exception as e:
                 logging.error(f"An unexpected error occurred: {e}")
   
   
   
   for file in fileList:
       filePath = f'{Path.cwd()}/{file}'
       suffix = Path(file).suffix.lower()
       if Path(file).is_dir(): 
           continue
       elif suffix in {".zip",".tar",".rar",".iso",".7z"}:
           moveFile(filePath,zipDir)
       elif suffix in {".mp4",".mov",".avi",".wmv",".mkv",".webm"}:
            moveFile(filePath,videoDir)
       elif suffix in {".jpg",".png",".gif",".svg",".webp",".avif",".tif",".bmp",".heif"}:
           moveFile(filePath,pictureDir)
       elif suffix in {".wav",".aiff",".mp3",".flac",".m4a",".aac",".ogg",".wma",".amr",".opus"}:
           moveFile(filePath,audioDir)
       elif suffix in {".txt",".csv",".json",".tsv",".xml",".md",".docx",".pdf",".rtf",".yaml"}:
          moveFile(filePath,fileDir)
       else :
           if filePath == os.path.abspath(__file__):
                logging.warning("don't touch")
           else:
               moveFile(filePath,otherDir)
        
           
       
    

if __name__ == "__main__":
    main()
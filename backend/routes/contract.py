from fastapi import APIRouter , UploadFile
import logging

router = APIRouter()

@router.post('/contacts/upload')
def upload_contract(file_path : UploadFile):
    if not file : 
        logging.info("File couldn't be uploaded")
    
    with open('file_path' , 'r') as file : 
        pass 
    
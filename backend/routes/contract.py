from fastapi import APIRouter , UploadFile 
import logging
from backend.service.document_parser import DocumentService
from pathlib import Path 

router = APIRouter()

@router.post('/contacts/upload')
def upload_contract(file_path : UploadFile):
    if not file_path : 
        logging.info("File couldn't be uploaded")
    
    path = Path(file_path) #Here changing the type of the uploadfile to path
    contract = DocumentService(path).load_contract()
    return contract 


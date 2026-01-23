from typing import Any , Optional , Type , Dict
import google.generativeai as genai 
from pydantic import BaseModel
import logging 
from dotenv import load_dotenv 
import os

load_dotenv() 

class LLMClient: 
    def __init__(
        self , 
        model_name : Optional[str]  = "gemini-2.5-flash-lite", 
        api_key : Optional[str] = os.getenv("GOOGLE_API_KEY")
        ): 
        self.model_name = model_name
        genai.configure(api_key=api_key)
        self._model = genai.GenerativeModel(self.model_name) 

    def model(self): 
        return self._model

if __name__ == "__main__": 
    llm = LLMClient()
    response = llm.model().generate_content("What is the capital of France??")
    print(response.text)
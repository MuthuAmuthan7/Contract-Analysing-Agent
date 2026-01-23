import streamlit as st
from io import StringIO , BytesIO 
from pypdf import PdfReader 

st.set_page_config(
    page_title= "Contract Analyser Agent" , 
    initial_sidebar_state= "expanded"
)

st.title("Contract Analyser")

st.sidebar.title(
    "Devolper Tools Access"
)

if st.sidebar.button("Enable Devolper Tools") : 

    model_name = st.sidebar.selectbox(
        "Which model you like to use?" , 
        ("Default" , "gemini-2.5-flash-lite" , "gemini-2.5-pro" )
    )

    api_key = st.sidebar.text_input(
        "Enter your API Key" , 
    )

    qdrant_url = st.sidebar.text_input(
        "Enter your Qdrant URL" , 
    )

    qdrant_api_key = st.sidebar.text_input(
        "Enter your Qdrant API Key" , 
    )

    qdrant_collection_name = st.sidebar.text_input(
        "Enter your Qdrant Collection Name" , 
    )

    cohere_api_key = st.sidebar.text_input(
        "Enter your Cohere API Key"
    )



contract = st.file_uploader("Upload the Contract", type=["pdf", "docx"])

def read_pdf(file): 
    file_bytes = BytesIO(file.getvalue())
    reader = PdfReader(file_bytes)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    return text 

if st.button("Read the file"):

    if contract is not None:
        # # To read file as bytes:
        # #bytes_data = contract.getvalue()
        # #st.write(bytes_data)

        # file_bytes = BytesIO(contract.getvalue())
        # # To convert to a string based IO:
        # #stringio = StringIO(contract.getvalue().decode("utf-16"))
        # #st.write(stringio)

        # reader = PdfReader(file_bytes) 

        # text = ""
        # for page in reader.pages:
        #     text += page.extract_text()


        # # To read file as string:
        # # string_data = stringio.read()
        # # st.write(string_data)

        # st.write(text)
        with st.spinner("Reading the Contract"):
            text = read_pdf(contract)
        st.write(text)

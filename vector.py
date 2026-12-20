import os

import pandas as pd
from langchain_chroma import Chroma
from langchain_core.documents import Document
from langchain_ollama import OllamaEmbeddings

df = pd.read_csv("realistic_restaurant_reviews.csv")
embeddings = OllamaEmbeddings(model="mxbai-embed-large")

db_location = "./chroma_langchain_db"
add_documents = not os.path.exists(db_location)
if add_documents:
    documents = []
    ids = []
    for index, row in df.iterrows():
        document_id = str(index)
        doc = Document(
            page_content=row["Title"] + " " + row["Review"],
            metadata={"date": row["Date"], "rating": row["Rating"]},
            id=document_id,
        )
        ids.append(document_id)
        documents.append(doc)


vector_store = Chroma(
    collection_name="restaurant_reviews",
    persist_directory=db_location,
    embedding_function=embeddings,
)

if add_documents:
    vector_store.add_documents(documents, ids=ids)


retriever = vector_store.as_retriever(search_kwargs={"k": 5})

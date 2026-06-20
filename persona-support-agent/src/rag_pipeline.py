import os
import chromadb

from pypdf import PdfReader
from google import genai

from langchain.text_splitter import RecursiveCharacterTextSplitter

from src.config import (
    GEMINI_API_KEY,
    VECTOR_DB_DIR,
    COLLECTION_NAME,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
)

class RAGPipeline:

    def __init__(self):

        self.client = genai.Client(
            api_key=GEMINI_API_KEY
        )

        self.chroma_client = chromadb.PersistentClient(
            path=VECTOR_DB_DIR
        )

        self.collection = (
            self.chroma_client.get_or_create_collection(
                name=COLLECTION_NAME
            )
        )

    def get_embedding(self, text):

        response = self.client.models.embed_content(
            model="text-embedding-004",
            contents=text
        )

        return response.embeddings[0].values

    def read_file(self, filepath):

        ext = os.path.splitext(filepath)[1]

        if ext in [".txt", ".md"]:
            with open(filepath, "r", encoding="utf-8") as f:
                return f.read()

        if ext == ".pdf":
            reader = PdfReader(filepath)

            text = ""

            for page in reader.pages:
                text += page.extract_text() + "\n"

            return text

        return ""

    def ingest_folder(self, folder_path="data"):

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        for filename in os.listdir(folder_path):

            filepath = os.path.join(folder_path, filename)

            content = self.read_file(filepath)

            if not content:
                continue

            chunks = splitter.split_text(content)

            for idx, chunk in enumerate(chunks):

                emb = self.get_embedding(chunk)

                self.collection.add(
                    ids=[f"{filename}_{idx}"],
                    documents=[chunk],
                    embeddings=[emb],
                    metadatas=[
                        {
                            "source": filename,
                            "chunk": idx
                        }
                    ]
                )

    def retrieve(self, query, top_k=3):

        q_embedding = self.get_embedding(query)

        results = self.collection.query(
            query_embeddings=[q_embedding],
            n_results=top_k
        )

        contexts = []

        if results["documents"]:

            for i in range(len(results["documents"][0])):

                distance = (
                    results["distances"][0][i]
                    if results["distances"]
                    else 0
                )

                contexts.append({
                    "text":
                        results["documents"][0][i],

                    "source":
                        results["metadatas"][0][i]["source"],

                    "score":
                        1 - distance
                })

        return contexts
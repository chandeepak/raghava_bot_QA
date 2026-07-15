from langchain_text_splitters import RecursiveCharacterTextSplitter, CharacterTextSplitter
from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings


class Chunker:
    def __init__(self,documents):
        self.documents = documents
    def recursive_overlap(self):
        split = RecursiveCharacterTextSplitter(chunk_size=200, chunk_overlap=50)
        chunks = split.split_documents(self.documents)
        print("recursive chunks creater")
        return chunks
    
    def semantic_chunk(self):
        embeddings = HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        split = SemanticChunker(embeddings, breakpoint_threshold_type="percentile")
        chunks = split.split_documents(self.documents)
        print("semantic chunks created")
        return chunks
    
    def paragraph_chunk(self):
        split = CharacterTextSplitter(separator="\n\n", chunk_size=500, chunk_overlap=0)
        chunks = split.split_documents(self.documents)
        print("paragraph chunks created")
        return chunks
    
    def character_chunk(self):
        split = CharacterTextSplitter(chunk_size=300)
        chunks = split.split_documents(self.documents)
        print("character chunks created")
        return chunks
    

from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, Docx2txtLoader, TextLoader, JSONLoader

class MainLoader:
    def __init__(self, path="data"):
        self.documents=[]
        self.path=path
    def all_loader(self):
        self.documents += DirectoryLoader(self.path,glob="**/*.pdf", loader_cls=PyPDFLoader).load()
        print(f"pdfs files loaded")
        self.documents += DirectoryLoader(self.path,glob="**/*.docx", loader_cls=Docx2txtLoader).load()
        print(f"docx files loaded")
        self.documents += DirectoryLoader(self.path,glob="**/*.txt", loader_cls=TextLoader,loader_kwargs={"encoding":"utf-8"}).load()
        print(f"txt files loaded")
        self.documents += DirectoryLoader(self.path,glob="**/*.json", loader_cls=JSONLoader, loader_kwargs={"jq_schema":".","text_content":False},).load()
        print(f"json files loaded")
        print("-----------------------------------------------------")
        print(f"all files loaded")
        return self.documents
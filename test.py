from src.file_loader import MainLoader
from src.chunking import Chunker
from src.vectorize import Vector

ml = MainLoader()
doc=ml.all_loader()
# print(ml.all_loader())
ch = Chunker(doc)
chunk_ro=ch.recursive_overlap()
ch.semantic_chunk()
ch.paragraph_chunk()
ch.character_chunk()

vc = Vector(chunk_ro)
# vc.dense_vector()
# vc.sparse_vector()
vc.load_or_create_graph_vectorstore()



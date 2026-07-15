class Retriever:
    def __init__(self):
        pass
    def top_k(self,question,vector_db, TOP_K):
        retrieve = vector_db.as_retriever(search_kwargs={"k":TOP_K})
        retrieved_docs = retrieve.invoke(question)
        context = "\n\n".join(i.page_content for i in retrieved_docs)
        return context
    def mmr(self,question,vector_db,TOP_K):
        retrieve = vector_db.max_marginal_relevance_search(query=question, k=TOP_K, fetch_k=20, lambda_mult=0.5)
        retrieved_docs = retrieve.invoke(question)
        context = "\n\n".join(i.page_content for i in retrieved_docs)
        return context
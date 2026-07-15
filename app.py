from flask import Flask, render_template, request, jsonify
from generation.ollama_generation import generate_response
from src.vectorize import Vector
from src.retriever import Retriever
vt=Vector()
vector_db=vt.dense_vector()
rt=Retriever()



app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/ask", methods=["POST"])
def ask():
    query = request.form.get("query", "")
    print(query)
    # ---------------------------------------------------------
    # No response logic here. Put your answer manually below.
    context=rt.top_k(query,vector_db,5)
    sys_prompt=f"You are a senior advisor of Real estate give answer based on the context below. if the question be answered using the context below, if you dont know the answer give response that please visit the office.{context} this is context to answer this {query}.  "
    response = generate_response(sys_prompt)# <-- assign your answer here
    # ---------------------------------------------------------

    return jsonify({"query": query, "response": response})


if __name__ == "__main__":
    app.run(debug=True,port=5001)

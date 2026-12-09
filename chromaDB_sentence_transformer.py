
import chromadb
import ollama

# 1. Connect to ChromaDB
client = chromadb.Client()

# 2. Create a collection
collection = client.get_or_create_collection("docs")

# 3. Prepare documents
documents = [
    "Ollama runs AI models locally.",
    "Python is a programming language.",
    "ChromaDB stores vector embeddings.",
    "Machine learning is a part of AI.",
    "Deep learning uses neural networks."
]

ids = ["1", "2", "3", "4", "5"]

# 4. Generate document embeddings
embeddings = ollama.embed(
    model="nomic-embed-text",
    input=documents
)["embeddings"]

# 5. Store data in ChromaDB
collection.upsert(
    ids=ids,
    documents=documents,
    embeddings=embeddings
)

print("Documents stored successfully!")

# 6. Ask questions
while True:
    question = input("\nEnter your question (or exit): ")

    if question.lower() == "exit":
        break

    # Generate query embedding
    query_embedding = ollama.embed(
        model="nomic-embed-text",
        input=question
    )["embeddings"][0]

    # Search documents
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=2
    )

    # Display results
    print("\nSearch Results:")

    for document in results["documents"][0]:
        print("-", document)

print("Program ended!")

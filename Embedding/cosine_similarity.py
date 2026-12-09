
from sklearn.metrics.pairwise import cosine_similarity
import importlib

try:
    ollama = importlib.import_module("ollama")
except ModuleNotFoundError as exc:
    raise ModuleNotFoundError(
        "The 'ollama' package is not installed. Install it with: pip install ollama"
    ) from exc

print("Starting program...")

text1 = "I love playing cricket"
text2 = "Cricket is my favourite sport"

# Generate embedding for first text
emb1 = ollama.embed(
    model="nomic-embed-text",
    input=text1
)["embeddings"][0]

# Generate embedding for second text
emb2 = ollama.embed(
    model="nomic-embed-text",
    input=text2
)["embeddings"][0]

# Calculate cosine similarity
similarity = cosine_similarity([emb1], [emb2])

print("\nText 1:", text1)
print("Text 2:", text2)

print("\nEmbedding 1 dimensions:", len(emb1))
print("Embedding 2 dimensions:", len(emb2))

print("\nCosine Similarity:", similarity[0][0])

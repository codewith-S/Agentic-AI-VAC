from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Data
documents = [
    "Python is used in machine learning",
    "Java is used in enterprise applications",
    "Football is a popular sport",
    "AI is transforming the world"
]

# Convert to embeddings
embeddings = model.encode(documents)

# Convert to numpy array
embeddings = np.array(embeddings).astype('float32')

# Create FAISS index
dimension = embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)

# Add data to index
index.add(embeddings)

# Query
query = input("Enter your search query: ")
query_embedding = model.encode([query])
query_embedding = np.array(query_embedding).astype('float32')

# Search
k = 3 # top results
distances, indices = index.search(query_embedding, k)

print("\nTop matches:")
for i in indices[0]:
    print(documents[i])
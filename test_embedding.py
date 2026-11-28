from services.embeddings import create_embedding

vector = create_embedding(
    "Artificial intelligence is about machines learning"
)

print(len(vector))
print(vector[:5])
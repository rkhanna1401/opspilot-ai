from app.core.base_embedder import OpenAIEmbedder

embedder = OpenAIEmbedder()

vector = embedder.embed(
    "Kubernetes pod crashed"
)

print(type(vector))
print(len(vector))
print(vector[:10])
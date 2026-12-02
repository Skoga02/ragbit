from dotenv import load_dotenv
from lancedb.embeddings import get_registry
from lancedb.pydantic import LanceModel, Vector
from pydantic import BaseModel, Field

load_dotenv()

# in .env
# COHERE_API_KEY=...
embedding_model = get_registry().get("cohere").create(name="embed-multilingual-v3.0")


class Article(LanceModel):
    doc_id: str
    filepath: str
    filename: str
    content: str = embedding_model.SourceField()
    embedding: Vector(embedding_model.ndims()) = embedding_model.VectorField()  # type: ignore


class Prompt(BaseModel):
    prompt: str = Field(description="prompt from user, if empty consider prompt as missing")


class RagResponse(BaseModel):
    filename: str = Field(description="filename of the retrieved file without suffix")
    filepath: str = Field(description="absolute path to the retrieved file")
    answer: str = Field(description="answer based on the retrieved file")

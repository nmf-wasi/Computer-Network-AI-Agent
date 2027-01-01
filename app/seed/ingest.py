from pathlib import Path
from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.db.chroma import resources, load_resources

HERE = Path(__file__).parent
# change this according to ur file name
PDF_PATH = HERE / "CN RAG.pdf"

DB_DIR = HERE / "../db/chroma_db"

load_resources()

model = resources["model"]
db = resources["db"]
reader = PdfReader(PDF_PATH)
splitter = RecursiveCharacterTextSplitter(chunk_size=500)

texts, metadatas = [], []

for page_no, page in enumerate(reader.pages, 1):
    for piece in splitter.split_text(page.extract_text()):
        texts.append(piece)
        metadatas.append(
            {
                "source": PDF_PATH.name,
                "page": page_no,
            }
        )
# remvoe old chunks if exists or pass
try:
    db.delete_collection("CN_notes")
except:
    pass

collection=db.create_collection("CN_notes")
collection.add(
    ids=[str(i) for i in range(len(texts))],
    documents=texts,
    embeddings=model.encode(texts).tolist(),
    metadatas=metadatas,
)
print(f"Chunks : {len(texts)}, stored : {collection.count()}")
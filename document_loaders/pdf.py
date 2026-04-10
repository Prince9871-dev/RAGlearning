from langchain_community.document_loaders import PyPDFLoader
# Load PDF document
loader = PyPDFLoader("document_loaders/GRU.pdf")
# Load document content
docs = loader.load()
# Print number of pages loaded
print(f"Number of pages loaded: {len(docs)}")
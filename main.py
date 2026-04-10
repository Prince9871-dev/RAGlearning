from dotenv import load_dotenv
from langchain_mistralai import ChatMistralAI
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.prompts import ChatPromptTemplate

# Load API keys
load_dotenv()

# Load document
loader = PyPDFLoader("document_loaders/GRU.pdf")
docs = loader.load()

# Create prompt template
template = ChatPromptTemplate.from_messages([
    ("system", "You are an AI that summarizes text"),
    ("human", "{data}")
])

# Initialize model
model = ChatMistralAI(model="mistral-small-2506")

# Format prompt with document content
prompt = template.format_messages(
    data=docs[0].page_content
)

# Call LLM
result = model.invoke(prompt)

# Print result
print(result.content)
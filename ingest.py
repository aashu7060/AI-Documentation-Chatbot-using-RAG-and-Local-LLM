# from langchain_community.document_loaders import RecursiveUrlLoader
# from langchain.text_splitter import RecursiveCharacterTextSplitter

# from vector_store import vector_store

# print("=" * 60)
# print("Starting Website Ingestion")
# print("=" * 60)

# print("\n[1/5] Creating Loader...")

# loader = RecursiveUrlLoader(
#     url="https://docs.chaicode.com/",
#     max_depth=1,
# )


from langchain_community.document_loaders import WebBaseLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter

from vector_store import vector_store

urls = [
    "https://docs.chaicode.com/youtube/getting-started/",
    "https://docs.chaicode.com/youtube/chai-aur-html/welcome/",
    "https://docs.chaicode.com/youtube/chai-aur-html/html-intro/",
    "https://docs.chaicode.com/youtube/chai-aur-html/emmet-crash-course/",
    "https://docs.chaicode.com/youtube/chai-aur-git/welcome/",
    "https://docs.chaicode.com/youtube/chai-aur-git/introduction/",
    "https://docs.chaicode.com/youtube/chai-aur-django/django-intro/",
]

print("Loading Pages...")

loader = WebBaseLoader(urls)

documents = loader.load()

print(f"Loaded {len(documents)} pages")

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200,
)

chunks = text_splitter.split_documents(documents)

print(f"Created {len(chunks)} chunks")

vector_store.add_documents(chunks)

print("Documents stored successfully!")
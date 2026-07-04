from app.langchain.adapters.pdf_loader import LangChainLoader

documents = LangChainLoader.load_pdf(
    "samples/pdf/kubernetes_runbook.pdf"
)

print(type(documents))

print(len(documents))

print(documents[0])
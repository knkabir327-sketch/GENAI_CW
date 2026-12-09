from load import load_pdf
from split import split_text
from embed import build_vector_store

def ask(store, question, k= 3):
    results= store.similarity_search(question, k=k)
    context= ""
    for r in results:
        context+= r.page_content
    return context

if _name_ == _main_:
    store= build_vector_store(split_text(load_pdf("sample.pdf/Abdul Kabir Khan - Professional Resume.pdf")))

quotient= input("question:")
print(retrieve(store, question))
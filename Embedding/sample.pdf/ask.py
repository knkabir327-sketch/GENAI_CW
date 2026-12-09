import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from load import load_pdf
from split import split_text
from emeb import build_store
from retrieve import retrieve

load_dotenv()
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0
)

def ask(question, context):
    prompt= ("answer from the context.context:{context}.question: {question}")
    answer= llm.invoke(prompt)
    return answer.content

if __name__== "_main_":
    text= load_pdf("sample.pdf/Abdul Kabir Khan - Professional Resume.pdf")
    texts= split_text(text)
    store= build_vector_store(texts)
    print("chat with your pdf: type 'exit. ")
while True:
    question= input("question:")
    if question.lower()== "exit":
        break
    print(ask(question, retrieve(store, question)))


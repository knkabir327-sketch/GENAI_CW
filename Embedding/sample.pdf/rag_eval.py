from load import load_pdf
from split import split_text
from embed import build_vector_store
from retrieve import retrieve 
from ask import ask
import time

pdf_path = "sample.pdf/Abdul Kabir Khan - Professional Resume.pdf"


GOLDEN_SET = [

    (
        "What are the emergency warning signs of a stroke?",
        "The warning signs of a stroke include sudden face drooping, weakness or numbness in one arm or leg, slurred speech, confusion, loss of balance, and sudden vision loss.",
        "Face drooping, Arm or leg weakness/numbness, Speech slurring"
    ),

    (
        "What are the common symptoms of hypothyroidism?",
        "Hypothyroidism commonly causes persistent fatigue, unexplained weight gain, sensitivity to cold, dry skin, thinning hair, constipation, muscle aches, and memory difficulties.",
        "Persistent sluggishness and fatigue, unexplained weight gain, heightened sensitivity to cold"
    ),

    (
        "How can appendicitis be identified through its symptoms?",
        "Appendicitis typically begins with dull pain around the belly button that gradually moves to the lower-right abdomen, accompanied by loss of appetite, nausea, vomiting, and low-grade fever.",
        "Dull pain beginning around the belly button that migrates to the lower-right abdomen"
    )

]
store= build_vector_store(split_text(load_pdf(pdf_path)))
hits, rrs, grounded, corrections, times= [], [], [], [], []
for question, ref_answer, ref_chunk in GOLDEN_SET:
    start= time.time()
    chunks= retrieve(store, question)
    answer, chunks= ask(question, chunks)
    times.append(time.time()- start)

    rank= next((i for i, c in enumerate(chunks, 1) if keyword.lower()
    in c.page_content.lower()), None)
    hits.append(1 if rank else 0)
    rrs.append(1/rank if rank else 0)
    grounded.append(1 if ref_chunk.lower() in context.lower() else 0)
    correctness.append(1 if ref_answer.lower() in answer.lower() else 0)

    print("Questions: {question}")
    print("Answer: {answer}")
    print("Context: {context}")
    print("Rank: {rank}")
    print("Hits: {hits}")
    print("RRs: {rrs}")
    print("Grounded: {grounded}")
    print("Correctness: {correctness}")
    

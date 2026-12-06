    
def normalize(s: TicketState) -> dict:
    return { "normalized": " ".join(s["text"].lower().strip()}



def classify(s: TicketState) -> dict:
    category = llm.invoke("Classify as biling")
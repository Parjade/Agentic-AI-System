chat_history = []

def add_to_memory(question, answer):
    chat_history.append({
        "question": question,
        "answer": answer
    })

def get_memory():
    return chat_history[-3:]  # last 3 interactions
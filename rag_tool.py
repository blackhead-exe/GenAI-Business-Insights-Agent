print("Lightweight RAG loaded")

def load_knowledge_base():
    with open("knowledge/business_rules.txt", "r") as f:
        return f.read()


def retrieve_knowledge(query, knowledge_text):
    keywords = query.lower().split()
    sentences = knowledge_text.split("\n")

    matched = []
    for s in sentences:
        for k in keywords:
            if k in s.lower():
                matched.append(s)
                break

    return "\n".join(matched[:5])

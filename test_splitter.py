from services.text_splitter import split_text


text = """
Artificial Intelligence is a branch of computer science.

Machine Learning allows systems to learn patterns from data.

Retrieval Augmented Generation improves LLM responses.
"""


chunks = split_text(text)


print("Number of chunks:", len(chunks))

for i, chunk in enumerate(chunks):
    print("\nChunk", i+1)
    print(chunk)
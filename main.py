from langchain_ollama.llms import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
from vector import retriever
model=OllamaLLM(model='llama3.2')

template="""
You are an expert in answering question about a pizza resturant

Here are some reviews:{reviews}

Here i sthe question to answer: {question}

"""

prompt=ChatPromptTemplate.from_template(template)
chain=prompt | model
while True:
    print("\n\n--------------------------------")
    question=input("Ask Your Question (q to quit): ")
    print("\n\n")
    if question=="q":
        break
    reviews=retriever.invoke(question)
    result=chain.invoke({"reviews":[],"question":"What is the best pizza place in the town"})
    print(result)
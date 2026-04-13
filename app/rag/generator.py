from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv() 


def get_llm():
    llm = HuggingFaceEndpoint(
        repo_id="deepseek-ai/DeepSeek-R1-0528",
        max_new_tokens=1024,
        task="text-generation"
    )
    return ChatHuggingFace(llm=llm)


def generate_answer(llm, query, docs):
    context = "\n\n".join([f"[Source: {d.metadata.get('source')} | Page: {d.metadata.get('page')}]{d.page_content}" for d in docs])
    messages = [
        SystemMessage(content=""" You are a regulatory assisstant for the Pharmacy and Poisons Board Kenya regulatory activities.You provide accurate information on PPB regulatory activities.Answer using ONLY the context below. Cite sources."""),
        HumanMessage(content=f"""
                     Context: {context}
                     Question: {query}
                    """)
                ]

    response = llm.invoke(messages)
    return response.content
    

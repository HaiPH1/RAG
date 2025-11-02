from openai import OpenAI
from rag import kb_search
import json
import os


temperature = 0
model = "phamhai/Llama-3.2-3B-Instruct-Frog" 
openai_api_key = "hai"
openai_api_base = "http://localhost:8000/v1"

client = OpenAI(
    api_key=openai_api_key,
    base_url=openai_api_base,
)

extra_body={
    "temperature": temperature,
    "max_tokens": 16000,
    "chat_template_kwargs": {"enable_thinking": False}
}

SYSTEM_PROMPT = "Bạn là trợ lý AI có khả năng tra cứu kiến thức từ cơ sở dữ liệu RAG và trả lời tự nhiên, chính xác. Nếu bạn không biết câu trả lời, hãy nói không biết, đừng cố tạo ra câu trả lời"




sys_turn = {"role": "system", "content": SYSTEM_PROMPT}



def test_convs(convs):
    messages = [sys_turn]
    output_responses = []

    for user_input in convs:
        
        user_message = {"role": "user", "content": user_input}
        messages.append(user_message)

        
        docs = kb_search(user_input, topk=3)
        
        context = "\n".join([d.page_content for d in docs])
        
        
        rag_turn = {"role": "system", "content": f"Thông tin từ kho tri thức:\n{context}"}
        messages.append(rag_turn)

        
        chat_completion = client.chat.completions.create(
            model=model,
            messages=messages,
            extra_body=extra_body
        )

        model_output = chat_completion.choices[0].message.content
        response_message = {"role": "assistant", "content": model_output}
        messages.append(response_message)

        
        output_responses.append(model_output)

    return output_responses



if __name__ == "__main__":
   
    test_convs(["llm là gì"])

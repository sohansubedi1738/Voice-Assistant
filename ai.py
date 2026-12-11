import ollama
conversation = []
system_prompt = {
    "role": "system",
    "content": "You are Michael, a friendly voice assistant. Keep your answers short and conversational, preferably 2-4 sentences. Use simple language and avoid unnecessary details. Give longer explanations only when asked."
}
conversation.append(system_prompt)
def chat_with_ai(prompt):
    conversation.append({"role":"user","content":prompt})
    response=ollama.chat(model="qwen2.5:3b",messages=conversation)
    conversation.append(response.message)
    return response.message.content
def reset_conversation():
    conversation.clear()
    conversation.append(system_prompt)
import ollama

def recursive_chat(chat_history=None):
    # Initialize the history list on the very first run
    if chat_history is None:
        print("Chatbot started! Type 'exit' or 'quit' to end the conversation.")
        chat_history = []
        
    # 1. Get user input
    user_input = input("\nYou: ")
    
    # 2. Check for the exit command (Base case to stop recursion)
    if user_input.lower() in ['exit', 'quit']:
        print("Chatbot: Goodbye!")
        return # Returning without calling the function ends the recursion
        
    # 3. Add the user's message to the history
    chat_history.append({"role": "user", "content": user_input})
    
    # 4. Send the history to Ollama
    response = ollama.chat(
        model='llama3:latest',
        messages=chat_history
    )
    
    # 5. Get and print the AI's response
    res = response['message']['content']
    print(f"Chatbot: {res}")
    
    # 6. Add the AI's response to the history
    chat_history.append({"role": "assistant", "content": res})
    
    # 7. The Recursive Call: The function calls itself, passing the updated history
    recursive_chat(chat_history)

# Run the function
recursive_chat()
import ollama

def chat_with_ollama():
    messages = []  # Initialize an empty list to store the conversation history.

    while True:  # Main loop to keep the chat session active.
        try:
            user_input = input("You: ")  # Prompt the user for input.
            if user_input.lower() == 'exit':  # Allow the user to gracefully exit the chat.
                print("Chat ended.")
                break  # Exit the loop and end the chat session.

            messages.append({'role': 'user', 'content': user_input})  # Store the user's message.

            complete_response = ""  # Initialize a variable to aggregate the response chunks.
            try:
                # Create a stream to receive the chat responses.
                stream = ollama.chat(
                    model='llama3',
                    # model='llama3:70b-instruct-q5_0',
                    messages=messages,
                    stream=True,
                    options={'verbose': True, 'ctx_num': 8000, 'temperature': 0.3}
                )

                # Collect all parts of the response into a complete message.
                for chunk in stream:
                    partial_response = chunk['message']['content']
                    print(partial_response, end='', flush=True)
                    complete_response += partial_response
            except Exception as e:
                print(f"Error retrieving response: {e}")
                # Optionally, break or continue based on your error handling preference.
                continue  # Skip to the next iteration of the loop.

            # print(complete_response, flush=True)  # Print the aggregated response.
            print()

            # Append the system's complete response to maintain conversation context.
            messages.append({'role': 'system', 'content': complete_response})
        except KeyboardInterrupt:
            # Handle cases where the user interrupts the program (e.g., with Ctrl+C).
            print("\nChat interrupted. Goodbye!")
            break  # Exit the chat loop.
        except Exception as e:
            # Catch-all for any other unexpected errors.
            print(f"An unexpected error occurred: {e}")
            break  # Exit the loop and end the session for safety.

if __name__ == "__main__":
    chat_with_ollama()

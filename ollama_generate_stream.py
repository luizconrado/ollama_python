import ollama


def list_models():
    """
    Retrieve and sort the list of models available in Ollama.

    Returns:
        list: A sorted list of model names.
    """
    try:
        return sorted(model.model for model in ollama.list().models)
    except Exception as e:
        print(f"Error retrieving models: {e}")
        return []


def display_models(models):
    """
    Display the list of models with numbering for selection.

    Args:
        models (list): The list of model names.
    """
    for i, model in enumerate(models, 1):
        print(f"{i}. {model}")


def get_model_choice(models):
    """
    Prompt the user to choose a model by entering a number.

    Args:
        models (list): The list of model names.

    Returns:
        str: The selected model name.
    """
    while True:
        try:
            choice = int(input("Choose a model by number: "))
            if 1 <= choice <= len(models):
                return models[choice - 1]
            else:
                print(f"Please choose a number between 1 and {len(models)}.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def main():
    """
    Main function to run the command line application.
    """
    models = list_models()
    if not models:
        print("No models available.")
        return

    display_models(models)
    model_name = get_model_choice(models)
    print(f"You have chosen the model: {model_name}")

    while True:
        user_instruction = input("What is your instruction? ").strip()
        if user_instruction.lower() == "quit":
            break

        user_content = input("Please, write the content: ").strip()
        if user_content.lower() == "quit":
            break

        # Call the generate function from Ollama with error handling
        try:
            for part in ollama.generate(model=model_name,
                                        system=user_instruction,
                                        prompt=user_content,
                                        think=False,  # Uses the lowest level if a model always thinks.
                                        options={'num_ctx': 8000, 'temperature': 0.2, 'seed': 1},
                                        stream=True
                                        ):
                print(part['response'], end='', flush=True)
        except Exception as e:
            print(f"Error generating response: {e}")
        finally:
            print("\n")


if __name__ == "__main__":
    main()

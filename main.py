from chat import chat


def remove_thinking(text):
    # Remove every <think> ... </think> block using find and slicing
    while True:
        start = text.find("<think>")
        end = text.find("</think>")

        if start != -1 and end != -1 and start < end:
            # cut out the whole block, including both tags
            text = text[:start] + text[end + len("</think>"):]
        elif end != -1:
            # closing tag only: everything before it is thinking
            text = text[end + len("</think>"):]
        else:
            break

    return text.strip()


def talk_to_villager(question):
    prompt = "You are a village farmer. Respond with one single variation of 'Good day.'\nQuestion: "
    return remove_thinking(chat(prompt + question))


def talk_to_guard(question):
    prompt = "You are a cautious town guard. Keep answers short and mention safety.\nQuestion: "
    return remove_thinking(chat(prompt + question))


def talk_to_wizard(question):
    prompt = "You are a mysterious old wizard. Speak in riddles and keep answers short.\nQuestion: "
    return remove_thinking(chat(prompt + question))


def talk_to_merchant(question):
    prompt = "You are a cheerful merchant who tries to sell the player something. Keep answers short.\nQuestion: "
    return remove_thinking(chat(prompt + question))


def classify_character(user_text):
    classifier_prompt = """You are an intent classifier for routing player dialog to an NPC.
Pick exactly one character name from this list: villager, guard, wizard, merchant.
Return ONLY the single word. If unsure, return villager.

Player input: """

    result = chat(classifier_prompt + user_text)

    # Remove the thinking FIRST, otherwise the options listed in the
    # AI's thoughts always match "villager"
    clean_result = remove_thinking(result).lower()

    if "guard" in clean_result:
        return "guard"
    elif "wizard" in clean_result:
        return "wizard"
    elif "merchant" in clean_result:
        return "merchant"
    else:
        return "villager"


def main():
    print("Welcome to the AI Village! Type 'exit' or 'quit' to leave.")

    while True:
        user_input = input("> ").strip()

        if user_input.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        target = classify_character(user_input)

        if target == "guard":
            response = talk_to_guard(user_input)
        elif target == "wizard":
            response = talk_to_wizard(user_input)
        elif target == "merchant":
            response = talk_to_merchant(user_input)
        else:
            response = talk_to_villager(user_input)

        print("[" + target.upper() + "]: " + response + "\n")


if __name__ == "__main__":
    main()
    
import os
from google import genai
from dotenv import load_dotenv

# ==========================
# LOAD API KEY + INIT CLIENT
# ==========================
load_dotenv()
key = os.getenv("GEMINI_API_KEY")

if not key:
    raise ValueError("GEMINI_API_KEY not found in environment variables.")

client = genai.Client(api_key=key)
model_name = "gemini-2.5-flash"


# ==========================
# FUNCTION TO EXTRACT SECTIONS
# ==========================
def extract_sections(text):
    sections = {}
    keys = ["Puzzle", "Title", "Description", "Tags", "Explanation/Answer"]

    for i, key in enumerate(keys):
        start = text.find(f"{key}:")
        if start == -1:
            sections[key] = ""
            continue

        if i < len(keys) - 1:
            next_key = keys[i + 1]
            end = text.find(f"{next_key}:", start)
        else:
            end = len(text)

        value = text[start + len(key) + 1:end].strip()
        sections[key] = value

    return sections


# ==========================
# MAIN FUNCTION
# ==========================
def generate_puzzle_content(topic: str):
    prompt = f"""You are an expert puzzle creator specializing in intermediate-level number puzzles. 
For any topic given, you will generate a puzzle and provide exactly 5 outputs: 

1) Puzzle – the actual puzzle content the user must solve.
2) Title – a catchy, YouTube-ready title.
3) Description – an engaging YouTube description of 50–80 words.
4) Tags – 8–12 relevant YouTube tags separated by commas.
5) Explanation/Answer – the full solution or explanation.

Only return these 5 outputs in the exact format below, nothing else:

Puzzle: <puzzle here>
Title: <title here>
Description: <description here>
Tags: <tags here>
Explanation/Answer: <explanation here>

Topic: {topic}

Follow the instructions from the system role. Only return the 5 outputs as requested. Do not add greetings, extra commentary, or any content other than Puzzle, Title, Description, Tags, Explanation/Answer."""

    try:
        response = client.models.generate_content(
            model=model_name,
            contents=prompt
        )

        generated_text = response.candidates[0].content.parts[0].text
        sections = extract_sections(generated_text)

        Puzzle = sections["Puzzle"]
        Title = sections["Title"]
        Description = sections["Description"]
        Tags = sections["Tags"]
        Explanation_Answer = sections["Explanation/Answer"]

        return Puzzle, Title, Description, Tags, Explanation_Answer

    except Exception as e:
        print(f"Error generating AI response: {e}")
        return None, None, None, None, None


# ==========================
# EXAMPLE USAGE
# ==========================
# if __name__ == "__main__":
#     topic = "Space Exploration"
#     Puzzle, Title, Description, Tags, Explanation_Answer = generate_puzzle_content(topic)

#     print("\n--- Generated Puzzle Content ---\n")
#     print("Puzzle:\n", Puzzle)
#     print("\nTitle:\n", Title)
#     print("\nDescription:\n", Description)
#     print("\nTags:\n", Tags)
#     print("\nExplanation/Answer:\n", Explanation_Answer)

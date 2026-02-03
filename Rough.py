generated_text="""
Puzzle:
Fill in the empty cells (A, B, C, D, E, F) of this 3x3 grid with numbers from 1 to 9, using each number exactly once, such that every row, every column, and both main diagonals sum to the same "magic constant".

```
+---+---+---+
| 8 | A | B |
+---+---+---+
| C | 5 | D |
+---+---+---+
| E | F | 2 |
+---+---+---+
```

Title: Can YOU Solve This Tricky 3x3 Magic Square? 🧠💡

Description: Dive into this classic number puzzle! Your mission: fill the 3x3 grid using numbers 1-9 exactly once, so every row, column, and main diagonal adds up to the same magic constant. It's a fantastic brain workout that combines logic and arithmetic. Give it a try and see if you can crack the code! How fast can you solve it?

Tags: #MagicSquare #NumberPuzzle #BrainTeaser #MathPuzzle #LogicPuzzle #IntermediatePuzzle #PuzzleChallenge #SolveThis #MathGames #MindGames #NumericalReasoning #PuzzlesForAdults

Explanation/Answer:
1.  **Determine the Magic Constant:** For a 3x3 magic square using numbers 1 through 9, the sum of all numbers is 1 + 2 + ... + 9 = 45. Since there are three rows (or columns), the magic constant (the sum for each row, column, and main diagonal) is 45 / 3 = 15.

2.  **Use Known Values and the Magic Constant:**
    *   The numbers given are 8, 5, and 2.
    *   The main diagonal from top-left to bottom-right is 8, 5, 2. Let's verify its sum: 8 + 5 + 2 = 15. This confirms our magic constant.

3.  **Set up Equations for Missing Cells:**
    Let the grid be:
    ```
    +---+---+---+
    | 8 | A | B |
    +---+---+---+
    | C | 5 | D |
    +---+---+---+
    | E | F | 2 |
    +---+---+---+
    ```

    *   **Row 1:** 8 + A + B = 15 => A + B = 7
    *   **Row 2:** C + 5 + D = 15 => C + D = 10
    *   **Row 3:** E + F + 2 = 15 => E + F = 13
    *   **Col 1:** 8 + C + E = 15 => C + E = 7
    *   **Col 2:** A + 5 + F = 15 => A + F = 10
    *   **Col 3:** B + D + 2 = 15 => B + D = 13
    *   **Anti-diagonal (top-right to bottom-left):** B + 5 + E = 15 => B + E = 10

4.  **Solve Systematically:**
    *   From `A + B = 7` and `A + F = 10`, subtract the first from the second: `(A + F) - (A + B) = 10 - 7` => `F - B = 3` => `F = B + 3`.
    *   From `B + D = 13` and `C + D = 10`, subtract the second from the first: `(B + D) - (C + D) = 13 - 10` => `B - C = 3` => `B = C + 3`.
    *   Substitute `B = C + 3` into `F = B + 3`: `F = (C + 3) + 3` => `F = C + 6`.
    *   From `C + E = 7` and `B + E = 10`, subtract the first from the second: `(B + E) - (C + E) = 10 - 7` => `B - C = 3`. This confirms our earlier finding `B = C + 3`.
    *   From `B + E = 10`, substitute `B = C + 3`: `(C + 3) + E = 10` => `C + E = 7`. This is another confirmation.

    Let's use the anti-diagonal and column sums involving B and E:
    *   `B + E = 10`
    *   `C + E = 7`
    *   Subtracting the second from the first: `(B + E) - (C + E) = 10 - 7` => `B - C = 3`. This means B is 3 greater than C.

    Consider possible pairs for (C, B) where B = C + 3, and C, B are numbers from 1-9 (excluding 8, 5, 2):     
    *   If C=1, B=4
    *   If C=3, B=6
    *   If C=4, B=7
    *   If C=6, B=9

    Let's try the pair (C=3, B=6). (This leads to the correct standard magic square configuration, and we can test it)
    *   If **C = 3**:
        *   From `C + E = 7` => `3 + E = 7` => **E = 4**
        *   From `C + D = 10` => `3 + D = 10` => **D = 7**
    *   If **B = 6**:
        *   From `A + B = 7` => `A + 6 = 7` => **A = 1**
        *   From `B + D = 13` => `6 + D = 13` => `D = 7`. (Matches previous D=7, good!)
        *   From `B + E = 10` => `6 + E = 10` => `E = 4`. (Matches previous E=4, good!)
    *   Now find F using A or E:
        *   From `A + F = 10` => `1 + F = 10` => **F = 9**
        *   From `E + F = 13` => `4 + F = 13` => `F = 9`. (Matches F=9, good!)

5.  **Final Check:**
    The numbers used are 1, 3, 4, 6, 7, 9. All are unique and within 1-9.
    The final grid is:
    ```
    +---+---+---+
    | 8 | 1 | 6 |
    +---+---+---+
    | 3 | 5 | 7 |
    +---+---+---+
    | 4 | 9 | 2 |
    +---+---+---+
    ```

    *   **Rows:**
        *   8 + 1 + 6 = 15
        *   3 + 5 + 7 = 15
        *   4 + 9 + 2 = 15
    *   **Columns:**
        *   8 + 3 + 4 = 15
        *   1 + 5 + 9 = 15
        *   6 + 7 + 2 = 15
    *   **Diagonals:**
        *   8 + 5 + 2 = 15
        *   6 + 5 + 4 = 15

All conditions are met.

**Solved Puzzle Grid:**

```
+---+---+---+
| 8 | 1 | 6 |
+---+---+---+
| 3 | 5 | 7 |
+---+---+---+
| 4 | 9 | 2 |
+---+---+---+
```

"""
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

        # find the start of the next key
        if i < len(keys) - 1:
            next_key = keys[i + 1]
            end = text.find(f"{next_key}:", start)
        else:
            end = len(text)

        # extract and clean
        value = text[start + len(key) + 1:end].strip()
        sections[key] = value

    return sections

# ==========================
# EXTRACT INTO VARIABLES
# ==========================
sections = extract_sections(generated_text)

Puzzle = sections["Puzzle"]
Title = sections["Title"]
Description = sections["Description"]
Tags = sections["Tags"]
Explanation_Answer = sections["Explanation/Answer"]

# ==========================
# PRINT TO VERIFY
# ==========================
print("Puzzle:\n", Puzzle)
# print("\nTitle:\n", Title)
# print("\nDescription:\n", Description)
# print("\nTags:\n", Tags)
# print("\nExplanation/Answer:\n", Explanation_Answer)

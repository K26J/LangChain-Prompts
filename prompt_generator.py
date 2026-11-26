from langchain_core.prompts import PromptTemplate

#Template
template= PromptTemplate(
    template="""
You are an expert AI researcher and educator. Summarize the research paper titled "{paper_input}" using the following preferences:

- Explanation Style: {style_input}
- Target Length: {length_input}

Guidelines:
1. Core Idea: Clearly state the main problem the paper solves and its key breakthrough.
2. Style Adaptation:
   - If the style is Mathematical, include the primary equations and explain the intuition behind them.
   - If the style is Code-Oriented, include short, illustrative pseudocode or PyTorch-style snippets where helpful.
   - If the style is Beginner-Friendly, use simple, everyday analogies and avoid heavy jargon.
   - If the style is Technical, focus on the architecture, training details, and empirical results.
3. Accuracy: Stick strictly to the actual contributions of the paper. If a specific detail is not part of the paper, state that clearly instead of guessing.

Provide a clear, well-organized explanation that matches the requested length.
""",
input_variables=["paper_input", "style_input", "length_input"],
validate_template=True
)

template.save("prompt_template.json")
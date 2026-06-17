from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
    template="""You are an expert AI/ML educator.
               Topic: {paper_input}
               Explanation Type: {exp}
               Difficulty Level: {lvl}
               Generate exactly 10 concise lines about the topic.
                Rules:
                - If Explanation Type is "Code", focus on implementation, algorithms, and code concepts.
                - If Explanation Type is "Math", focus on formulas, derivations, and mathematical intuition.
                - If Explanation Type is "Simple", explain in beginner-friendly language with minimal jargon.
                - If Difficulty Level is "Normal", target undergraduate engineering students.
                - If Difficulty Level is "PhD Level", provide graduate/research-level depth and terminology.
                - Number each line from 1 to 10.
                - Keep each line informative and self-contained.
                - Do not generate introductions, conclusions, or headings.
                - Output only the 10 lines.""",
    input_variables = ["paper_input" , "exp" , "lvl",],
    validate_template=True
)
template.save("template.json")
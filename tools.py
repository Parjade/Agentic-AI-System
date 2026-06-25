import os
import subprocess
from dotenv import load_dotenv
from langchain_tavily import TavilySearch
from groq import Groq

# -------- LOAD ENV --------
load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))
search_tool = TavilySearch()

MODEL = "llama-3.3-70b-versatile"


# -------- PLANNER --------
def llm_planner(question):
    q = question.lower()

    if any(k in q for k in ["prime minister", "actor", "celebrity", "movie"]):
        return "reject"

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": f"""
Classify the query into ONE word:
- code
- search
- reject

Query: {question}
Return only one word.
"""
            }]
        )

        decision = response.choices[0].message.content.strip().lower()

        if decision in ["code", "search", "reject"]:
            return decision

    except:
        pass

    return "search"


# -------- CODE GENERATION --------
def generate_code(prompt):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": f"""
Generate ONLY valid Python code.

Rules:
- No explanation
- No markdown
- No ```
- No 'python'
- Print only small outputs
- Avoid heavy loops

{prompt}
"""
            }]
        )

        code = response.choices[0].message.content.strip()

        # Remove markdown
        if "```" in code:
            parts = code.split("```")
            if len(parts) > 1:
                code = parts[1]

        code = code.replace("python", "").strip()

        # Remove non-code lines
        clean_lines = []
        for line in code.split("\n"):
            stripped = line.strip()

            if not stripped:
                continue

            if (
                stripped.startswith("KNN")
                or stripped.startswith("K-means")
                or stripped.startswith("This")
                or stripped.startswith("In ")
                or stripped.startswith("On ")
            ):
                continue

            clean_lines.append(line)

        code = "\n".join(clean_lines)

        # Fix blocking plots
        code = code.replace("plt.show()", "print('Plot generated')")

        # Limit output size
        code = code.replace("print(knn.predict(X))", "print(knn.predict(X[:5]))")
        code = code.replace("print(kmeans.predict(X))", "print(kmeans.predict(X[:5]))")

        return code.strip()

    except:
        return "print('API unavailable')"


# -------- EXECUTION --------
def execute_code(code):
    try:
        with open("temp_code.py", "w", encoding="utf-8") as f:
            f.write(code)

        result = subprocess.run(
            ["python", "temp_code.py"],
            capture_output=True,
            text=True,
            timeout=15
        )

        output = result.stdout.strip()
        error = result.stderr.strip()

        final_output = output if output else error

        # -------- CLEAN NUMPY OUTPUT --------
        final_output = final_output.replace("np.int64(", "").replace(")", "")

        # -------- FORMAT OUTPUT --------
        final_output = final_output.replace(" K-means", "\nK-means")
        final_output = final_output.replace(" KNN", "\nKNN")

        return final_output.strip()

    except subprocess.TimeoutExpired:
        return "Execution stopped: Code took too long"

    except Exception as e:
        return str(e)


# -------- SUMMARIZER --------
def summarize_text(text, question):
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[{
                "role": "user",
                "content": f"""
Explain clearly in paragraph form.

No bullet points.
Simple explanation.

Question: {question}

Context:
{text}
"""
            }]
        )

        return response.choices[0].message.content.strip()

    except:
        return text[:500]


# -------- SEARCH --------
def search_tool_fn(query):
    try:
        results = search_tool.invoke({"query": query})
    except:
        return "Search failed", []

    docs = results.get("results", [])

    contents = []
    sources = []

    for r in docs[:3]:
        contents.append(r.get("content", ""))
        sources.append(r.get("url", ""))

    combined = "\n\n".join(contents)

    if not combined:
        return "No results found", []

    summary = summarize_text(combined, query)

    return summary, sources
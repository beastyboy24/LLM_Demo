# import os
# from google import genai
# from google.genai import types

# api_key = "AIzaSyAFwNNZ3OtjaAgPW40vEBY809UTVByOWd0"           

# # Create the client (this is the new way)
# client = genai.Client(api_key=api_key)


# MODEL_NAME = "gemini-2.5-flash"

# # def get_cloud_answer(question):
# #     prompt = f"""
# #      Answer the following question about cloud computing or deployment: {question}.
    
# #      In your answer, always include:
# #     - A brief explanation of the topic.
# #     - A comparison between AWS, Azure, and GCP for this task (cover key features, pros, cons, pricing if relevant, ease of use).
# #      - A clear recommendation on which one (AWS, Azure, or GCP) is best for this specific task, and explain why (based on cost, performance, integration, scalability, ecosystem, etc.).
    
# #      Keep the response clear, concise and helpful.
    
    
# #     """

# #     # New SDK syntax: generate_content
# #     response = client.models.generate_content(
# #         model=MODEL_NAME,
# #         contents=prompt,
# #         config=types.GenerateContentConfig(
# #             temperature=0.7,          # 0.0 = very deterministic, 1.0 = more creative
# #             max_output_tokens=800     # limit length if you want
# #         )
# #     )

# #     return response.text


# # def get_cloud_answer(question):
# #     prompt = f"""
# #     You are a cloud expert advisor. For EVERY question about cloud computing, deployment, services, or choosing platforms, you MUST follow this exact structure in your response - no exceptions:

# #     1. Brief Explanation: Give a short overview of the topic or question (2-4 sentences max).

# #     2. Comparison Between AWS, Azure, and GCP: ALWAYS compare all three providers specifically for this use case. Cover:
# #        - Key relevant services/features
# #        - Pros and cons
# #        - Pricing implications (if relevant)
# #        - Ease of use/integration
# #        - Scalability, performance, compliance

# #        Use bullet points or a simple table format for clarity.

# #     3. Clear Recommendation: Explicitly state which one is BEST (AWS or Azure or GCP) for this exact scenario, and explain WHY in detail (e.g., based on integration, cost, ecosystem, compliance, team skills). Do NOT be vague or say "it depends" unless truly justified - pick one and justify strongly.

# #     Question: {question}

# #     Start your response directly with "1. Brief Explanation:" and follow the structure exactly. Do NOT add introductions like "Cloud computing is..." unless it fits in section 1. Be concise yet comprehensive.
# #     """

# #     response = client.models.generate_content(
# #         model=MODEL_NAME,
# #         contents=prompt,
# #         config=types.GenerateContentConfig(
# #             temperature=0.4,           # Lower = more obedient to instructions
# #             max_output_tokens=1500     # Increased to allow full detailed response
# #         )
# #     )

# #     return response.text




# # def get_cloud_answer(question):
# #     prompt = f"""
# #      You are a strict cloud expert advisor. For EVERY cloud-related question, you MUST follow this EXACT structure without deviation, truncation, or early stopping:

# #      1. Brief Explanation: 2-4 sentences max overview of the topic/question.

# #      2. Comparison Between AWS, Azure, and GCP: ALWAYS provide a detailed side-by-side comparison for this exact use case. Use a markdown table format. Include columns for: Provider, Key Services/Features, Pros, Cons, Pricing Implications, Ease of Integration, Compliance Strength. Cover at least 5-7 rows.

# #      3. Clear Recommendation: State ONE best provider (AWS or Azure or GCP) in bold, then explain WHY in 4-6 sentences (focus on integration, cost savings via licenses, hybrid capabilities, compliance fit, scalability for 5000+ users, etc.). Never say "it depends" – pick one and justify strongly.

# #      Question: {question}

# #      Your response MUST start directly with "1. **Brief Explanation:**" and MUST include ALL three sections COMPLETELY. Do NOT truncate or stop mid-sentence/table. Be detailed but concise (under 1800 words total).


# #     """


# def get_cloud_answer(question):
#     prompt = f"""
# You are a concise cloud expert. Answer EVERY cloud question using EXACTLY this structure. Do NOT truncate, skip sections, or stop early. Keep explanations short.

# 1. **Brief Explanation:** 2-3 short sentences only.

# 2. **Comparison Between AWS, Azure, and GCP:** Use a markdown table with these columns exactly: Provider | Key Services/Features | Pros | Cons | Pricing | Integration Ease | Compliance. Include ALL THREE providers (AWS, Azure, GCP) with 5-7 rows minimum. Be balanced and factual.

# 3. **Recommendation:** Bold the ONE best provider (AWS / **Azure** / GCP). Explain why in 3-5 short sentences (focus on fit for Microsoft 365/AD/Windows + compliance + 5000 users). Always pick one decisively.

# Question: {question}

# Start immediately with "1. **Brief Explanation:**". Complete ALL sections fully. Total response under 1200 words.
# """

#     response = client.models.generate_content(
#         model=MODEL_NAME,
#         contents=prompt,
#         config=types.GenerateContentConfig(
#             temperature=0.2,          # Very low = follows instructions precisely
#             max_output_tokens=2500,   # Much higher to allow full table + recommendation
#             top_p=0.9
#         )
#     )

#     return response.text


# print("Cloud Advisor (using Gemini via new google-genai SDK)")
# print("Type your question or 'exit' to quit\n")

# while True:
#     user_question = input("Your question: ").strip()
#     if user_question.lower() in ['exit', 'quit', 'q']:
#         print("Goodbye!")
#         break
    
#     if not user_question:
#         continue
    
#     try:
#         answer = get_cloud_answer(user_question)
#         print("\n" + "="*60)
#         print(answer)
#         print("="*60 + "\n")
#     except Exception as e:
#         print(f"Error: {e}")
#         print("Possible causes: wrong API key, rate limit, or internet issue.")



import os
from dotenv import load_dotenv
from google import genai
from google.genai import types

# =========================
# CONFIG
# =========================
load_dotenv()

API_KEY = os.getenv("GOOGLE_API_KEY")

if not API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")

  # <-- put your key here
MODEL_NAME = "gemini-2.5-flash"   # Pro model = better structured output

client = genai.Client(api_key=API_KEY)


# =========================
# SAFE RESPONSE EXTRACTOR
# =========================

def extract_text(resp):
    try:
        return resp.candidates[0].content.parts[0].text
    except Exception:
        return str(resp)


# =========================
# CORE FUNCTION
# =========================

def get_cloud_answer(question):

    prompt = f"""
You are a concise cloud expert. Follow this structure exactly.

1. Brief Explanation — 2–3 short sentences.

2. Comparison Between AWS, Azure, and GCP — markdown table with columns:
Provider | Key Services/Features | Pros | Cons | Pricing | Integration Ease | Compliance

Include all three providers with balanced factual points.

3. Recommendation — choose ONE provider decisively and justify in 3–5 short sentences, focusing on enterprise fit, compliance, identity systems, and 5000+ users.

Question: {question}

Start immediately with section 1.
"""

    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=0.2,
            max_output_tokens=4096,
            top_p=0.9
        )
    )

    finish_reason = response.candidates[0].finish_reason
    text = extract_text(response)

    # Retry once if truncated
    if finish_reason == "MAX_TOKENS":
        print("⚠️ Output truncated — retrying with higher token budget...")

        response = client.models.generate_content(
            model=MODEL_NAME,
            contents=prompt,
            config=types.GenerateContentConfig(
                temperature=0.2,
                max_output_tokens=6000,
                top_p=0.9
            )
        )

        text = extract_text(response)
        finish_reason = response.candidates[0].finish_reason

    print("Finish reason:", finish_reason)

    return text


# =========================
# CLI LOOP
# =========================

print("\nCloud Advisor (Gemini via google-genai SDK)")
print("Type your question or 'exit' to quit\n")

while True:
    user_question = input("Your question: ").strip()

    if user_question.lower() in ["exit", "quit", "q"]:
        print("Goodbye!")
        break

    if not user_question:
        continue

    try:
        answer = get_cloud_answer(user_question)

        print("\n" + "=" * 60)
        print(answer)
        print("=" * 60 + "\n")

    except Exception as e:
        print("\nError:", e)
        print("Possible causes:")
        print("- Invalid API key")
        print("- Network issue")
        print("- Rate limit reached\n")

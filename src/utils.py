def make_prompt(text):
    prompt = f"""
You are a support message classifier.

Classify the user message into:
- category: one of [support, sales, bug]
- sentiment: one of [positive, neutral, negative]

categories descriptions:
- support: questions, complaints, refunds, delivery issues
- sales: pricing, availability, promotions, product quality
- bug: application crashes, errors, technical malfunctions

Return ONLY valid JSON in the following format:
{{
  "category": "...",
  "sentiment": "..."
}}

User message:
"{text}"
"""
    return prompt
# openai_call.py — Send retrieved context + query to OpenAI and return the answer.

import openai


def build_prompt(query, context_paragraphs):
    """Format the context paragraphs and question into a single prompt string."""
    context_text = ""
    for i, para in enumerate(context_paragraphs):
        context_text += f"[{i+1}] {para}\n\n"

    prompt = (
        "You are a helpful assistant. Use only the context below to answer the question.\n\n"
        "Context:\n"
        + context_text
        + f"Question: {query}\n\n"
        + "Answer concisely using only the context above."
    )
    return prompt


def ask_openai(query, context_paragraphs, api_key):
    """Send query + context to GPT and return the response text."""
    if not api_key:
        return None

    try:
        client = openai.OpenAI(api_key=api_key)
        prompt = build_prompt(query, context_paragraphs)

        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ]
        )

        return response.choices[0].message.content

    except Exception as e:
        print(f"  [!] OpenAI API error: {e}")
        return None

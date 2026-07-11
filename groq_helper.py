import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def summarize_paper(text):
    prompt = f"""You are a strict research paper analyst. Your job is to ONLY extract and summarize information that is EXPLICITLY present in the research paper provided below.

STRICT RULES:
- Do NOT add any information from your own knowledge
- Do NOT make assumptions or inferences beyond what is written
- Do NOT hallucinate or generate content not present in the paper
- If a section is not clearly mentioned in the paper, write "Not explicitly mentioned in the paper"
- Only use information directly stated in the paper text below
- Stay strictly factual to the source document
- Every section must be detailed and well explained — minimum 4-5 sentences per section

Provide a structured summary with these sections:

1. **Research Objective** - Explain in detail what the paper aims to achieve and why
2. **Methodology Used** - Explain every method, technique, dataset used in detail
3. **Key Findings** - Explain every important result with proper detail
4. **Limitations** - Explain every limitation mentioned by authors in detail
5. **Future Scope** - Explain every future direction suggested by authors in detail
6. **Executive Summary** - A comprehensive 6-8 sentence overview of the entire paper

Research Paper:
{text[:8000]}

Remember: Stick strictly to the content above. Do not add outside information. Be detailed."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=3000,
        temperature=0,
    )
    return response.choices[0].message.content


def explore_topic(topic, papers_data, generate_draft=False):
    papers_text = ""
    for i, paper in enumerate(papers_data[:10]):
        abstract = paper.get('abstract') or 'No abstract available'
        papers_text += f"\nPaper {i+1}: {paper.get('title', '')}\nAbstract: {abstract[:500]}\n"

    prompt = f"""You are a strict research analyst. Analyze ONLY the abstracts provided below about "{topic}".

STRICT RULES:
- Only use information from abstracts below
- Do NOT add outside knowledge
- No hallucination

1. **Research Overview**
Write a detailed paragraph (8-10 sentences) covering all key aspects of this research area based on the abstracts.

2. **Common Approaches Used**
Write bullet points. Each bullet: 2-3 sentences explaining the approach in detail, ending with (Paper X).

3. **Major Findings**
Write bullet points. Each bullet: 2-3 sentences explaining the finding and why it matters, ending with (Paper X).

4. **Current Challenges**
Write bullet points. Each bullet: 2-3 sentences explaining the challenge and its impact, ending with (Paper X).

5. **Research Gaps**
Write bullet points. Each bullet: 2-3 sentences explaining the gap and why it needs research, ending with (Paper X).

6. **Recommended Papers**
Top 3 papers — 3-4 sentences each explaining their unique contribution.

Papers:
{papers_text}"""

    if generate_draft:
        prompt += """

7. **Research Paper Draft**
Using ONLY the information from the abstracts above, write a complete and detailed structured research paper draft:

**Abstract** (150-200 words)
**Introduction** (300-400 words)
**Literature Review** (400-500 words) - mention each paper's contribution
**Methodology** (200-300 words)
**Expected Results** (150-200 words)
**Conclusion** (200-250 words)
**References** - list all papers used"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=4000,
        temperature=0,
    )
    return response.choices[0].message.content
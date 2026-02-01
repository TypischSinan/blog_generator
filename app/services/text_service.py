import httpx
from groq import Groq
from openai import OpenAI
from typing import List, Optional
from app.core.config import settings
from app.core.storage import get_all_articles

class TextService:
    def __init__(self):
        self.provider = settings.LLM_PROVIDER.lower()
        if self.provider == "groq":
            self.client = Groq(api_key=settings.GROQ_API_KEY)
            self.model = settings.GROQ_MODEL
        else:
            self.client = OpenAI(api_key=settings.OPENAI_API_KEY)
            self.model = settings.OPENAI_MODEL

    def generate_article(self, topic: str, external_sources: List[dict] = None) -> dict:
        """
        Generates a blog article in Markdown format with organic external linking.
        """
        sources_context = ""
        if external_sources:
            sources_context = "Relevant external sources for context and linking:\n"
            for s in external_sources:
                sources_context += f"- Title: '{s['title']}' | Link: {s['href']} | Summary: {s['body'][:200]}...\n"
        
        prompt = f"""
        Write a high-quality blog article about '{topic}' in {settings.LANGUAGE}.
        The article should be {settings.ARTICLE_LENGTH} long.
        
        Requirements:
        1. Format the output in Markdown.
        2. Use bold text for key concepts.
        3. Include a table if relevant to the data.
        4. Use a professional and engaging tone.
        5. Structure: H1 Title, Introduction, H2 Subheadings, Conclusion.
        6. **Subtle External Linking (STRICTLY MINIMUM {settings.MIN_EXTERNAL_LINKS} LINKS)**: 
           ---
           Context Sources:
           {sources_context}
           ---
           - Integrate **at least {settings.MIN_EXTERNAL_LINKS} relevant links** from the context above **directly into the text on keywords**.
           - Use Markdown: [Key Word or Phrase](URL). 
           - **STRICT RULE**: USE ONLY THE URLs PROVIDED IN THE CONTEXT SOURCES. 
           - **STRICT RULE**: NEVER use '#' or fake URLs. If a link isn't in the context, do not link.
           - **CRITICAL**: The link should be part of a normal sentence. 
           - **CRITICAL**: The text of the link should simply be the topic-related word(s) as if it were a Wikipedia link.
           - DO NOT mention magazine names (e.g., 'Spiegel', 'Focus') in the link text.
           - Weave the links into the most relevant passages throughout the article.
        7. If relevant, mention that this is part of our series on {settings.BASE_THEME}.
        
        Output format:
        TITLE: [The Title]
        CONTENT: [The full Markdown content with subtle keyword links]
        KEYWORDS: [EXACTLY 10 highly descriptive, visual keywords or short phrases separated by commas. Focus on physical objects, lighting, and atmosphere for a cinematic image. **STRICTLY NO TEXT, NO LABELS, NO SIGNS, NO TYPOGRAPHY.**]
        """
        
        if self.provider == "groq":
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
            )
        else:
            completion = self.client.chat.completions.create(
                model=self.model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0.7,
            )
            
        response_text = completion.choices[0].message.content
        
        # Simple parsing logic
        try:
            title = response_text.split("TITLE:")[1].split("CONTENT:")[0].strip()
            content = response_text.split("CONTENT:")[1].split("KEYWORDS:")[0].strip()
            # Clean keywords from markdown artifacts like ** and *
            raw_keywords = response_text.split("KEYWORDS:")[1].strip().split(",")
            keywords = [k.strip().replace("**", "").replace("*", "").strip() for k in raw_keywords if k.strip()]
        except Exception:
            # Fallback if parsing fails
            title = f"Article about {topic}"
            content = response_text
            keywords = [topic]
            
        return {
            "title": title,
            "content": content,
            "keywords": keywords,
            "model": self.model
        }

text_service = TextService()

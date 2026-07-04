import json

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate


class EntityExtractor:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0
        )

        self.prompt = ChatPromptTemplate.from_template("""
You are an expert Knowledge Graph Builder.

Your task is to extract entities and relationships from the given text.

Return ONLY valid JSON.

Format:

{
    "entities": [
        {
            "name": "Spotify",
            "type": "Application"
        },
        {
            "name": "PostgreSQL",
            "type": "Database"
        }
    ],
    "relationships": [
        {
            "source": "Spotify",
            "target": "PostgreSQL",
            "relation": "USES"
        }
    ]
}

Text:
{text}
""")

    def extract(self, text):

        chain = self.prompt | self.llm

        response = chain.invoke({
            "text": text
        })

        try:
            return json.loads(response.content)

        except Exception:

            print("\n⚠️ LLM returned invalid JSON.\n")
            print(response.content)

            return {
                "entities": [],
                "relationships": []
            }
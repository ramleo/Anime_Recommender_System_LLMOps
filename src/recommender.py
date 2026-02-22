from langchain_classic.chains import create_retrieval_chain
from langchain_classic.chains.combine_documents import create_stuff_documents_chain
from src.prompt_template import get_anime_prompt
from langchain_groq import ChatGroq


class AnimeRecommender:
    def __init__(self, retriever, api_key: str, model_name: str):
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)
        self.prompt = get_anime_prompt()

        print("\nCreating stuff documents...\n")
        self.stuff_docs = create_stuff_documents_chain(self.llm, self.prompt)

        print("\nCreating retrieval chain...\n")
        self.qa_chain = create_retrieval_chain(retriever, self.stuff_docs)


    def get_recommendation(self, query: str):
        print("Invoking chain...")
        result = self.qa_chain.invoke({"input": query})
        
        print("\ngetting recommendation...\n")
        # print(result)

        if result["answer"]:
            print("Recommendation provided.")
            return result["answer"]





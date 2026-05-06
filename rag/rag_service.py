"""
总结服务类：用户提问，搜索参考资料，将提问和参考资料提交给模型，让模型总结回复
"""
from langchain_core.documents import Document
from langchain_core.output_parsers import StrOutputParser
from rag.vector_store import VectorStoreService
from utils.prompt_loader import load_rag_prompts
from langchain_core.prompts import PromptTemplate
from model.factory import chat_model


# 工具并不是直接返回的答案，而是总结回复，后续会作为agent的工具去使用
def print_prompt(prompt):
    print("="*20)
    print(prompt.to_string())
    print("="*20)
    print("### 模型回答")
    return prompt


class RagSummarizeService(object):
    def __init__(self):
        # 私有属性
        self.vector_store = VectorStoreService()
        self.retriever = self.vector_store.get_retriever()
        self.prompt_text = load_rag_prompts()  # 加载提示词
        self.prompt_template = PromptTemplate.from_template(self.prompt_text)  # 构建提示词模板
        self.model = chat_model
        self.chain = self._init_chain()

    def _init_chain(self):
        chain = self.prompt_template | print_prompt | self.model | StrOutputParser()
        return chain

    def retriever_docs(self, query: str) -> list[Document]:
        return self.retriever.invoke(query)

    def rag_summarize(self, query: str) -> str:

        context_docs = self.retriever_docs(query)

        context = ""
        counter = 0
        for doc in context_docs:
            counter += 1
            context += f"【参考资料{counter}】: 参考资料：{doc.page_content} | 参考元数据：{doc.metadata}\n"

        return self.chain.invoke(
            {
                "input": query,
                "context": context,
            }
        )


# if __name__ == '__main__':
#     rag = RagSummarizeService()
#
#     print(rag.rag_summarize("小户型适合哪些扫地机器人"))
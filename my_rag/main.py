

"""第1步：搭建骨架 + mock资料库"""
DATABASE = [
    # TODO: 补充完整mock资料库
]


"""第2步：实现文本分块（chunking）"""
def chunk_text(text: str, chunk_size: int, overlap: int) -> list[str]:
    # TODO: 实现文本分块逻辑
    pass



"""第3步：实现向量化 + 余弦相似度"""
def embed(text: str) -> list[float]:
    # TODO: 实现文本向量化
    pass


def cosine_similarity(query: list[float], retrived_doc: list[float]) -> float:
    # TODO: 实现余弦相似度计算
    pass


"""第4步：实现Top-K检索器"""
def retrieve(query: str, top_k: int) -> list[dict]:
    # TODO: 实现检索逻辑
    pass


"""第5步：组装Prompt模板（上下文增强）"""
def build_prompt(query: str, retrieved_docs: list[dict]) -> str:
    # TODO: 实现prompt组装逻辑
    pass


"""第6步：（可选）接入本地LLM生成"""
def generate(prompt: str) -> str:
    # TODO: 实现本地大模型生成链路
    pass




if __name__ == "__main__":
    pass
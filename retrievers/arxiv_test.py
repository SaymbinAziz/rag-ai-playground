from langchain_community.retrievers import ArxivRetriever

retriever = ArxivRetriever(
    # We set load_max_docs to 2 to limit the number of papers retrieved from Arxiv.
   # load_max_docs=2,
    # We set load_all_available_meta to True to ensure we get all metadata fields for each paper.   
    load_max_docs=5,
    load_all_available_meta=True
)

docs = retriever.invoke("large language models")

for i, doc in enumerate(docs):
    print(f"\nResult {i+1}")
    print("Title:", doc.metadata.get("Title"))
    print("Authors:", doc.metadata.get("Authors"))
    print("Summary:", doc.page_content)


"""
======================================================
ACTUAL OUTPUT — What you will see when you run this code
ACTUAL OUTPUT — Jab aap yeh code chalayenge toh yeh dikhega
======================================================

Result 1
Title: Enhancing Human-Like Responses in Large Language Models
Authors: Ethem Yağız Çalık, Talha Rüzgar Akkuş
Summary: This paper explores the advancements in making large language models (LLMs) more
human-like. We focus on techniques that enhance natural language understanding, conversational
coherence, and emotional intelligence in AI systems. The study evaluates various approaches,
including fine-tuning with diverse datasets, incorporating psychological principles, and designing
models that better mimic human reasoning patterns. Our findings demonstrate that these enhancements
not only improve user interactions but also open new possibilities for AI applications across
different domains. Future work will address the ethical implications and potential biases introduced
by these human-like attributes.

Result 2
Title: Is Self-knowledge and Action Consistent or Not: Investigating Large Language Model's Personality
Authors: Yiming Ai, Zhiwei He, Ziyin Zhang, Wenhong Zhu, Hongkun Hao, Kai Yu, Lingjun Chen, Rui Wang
Summary: In this study, we delve into the validity of conventional personality questionnaires in
capturing the human-like personality traits of Large Language Models (LLMs). Our objective is to
assess the congruence between the personality traits LLMs claim to possess and their demonstrated
tendencies in real-world scenarios. By conducting an extensive examination of LLM outputs against
observed human response patterns, we aim to understand the disjunction between self-knowledge
and action in LLMs.

Result 3
Title: Large Language Models Lack Understanding of Character Composition of Words
Authors: Andrew Shin, Kunitake Kaneko
Summary: Large language models (LLMs) have demonstrated remarkable performances on a wide range
of natural language tasks. Yet, LLMs' successes have been largely restricted to tasks concerning
words, sentences, or documents, and it remains questionable how much they understand the minimal
units of text, namely characters. In this paper, we examine contemporary LLMs regarding their
ability to understand character composition of words, and show that most of them fail to reliably
carry out even the simple tasks that can be handled by humans with perfection.
======================================================
"""
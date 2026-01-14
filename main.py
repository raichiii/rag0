import os
import logging
from omegaconf import DictConfig
import hydra
import ollama
from retriever import Retriever
from prompt_template import PromptTemplate


@hydra.main(config_path="conf", config_name="config", version_base=None)
def main(cfg: DictConfig):
    retriever = Retriever(
        information_txt_path=cfg.information_txt_path,
        n_character_limit=cfg.n_character_limit
    )
    while True:
        query = input("Question: ")
        if not query: continue
        if query.lower() in ["exit", "quit"]:
            print("Bye.")
            return
        contexts = retriever.retrieve(query=query, top_k=cfg.retrieval_top_k)
        context = "\n".join(contexts)
        prompt = PromptTemplate(
            question=query,
            context=context,
            n_answer_character_limit=cfg.n_character_limit_answer,
        ).get_prompt()
        print("=== Prompt ===")
        print(prompt)
        print("=== Response ===")
        stream = ollama.generate(
            model=os.environ["OLLAMA_MODEL_MAIN"],
            prompt=prompt,
            stream=True,
        )
        for chunk in stream:
            c = chunk["response"]
            print(c, end="", flush=True)

        print()

if __name__ == "__main__":
    main()

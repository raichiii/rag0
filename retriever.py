import os
import logging
import h5py
from tqdm import tqdm
import numpy as np
import ollama


logger = logging.getLogger(__name__)

class Retriever:
    def __init__(self, information_txt_path, n_character_limit=512):
        self.information_txt_path = information_txt_path
        self.n_character_limit = n_character_limit
        texts = open(self.information_txt_path, "r", encoding="utf-8").read().splitlines()
        self.texts = list(filter(lambda line: 0 < len(line.strip()), texts))
        with h5py.File(information_txt_path + ".hdf5", "a") as f:
            texts_to_be_embedded = [text for text in self.texts if text not in f]
            if len(texts_to_be_embedded):
                logger.info(f"Ollama {os.environ['OLLAMA_MODEL_ENCODER']} model is embedding information texts...")
                for text in tqdm(texts_to_be_embedded):
                    text = text[: self.n_character_limit]
                    embedding = self.__embed_text(text=text)
                    f.create_dataset(text, data=embedding)

            embeddings = [f[text][:] for text in self.texts]

        self.embeddings = np.array(embeddings)
        self.embedding_sizes = np.sqrt(np.square(self.embeddings).sum(axis=1))

    def __embed_text(self, text):
        response = ollama.embeddings(
            model=os.environ["OLLAMA_MODEL_ENCODER"],
            prompt=text
        )
        return np.array(response["embedding"])

    def retrieve(self, query, top_k):
        query_embedding = self.__embed_text(text=query)
        query_embedding_size = np.sqrt(np.square(query_embedding).sum())
        similarities = self.embeddings @ query_embedding / (self.embedding_sizes * query_embedding_size)
        top_indices = np.argsort(similarities)[::-1][:top_k]
        return [self.texts[i] for i in top_indices]

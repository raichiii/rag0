class PromptTemplate:
    def __init__(self, question, context, n_answer_character_limit=-1):
        self.question = question
        self.context = context
        self.n_answer_character_limit = n_answer_character_limit

    def get_prompt(self):
        n_answer_character_limit_str = (
            f"{self.n_answer_character_limit}文字以内で回答してください。"
            if 0 < self.n_answer_character_limit
            else ""
        )
        return f"""\
あなたは以下の情報を知っています。
{self.context}

以上の情報に基づいて、以下の質問に回答して下さい。{n_answer_character_limit_str}
{self.question}
"""

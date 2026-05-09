# llm_demo.py LLM集成基础演示
class SimpleLLM:
    def __init__(self):
        self.name = "LLM Integration Demo"

    def chat(self, prompt):
        resp = f"LLM Response:\nQuestion: {prompt}\nAnswer: This demo shows how to integrate large language model into application."
        return resp

if __name__ == "__main__":
    llm = SimpleLLM()
    question = "What is mathematical modeling?"
    print(llm.chat(question))

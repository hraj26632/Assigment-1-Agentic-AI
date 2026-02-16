from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

class AnswerAgent:
    def __init__(self):
        # Using a smaller model for faster local execution
        model_name = "google/flan-t5-base" 
        print(f"Loading Answer Agent model: {model_name}...")
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

    def generate_answer(self, query, context):
        """
        Generates an answer based on the query and retrieved context.
        """
        prompt = f"""
        Use the following pieces of context to answer the question at the end. If you don't know the answer, just say that you don't know, don't try to make up an answer.
        
        Context:
        {context}
        
        Question:
        {query}
        
        Answer:
        """
        
        inputs = self.tokenizer(prompt, return_tensors="pt", max_length=1024, truncation=True)
        outputs = self.model.generate(**inputs, max_length=512)
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)

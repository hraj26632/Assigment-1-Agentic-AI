import logging
import traceback

class RevisionAgent:
    def __init__(self, answer_agent):
        self.answer_agent = answer_agent

    def revise(self, query, context, original_answer, feedback):
        """
        Revises the answer based on critic feedback.
        """
        print(f"Revising answer due to feedback: {feedback}")
        
        # In a real system, we would feed the feedback back into the LLM.
        # Here, we will try to re-prompt with the feedback.
        
        prompt = f"""
        Context:
        {context}
        
        Question:
        {query}
        
        Previous Answer:
        {original_answer}
        
        Critique:
        {feedback}
        
        Please provide a BETTER answer that addresses the critique.
        """
        
        # We can reuse the AnswerAgent's generator if exposed, or just use the same pipeline logic.
        # Since I passed answer_agent instance, I can assume it has the generator.
        
        try:
             # Using the answer_agent's method directly
             return self.answer_agent.generate_answer(query, prompt) 
        except Exception as e:
            print(f"Error during revision: {e}")
            return original_answer # Fallback

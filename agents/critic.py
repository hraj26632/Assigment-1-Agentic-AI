class CriticAgent:
    def __init__(self):
        pass

    def evaluate(self, query, context, answer):
        """
        Evaluates the answer based on relevance, grounding, and completeness.
        Returns a score (0-10) and feedback.
        """
        score = 0
        feedback = []

        # 1. Grounding check (Hallucination check)
        # Check if keywords from answer appear in context
        answer_words = set(answer.lower().split())
        context_words = set(context.lower().split())
        overlap = answer_words.intersection(context_words)
        
        if len(overlap) / len(answer_words) > 0.5:
            score += 4
        else:
            feedback.append("Answer may be hallucinated or not grounded in context.")
            
        # 2. Relevance check
        # Check if answer addresses the query (simple keyword match)
        query_words = set(query.lower().split())
        if any(word in answer.lower() for word in query_words):
            score += 3
        else:
            feedback.append("Answer might not directly address the query.")
            
        # 3. Completeness check
        if len(answer.split()) > 10: # Arbitrary length check
            score += 3
        else:
            feedback.append("Answer seems too brief.")

        # Cap score
        score = min(score, 10)
        
        return {
            "score": score,
            "feedback": "; ".join(feedback) if feedback else "Good answer."
        }

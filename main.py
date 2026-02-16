import os
import argparse
from utils.pdf_processor import extract_text_from_pdf, chunk_text
from utils.vector_store import VectorStore
from agents.planner import PlannerAgent
from agents.retriever import RetrievalAgent
from agents.answerer import AnswerAgent
from agents.critic import CriticAgent
from agents.reviser import RevisionAgent
import config

def main():
    parser = argparse.ArgumentParser(description="Multi-Agent RAG System")
    parser.add_argument("--pdf", type=str, help="Path to historical PDF document")
    parser.add_argument("--query", type=str, help="Query to ask")
    parser.add_argument("--test", action="store_true", help="Run test cases")
    args = parser.parse_args()

    # Initialize Components
    print("Initializing System...")
    vector_store = VectorStore()
    
    # Load PDF if provided and not already indexed (or force update)
    if args.pdf:
        print(f"Processing {args.pdf}...")
        text = extract_text_from_pdf(args.pdf)
        if text:
            chunks = chunk_text(text, chunk_size=config.CHUNK_SIZE, overlap=config.CHUNK_OVERLAP)
            vector_store.add_documents(chunks)
        else:
            print("Failed to extract text from PDF.")
            return

    # Initialize Agents
    planner = PlannerAgent()
    retriever = RetrievalAgent(vector_store)
    answerer = AnswerAgent()
    critic = CriticAgent()
    reviser = RevisionAgent(answerer)

    def process_query(user_query):
        print("\n" + "="*50)
        print(f"User Query: {user_query}")
        
        # 1. Planner
        complexity = planner.detect_complexity(user_query)
        subtasks = planner.generate_subtasks(user_query)
        print(f"Detected Complexity: {complexity}")
        print(f"Subtasks: {subtasks}")
        
        final_answer = ""
        
        for i, task in enumerate(subtasks):
            print(f"\nProcessing Subtask {i+1}: {task}")
            
            # 2. Retriever
            retrieval_result = retriever.retrieve(task, k=config.TOP_K_RETRIEVAL)
            context = "\n".join(retrieval_result['results'])
            scores = retrieval_result['scores']
            
            print(f"Retrieved Sources: {len(retrieval_result['results'])}")
            print(f"Similarity Scores: {scores}")
            
            if not scores:
                print("No documents retrieved.")
                final_answer += f"Subtask {i+1}: Could not retrieve information.\n"
                continue
            
            # FAISS L2 distance: Lower is better. 
            # If the closest match is far away, we have low confidence.
            # 1.5 is an arbitrary threshold for normalized vectors (0-2 range).
            min_score = min(scores)
            if min_score > 1.2:
                print(f"Low Confidence Retrieval (Score: {min_score}). Requesting Refinement...")
                final_answer += f"Subtask {i+1}: Low confidence in source material. Answer may be inaccurate.\n"
                # In a full agentic loop, we might ask the Planner to rephrase the query.
                context += "\n[WARNING: Low confidence in these retrieved snippets.]"

            # 3. Answerer
            initial_answer = answerer.generate_answer(task, context)
            print(f"Initial Answer: {initial_answer}")
            
            # 4. Critic
            critique = critic.evaluate(task, context, initial_answer)
            print(f"Critic Score: {critique['score']}")
            
            current_answer = initial_answer
            
            # 5. Reviser (Loop)
            if critique['score'] < config.CRITIC_PASS_SCORE:
                print("Score too low. Revising...")
                for attempt in range(config.MAX_REVISION_LOOPS):
                    current_answer = reviser.revise(task, context, current_answer, critique['feedback'])
                    critique = critic.evaluate(task, context, current_answer)
                    print(f"Revised Answer (Attempt {attempt+1}): {current_answer}")
                    print(f"New Score: {critique['score']}")
                    if critique['score'] >= config.CRITIC_PASS_SCORE:
                        break
            
            final_answer += f"Subtask {i+1} Answer: {current_answer}\n"

        print("\nFinal Answer:\n" + final_answer)

    if args.test:
        test_queries = [
            "What is the main theme of this document?",
            "Compare the viewpoints mentioned in the text.",
            "What does this document say about the internet?" # Low confidence expected
        ]
        for q in test_queries:
            process_query(q)
    elif args.query:
        process_query(args.query)
    else:
        print("Please provide --pdf and/or --query, or check --help.")

if __name__ == "__main__":
    main()

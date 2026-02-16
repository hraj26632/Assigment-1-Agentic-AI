# Multi-Agent RAG System for Historical Document Analysis

## Problem Statement
Historical documents are often complex, long, and require contextual understanding of eras and archaic language. Standard RAG systems often fail to capture this nuance or hallucinate when information is missing. This project builds a Multi-Agent RAG system to robustly analyze such documents offline.

## Motivation
To demonstrate the power of agentic workflows (Planning, Retrieval, Generation, Critique, Revision) in improving the accuracy and depth of answers for domain-specific queries without relying on expensive external APIs.

## Architecture
The system follows a sequential agentic workflow:
1.  **User**: Submits a query and a PDF.
2.  **Planner Agent**: Analyzes query complexity and splits it into subtasks.
3.  **Retrieval Agent**: Retrieves relevant chunks using FAISS and Sentence Transformers. It includes **Era Detection**, **Keyword Expansion**, and **Entity Extraction** to improve relevance.
4.  **Answer Generation Agent**: Generates an initial answer using a local T5 model (`google/flan-t5-base`).
5.  **Critic Agent**: Evaluates the answer for relevance, grounding, and completeness.
6.  **Revision Agent**: Refines the answer if the critique score is low.
7.  **Final Answer**: The aggregated result is presented to the user.

## Tools Used
-   **Python**: Core language.
-   **LangChain & PyPDF2**: Document processing and text splitting.
-   **Sentence-Transformers**: `all-MiniLM-L6-v2` for embeddings.
-   **FAISS**: Efficient vector similarity search.
-   **Transformers (Hugging Face)**: `google/flan-t5-base` for local LLM inference.
-   **ReportLab**: For generating test data.

## Implementation Steps
1.  **PDF/Text Processing**: Text extraction and recursive chunking.
2.  **Vector Store**: Indexing chunks with FAISS.
3.  **Agent Development**: Implementing logic for each agent class.
4.  **Orchestration**: Integrating agents into a pipeline in `main.py`.
5.  **Testing**: verifying with simple, complex, and low-confidence queries.

## Example Queries
-   *Simple*: "What is the main theme of this document?"
-   *Complex*: "Compare the viewpoints mentioned in the text."
-   *Low Confidence*: "What does this document say about the internet?" (Demonstrates robustness against hallucination).

## Limitations
-   **Model Size vs. Performance**: Uses `flan-t5-base` for speed, which limits reasoning capability compared to larger models.
-   **Context Window**: Limited by the max input length of the local model (512 tokens).
-   **Inference Speed**: CPU inference can be slow for revision loops.

## Future Improvements
-   Integrate a quantized Llama 3 or Mistral model for better reasoning.
-   Implement a graph-based knowledge store (Knowledge Graph) for better entity relationship tracking.
-   Add a UI using Streamlit.

## How to Run
1.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
2.  Run with a PDF:
    ```bash
    python main.py --pdf your_document.pdf --query "Your query here"
    ```
3.  Run Test Suite:
    ```bash
    python create_test_pdf.py
    python main.py --pdf dummy_policy.pdf --test
    ```

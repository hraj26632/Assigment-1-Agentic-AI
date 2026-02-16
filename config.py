import os

# Paths
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
VECTOR_STORE_PATH = os.path.join(DATA_DIR, 'faiss_index')

# Model Settings
EMBEDDING_MODEL_NAME = 'all-MiniLM-L6-v2'
LLM_MODEL_NAME = 'google/flan-t5-large' # Or 'LaMini-Flan-T5-248M' for faster local execution

# Retrieval Settings
CHUNK_SIZE = 500
CHUNK_OVERLAP = 100
SIMILARITY_THRESHOLD = 0.3 # Threshold for "Low Confidence" detection
TOP_K_RETRIEVAL = 3

# Agent Settings
MAX_REVISION_LOOPS = 2
CRITIC_PASS_SCORE = 7.0

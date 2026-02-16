from utils.vector_store import VectorStore
import re

class RetrievalAgent:
    def __init__(self, vector_store: VectorStore):
        self.vector_store = vector_store

    def detect_era(self, query):
        """
        Detects historical eras in the query.
        """
        eras = {
            "Colonial era": ["colonial", "british raj", "empire", "18th century", "19th century"],
            "World War period": ["world war", "ww1", "ww2", "1914", "1918", "1939", "1945"],
            "Post-independence": ["independence", "1947", "post-1947", "modern india", "republic"]
        }
        
        detected_eras = []
        for era, keywords in eras.items():
            if any(keyword in query.lower() for keyword in keywords):
                detected_eras.append(era)
        return detected_eras

    def expand_keywords(self, query):
        """
        Expands keywords for better retrieval.
        """
        expansion_map = {
            "political ideas": ["ideology", "governance philosophy", "reform movements", "sovereignty"],
            "economic": ["trade", "commerce", "taxation", "revenue", "fiscal"],
            "social": ["caste", "reform", "women", "education", "religion"]
        }
        
        expanded_query = query
        for key, related_terms in expansion_map.items():
            if key in query.lower():
                expanded_query += " " + " ".join(related_terms)
        
        return expanded_query

    def extract_entities(self, query):
        """
        Basic entity extraction using regex/keywords.
        """
        entities = {
            "Leaders": ["gandhi", "nehru", "ambedkar", "lincoln", "washington"],
            "Countries": ["india", "uk", "usa", "britain", "germany"],
            "Movements": ["quit india", "non-cooperation", "civil disobedience", "freedom struggle"]
        }
        
        extracted = {}
        for category, names in entities.items():
            found = [name for name in names if name in query.lower()]
            if found:
                extracted[category] = found
        
        # Regex for years
        years = re.findall(r'\b\d{4}\b', query)
        if years:
            extracted["Years"] = years
            
        return extracted

    def retrieve(self, query, k=3):
        """
        Retrieves documents based on query, with enhancements.
        """
        # 1. Detect Era
        eras = self.detect_era(query)
        era_context = " ".join(eras) if eras else ""
        
        # 2. Expand Keywords
        expanded_query = self.expand_keywords(query)
        
        # 3. Combine for search
        final_query = f"{expanded_query} {era_context}"
        
        print(f"Original Query: {query}")
        print(f"Expanded Query: {final_query}")
        
        results, scores = self.vector_store.search(final_query, k=k)
        
        return {
            "results": results,
            "scores": scores,
            "detected_eras": eras,
            "extracted_entities": self.extract_entities(query)
        }

class PlannerAgent:
    def __init__(self):
        pass

    def detect_complexity(self, query):
        """
        Determines if a query is complex based on keywords.
        """
        complex_keywords = ["compare", "difference", "contrast", "relationship", "impact", "cause", "effect", "vs", "versus"]
        if any(keyword in query.lower() for keyword in complex_keywords):
            return "Complex"
        return "Simple"

    def generate_subtasks(self, query):
        """
        Splits a complex query into subtasks.
        Simple logic for demonstration: splits by 'and', 'vs', etc.
        """
        complexity = self.detect_complexity(query)
        subtasks = []
        
        if complexity == "Complex":
            # Heuristic splitting
            if "compare" in query.lower() or "vs" in query.lower():
                parts = query.replace("compare", "").replace("Compare", "").split("and")
                if len(parts) >= 2:
                    subtasks.append(f"Retrieve info about {parts[0].strip()}")
                    subtasks.append(f"Retrieve info about {parts[1].strip()}")
                    subtasks.append(f"Compare {parts[0].strip()} and {parts[1].strip()}")
                else:
                    subtasks.append(query) # Fallback
            else:
                 subtasks.append(query)
        else:
            subtasks.append(query)
            
        return subtasks

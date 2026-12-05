"""Curated starter role catalogue. Extend this dataset for your capstone evaluation."""
ROLE_CATALOG = {
    "AI Project Manager": {
        "skills": [
            {"name": "Generative AI fundamentals", "priority": "High", "category": "AI"},
            {"name": "LLM concepts", "priority": "High", "category": "AI"},
            {"name": "Prompt engineering", "priority": "High", "category": "AI"},
            {"name": "AI use-case evaluation", "priority": "High", "category": "Product"},
            {"name": "Python fundamentals", "priority": "Medium", "category": "Engineering"},
            {"name": "Retrieval-Augmented Generation (RAG)", "priority": "Medium", "category": "AI"},
            {"name": "Agile and Scrum", "priority": "High", "category": "Management"},
            {"name": "Stakeholder management", "priority": "High", "category": "Management"},
            {"name": "AI risk and governance", "priority": "Medium", "category": "Governance"},
            {"name": "Cloud AI services", "priority": "Medium", "category": "Cloud"}
        ]
    },
    "AI Engineer": {
        "skills": [
            {"name": "Python", "priority": "High", "category": "Engineering"},
            {"name": "Machine learning fundamentals", "priority": "High", "category": "AI"},
            {"name": "LLM concepts", "priority": "High", "category": "AI"},
            {"name": "Prompt engineering", "priority": "Medium", "category": "AI"},
            {"name": "RAG", "priority": "High", "category": "AI"},
            {"name": "Vector databases", "priority": "High", "category": "Data"},
            {"name": "FastAPI", "priority": "Medium", "category": "Engineering"},
            {"name": "Docker", "priority": "Medium", "category": "DevOps"},
            {"name": "Cloud deployment", "priority": "Medium", "category": "Cloud"}
        ]
    },
    "Solution Architect": {
        "skills": [
            {"name": "System design", "priority": "High", "category": "Architecture"},
            {"name": "Cloud architecture", "priority": "High", "category": "Cloud"},
            {"name": "API design", "priority": "High", "category": "Architecture"},
            {"name": "Security architecture", "priority": "High", "category": "Security"},
            {"name": "Microservices", "priority": "Medium", "category": "Architecture"},
            {"name": "Stakeholder management", "priority": "Medium", "category": "Management"},
            {"name": "Generative AI fundamentals", "priority": "Medium", "category": "AI"},
            {"name": "Technical documentation", "priority": "Medium", "category": "Architecture"}
        ]
    },
    "Senior Frontend Engineer": {
        "skills": [
            {"name": "JavaScript", "priority": "High", "category": "Frontend"},
            {"name": "TypeScript", "priority": "High", "category": "Frontend"},
            {"name": "React", "priority": "High", "category": "Frontend"},
            {"name": "Angular", "priority": "Medium", "category": "Frontend"},
            {"name": "Frontend architecture", "priority": "High", "category": "Architecture"},
            {"name": "Web performance", "priority": "Medium", "category": "Frontend"},
            {"name": "Accessibility", "priority": "Medium", "category": "Frontend"},
            {"name": "Testing", "priority": "Medium", "category": "Engineering"},
            {"name": "CI/CD", "priority": "Medium", "category": "DevOps"}
        ]
    }
}

ALIASES = {
    "reactjs": "react", "react.js": "react", "angularjs": "angular",
    "js": "javascript", "ts": "typescript", "rag": "retrieval-augmented generation (rag)",
    "gen ai": "generative ai fundamentals", "generative ai": "generative ai fundamentals",
    "llms": "llm concepts", "large language models": "llm concepts",
    "scrum": "agile and scrum", "agile": "agile and scrum",
    "system architecture": "system design", "api development": "api design",
    "stakeholder management": "stakeholder management", "vector db": "vector databases"
}

ROLE_ALIASES = {
    "ai pm": "AI Project Manager", "ai project lead": "AI Project Manager",
    "frontend architect": "Solution Architect", "software architect": "Solution Architect",
    "front end engineer": "Senior Frontend Engineer", "frontend developer": "Senior Frontend Engineer"
}

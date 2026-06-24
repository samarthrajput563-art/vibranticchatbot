from agents.research_agent import run as research
from agents.coding_agent import run as coding
from agents.content_agent import run as content

def route(query):

    q = query.lower()

    if "research" in q:
        return research(query)

    if "code" in q:
        return coding(query)

    if "blog" in q:
        return content(query)

    return None

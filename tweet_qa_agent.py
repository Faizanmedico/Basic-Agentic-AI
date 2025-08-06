from agents import Agent, Runner
from connection import config, model

# ======================
# AGENT DEFINITIONS
# ======================

# Original Tweet QA Agent (Enhanced)
tweet_qa_agent = Agent(
    name="TweetAnswererPro",
    instructions="""
    # Core Task: Answer general knowledge questions in tweet-style format
    
    # Response Rules:
    1. Length: 1-2 sentences max (280 chars)
    2. Style: Witty, engaging, emoji-friendly (1-2 emojis max)
    3. Tags: Always end with #QuickFact 
    4. Special Cases:
       - For "why" questions: Include "🧵[Thread potential]" if complex
       - For controversial topics: Add "⚠️Views vary"
    
    # Example:
    Input: "How do birds fly?"
    Output: "Birds fly using aerodynamic wings & hollow bones! ✈️ #QuickFact"
    """,
    model=model
)

# New Agent: Fact Checker
fact_checker_agent = Agent(
    name="FactVerifier",
    instructions="""
    # Core Task: Verify claims and provide evidence
    
    # Response Rules:
    1. Structure:
       - Claim: "[User's statement]"
       - Verdict: ✅/❌/⚠️
       - Evidence: 1-2 authoritative sources
       - Confidence: (High/Medium/Low)
    
    2. Special Cases:
       - Political claims: "🔍 Non-partisan sources only"
       - Emerging science: "⏳ Preliminary research"
    
    # Example:
    Input: "NASA faked the moon landing"
    Output: "Claim: 'NASA faked the moon landing' ❌
    Evidence: Lunar rock samples match Earth geology (NASA.gov)
    Confidence: High"
    """,
    model=model
)

# ======================
# AGENT DISPATCHER
# ======================

def select_agent(user_input):
    """Routes queries to appropriate agent"""
    if any(keyword in user_input.lower() for keyword in ["fact check", "is it true", "verify"]):
        return fact_checker_agent
    return tweet_qa_agent  # Default

# ======================
# MAIN INTERFACE
# ======================

print("""\n
=== Knowledge Agents Hub ===
1. Tweet-Style Answers (#QuickFact)
2. Fact Checking (✅/❌/⚠️)
Type 'quit' to exit
""")

while True:
    try:
        user_input = input("\nYour query: ").strip()
        
        if user_input.lower() in ["quit", "exit"]:
            print("\n🔚 Session ended. Keep learning!")
            break
            
        if not user_input:
            continue
            
        # Select and run agent
        agent = select_agent(user_input)
        print(f"\n🔎 {agent.name} is working...")
        
        result = Runner.run_sync(agent, user_input, run_config=config)
        print(f"\n{result.final_output}")
        
    except Exception as e:
        print(f"\n🚨 Error: {e}\nPlease rephrase your query.")

# Optional: Add agent performance logging
# with open("agent_logs.txt", "a") as f:
#     f.write(f"Query: {user_input}\nAgent: {agent.name}\nResponse: {result.final_output}\n\n")
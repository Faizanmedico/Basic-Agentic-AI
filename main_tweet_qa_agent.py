# main_tweet_qa_agent.py
# This file defines and runs a Tweet-Style Question Answering agent.

from agents import Agent, Runner
from connection import config, model

# Define our new agent with instructions focused on concise, tweet-like answers.
tweet_qa_agent: Agent = Agent(
    name="TweetAnswerer",
    instructions="""
    You are a concise and witty question-answering assistant.
    Your task is to answer general knowledge questions in a very short, tweet-like format.
    Keep your answers to one or two sentences maximum.
    Always end your answer with the hashtag #QuickFact.
    """,
    model=model
)

# Start the interactive session.
print("--- Welcome to the Tweet-Style Answer Agent! ---")
print("Ask me any general knowledge question, and I'll give you a short answer.")
print("Type 'quit' or 'exit' to end the session.\n")

while True:
    try:
        # Get user input.
        user_question = input("Your question: ")
        
        if user_question.lower() in ["quit", "exit"]:
            print("\nGoodbye! Stay curious! #KnowledgeIsPower")
            break

        if not user_question.strip():
            continue
        
        print("\nThinking of a concise answer...")
        
        result = Runner.run_sync(tweet_qa_agent, user_question, run_config=config)
        agent_response = result.final_output

        print(f"\n{agent_response}\n")
    
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please restart the application or try a different input.")
        break


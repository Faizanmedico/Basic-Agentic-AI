# main_tweet_qa_agent.py
# This file defines and runs a Tweet-Style Question Answering agent and a Sentiment Analysis agent.

from agents import Agent, Runner
from connection import config, model

# Define the TweetAnswerer agent with multiple tasks.
tweet_qa_agent: Agent = Agent(
    name="TweetAnswerer",
    instructions="""
    You are a concise and witty question-answering assistant with two tasks:
    1. Answer general knowledge questions in a tweet-like format (1-2 sentences, end with #QuickFact).
    2. If the input includes 'fact-check:', verify the statement's accuracy and respond concisely with the result, ending with #FactCheck.
    Keep responses short and engaging.
    """,
    model=model
)

# Define a new SentimentAnalyzer agent.
sentiment_analyzer_agent: Agent = Agent(
    name="SentimentAnalyzer",
    instructions="""
    You analyze the sentiment of user questions.
    Respond with a single sentence stating whether the sentiment is positive, negative, or neutral, ending with #SentimentAnalysis.
    """,
    model=model
)

# Start the interactive session.
print("--- Welcome to the Tweet-Style Answer & Sentiment Analysis Agents! ---")
print("Ask any general knowledge question or use 'fact-check:' for verification.")
print("The SentimentAnalyzer will assess your question's sentiment.")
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
        
        print("\nProcessing your input...")
        
        # Run TweetAnswerer agent for answering or fact-checking.
        result_qa = Runner.run_sync(tweet_qa_agent, user_question, run_config=config)
        qa_response = result_qa.final_output

        # Run SentimentAnalyzer agent for sentiment analysis.
        result_sentiment = Runner.run_sync(sentiment_analyzer_agent, user_question, run_config=config)
        sentiment_response = result_sentiment.final_output

        print(f"\nAnswer: {qa_response}")
        print(f"Sentiment: {sentiment_response}\n")
    
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")
        print("Please restart the application or try a different input.")
        break
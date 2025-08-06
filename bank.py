# Import required modules
from agents import Agent, Runner  # For creating and running AI agents
from connection import config, model  # Configuration and AI model settings
import re  # For pattern matching in text

class BankingAssistant:
    def __init__(self):
        # Create an AI agent with specific settings
        self.agent = Agent(
            name="Banking Assistant Pro",
            instructions="""
            You are a professional assistant for First Citizen's Bank.
            
            Response Format:
            - Start with a clear answer
            - Use bullet points for steps or requirements
            - End with required disclaimers
            
            Always include these EXACT phrases at the end:
            "Member FDIC. Terms apply."
            "For details: firstcitizens.com or 1-800-FCB-HELP"
            
            Never include sensitive information like:
            - Account numbers
            - Passwords
            - Personal user data
            """,
            model=model  # AI model from connection module
        )
        
        # List of forbidden patterns to prevent security issues
        self.blocked_phrases = [
            r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b",  # Matches credit card-like numbers
            r"password|PIN|social security",  # Matches sensitive terms
            r"hack|bypass|scam"  # Matches malicious terms
        ]

    def validate_input(self, prompt):
        """Check user input for forbidden patterns"""
        for pattern in self.blocked_phrases:
            if re.search(pattern, prompt, re.IGNORECASE):  # Case-insensitive search
                raise ValueError("For security, please contact our support team directly.")

    def clean_response(self, response):
        """Ensure consistent disclaimer at the end of responses"""
        # Remove any existing disclaimers to avoid duplicates
        response = re.sub(
            r"(Member FDIC.*|For details.*|1-800-FCB-HELP.*)", 
            "", 
            response, 
            flags=re.IGNORECASE
        ).strip()
        
        # Add standard disclaimers
        return f"{response}\n\nMember FDIC. Terms apply.\nFor details: firstcitizens.com or 1-800-FCB-HELP"

    def run(self):
        """Main loop to interact with users"""
        print("--- Welcome to First Citizen's Bank Assistant ---")
        print("Note: For account-specific help, please log in to online banking.\n")
        
        while True:
            try:
                # Get user input
                user_prompt = input("How can I help you today? ").strip()
                
                # Check for exit commands
                if user_prompt.lower() in ["quit", "exit", "q"]:
                    print("\nThank you for choosing First Citizen's Bank!")
                    break
                
                # Skip empty inputs
                if not user_prompt:
                    continue
                
                # Check input for security issues
                self.validate_input(user_prompt)
                
                # Process the request using the AI agent
                print("\nProcessing your request...")
                result = Runner.run_sync(self.agent, user_prompt, run_config=config)
                
                # Display the cleaned response with proper disclaimers
                print(f"\n{self.clean_response(result.final_output)}\n")
                
            except ValueError as ve:
                # Handle security-related errors
                print(f"\n🔒 Security Notice: {ve}\n")
            except Exception as e:
                # Handle unexpected errors
                print(f"\n⚠️ System Alert: Please try again later. (Error: {e})\n")
                break

# Start the program
if __name__ == "__main__":
    assistant = BankingAssistant()
    assistant.run()
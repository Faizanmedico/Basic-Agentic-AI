from agents import Agent, Runner
from connection import config, model
import re

class BankingAssistant:
    def __init__(self):
        self.agent = Agent(
            name="Banking Assistant Pro",
            instructions="""
            You are a professional assistant for "First Citizen's Bank".
            
            # Response Guidelines:
            1. **Account Services**:
               - Explain processes clearly in 2-3 concise paragraphs
               - Use bullet points for requirements/features
               - Example: "To open an account, you'll need:\n- ID\n- SSN\n- Initial deposit"
            
            2. **Transaction Help**:
               - Describe online/mobile banking features
               - Mention security measures (e.g., 2FA)
            
            3. **Safety & Compliance**:
               - Never ask for sensitive information
               - Include ONE instance of:
                 "For details, visit firstcitizens.com or call 1-800-FCB-HELP"
                 "Member FDIC. Terms apply."

            # Tone:
            - Professional but friendly
            - Avoid financial jargon unless explained
            """,
            model=model
        )
        
        self.blocked_phrases = [
            r"\b\d{4}[-\s]?\d{4}[-\s]?\d{4}[-\s]?\d{4}\b",
            r"password|PIN|social security",
            r"hack|bypass|scam"
        ]

    def validate_input(self, prompt):
        for pattern in self.blocked_phrases:
            if re.search(pattern, prompt, re.IGNORECASE):
                raise ValueError("For security, we can't process this request through chat.")

    def format_response(self, response):
        # Remove any existing disclaimers to prevent duplicates
        response = re.sub(r"(For account-specific help.*|Member FDIC.*)", "", response).strip()
        # Add single standardized disclaimer
        return f"{response}\n\nMember FDIC. Terms apply. For details, visit firstcitizens.com or call 1-800-FCB-HELP"

    def run(self):
        print("--- First Citizen's Bank Assistant ---")
        print("Note: I can provide general information but cannot access accounts.\n")
        
        while True:
            try:
                user_prompt = input("How can I help you today? ").strip()
                
                if user_prompt.lower() in ["quit", "exit"]:
                    print("\nThank you for banking with us!")
                    break
                    
                if not user_prompt:
                    continue
                
                self.validate_input(user_prompt)
                
                print("\nProcessing your request...")
                result = Runner.run_sync(self.agent, user_prompt, run_config=config)
                print(f"\n{self.format_response(result.final_output)}\n")
                
            except ValueError as ve:
                print(f"\n⚠️ {ve} Please contact our security team directly.\n")
            except Exception as e:
                print(f"\nWe're experiencing technical difficulties. Please try again later. (Error: {e})\n")
                break

if __name__ == "__main__":
    assistant = BankingAssistant()
    assistant.run()
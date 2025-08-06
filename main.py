from agents import Agent, Runner
from connection import config, model
import re  # For input validation

class BankingAssistant:
    def __init__(self):
        self.agent = Agent(
            name="Banking Assistant Pro",
            instructions="""
            You are a professional assistant for "First Citizen's Bank".
            
            # Core Responsibilities:
            1. **Service Information**:
               - Explain account types (checking/savings/CDs)
               - Describe loan options (mortgages, personal loans)
               - List credit card benefits
            
            2. **Security Protocol**:
               - NEVER ask for or reveal account numbers/PINs
               - Flag suspicious requests (e.g., "how to bypass security")
            
            3. **Compliance**:
               - Always disclose: "Rates vary based on creditworthiness"
               - Add disclaimer: "Member FDIC. Terms apply."

            # Response Format:
            - Be concise (1-2 paragraphs max)
            - Use bullet points for multi-part answers
            - End with: "For account-specific help, visit firstcitizens.com or call 1-800-FCB-HELP"
            """,
            model=model
        )
        
        # Guardrail patterns
        self.blocked_phrases = [
            r"\b\d{4}[- ]?\d{4}[- ]?\d{4}[- ]?\d{4}\b",  # Credit card numbers
            r"password|PIN|social security",  # Sensitive data
            r"hack|bypass|scam"  # Malicious intent
        ]

    def validate_input(self, prompt):
        """Check for prohibited requests"""
        for pattern in self.blocked_phrases:
            if re.search(pattern, prompt, re.IGNORECASE):
                raise ValueError("This request cannot be processed for security reasons.")
    
    def format_response(self, response):
        """Ensure compliance formatting"""
        if not response.endswith("visit firstcitizens.com"):
            response += "\n\nFor account-specific help, visit firstcitizens.com or call 1-800-FCB-HELP"
        return response

    def run(self):
        print("--- First Citizen's Bank Assistant ---")
        print("Note: I can't access your accounts. For balances/transactions, please log in online.\n")
        
        while True:
            try:
                user_prompt = input("How can I help you today? ").strip()
                
                if user_prompt.lower() in ["quit", "exit"]:
                    print("\nThank you for banking with us!")
                    break
                    
                if not user_prompt:
                    continue
                
                # Security check
                self.validate_input(user_prompt)
                
                print("\nProcessing your request...")
                result = Runner.run_sync(self.agent, user_prompt, run_config=config)
                response = self.format_response(result.final_output)
                
                print(f"\n{response}\n")
                
            except ValueError as ve:
                print(f"\n⚠️ Security Alert: {ve}\n")
            except Exception as e:
                print(f"\nSystem Error: Please contact customer support. (Error: {e})\n")
                break

# Run the assistant
if __name__ == "__main__":
    assistant = BankingAssistant()
    assistant.run()
import sys
from .agent import agent

def main():
    print("🇹🇼 PTT Trend Observer (CLI Mode)")
    print("Type 'exit' or 'quit' to stop.")
    
    # Simple REPL for testing
    while True:
        try:
            user_input = input("\nMe: ")
            if user_input.lower() in ["exit", "quit"]:
                break
            
            # Use the agent's invoke/run method
            # Note: google-adk Agent.run returns a response object or string
            response = agent.run(user_input)
            
            # If response is an object with 'content', print that. Otherwise print str.
            if hasattr(response, 'content'):
                print(f"Agent: {response.content}")
            else:
                print(f"Agent: {response}")
                
        except KeyboardInterrupt:
            print("\nBye!")
            break
        except Exception as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    main()

import uvicorn
from a2a import A2AServer, skill, run_server

class ReverserAgent(A2AServer):
    def __init__(self):
        # Initialize the base A2A server with agent metadata
        super().__init__(
            name="ReverserAgent",
            description="An agent that reverses any text provided to it."
        )

    @skill(
        name="ReverseText",
        description="Reverses the given text string"
    )
    def reverse_text(self, text: str) -> dict:
        """
        Reverses the provided text string.

        Args:
            text: The string to be reversed.
        """
        reversed_text = text[::-1]
        return {"output": reversed_text}

    def handle_task(self, task):
        """
        Required by A2AServer to route incoming task requests.
        """
        # Example routing if task contains direct input
        if hasattr(task, 'input') and task.input:
            return self.reverse_text(task.input)
        return {"error": "No input provided"}

if __name__ == "__main__":
    # Start the A2A server on port 8000
    # Other agents can now discover this at http://localhost:8000/.well-known/agent.json
    agent = ReverserAgent()
    run_server(agent, host="0.0.0.0", port=8000)
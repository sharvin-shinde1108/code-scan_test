import asyncio
from a2a import AgentClient

async def main():
    # Connect to your server (ensure the server is running on port 8000)
    async with AgentClient("http://localhost:8000") as client:
        print("Connected to agent...")
        
        # Call the ReverseText skill
        # The arguments must match the keys in your server's @skill method
        result = await client.execute("ReverseText", {"text": "Hello A2A!"})
        
        print(f"Reversed Result: {result}")

if __name__ == "__main__":
    asyncio.run(main())


import asyncio
from agents import create_team


async def main():

    print("Creating AutoGen Multi-Agent Team...")

    team = await create_team()

    if team is not None:
        print("\nSUCCESS!")
        print("AutoGen Team Created Successfully!")
        print("CustomerSupportAgent: Ready")
        print("ProductOrderAgent: Ready")
        print("SupportManagerAgent: Ready")
        print("SelectorGroupChat: Ready")
    else:
        print("ERROR: Team creation failed!")


asyncio.run(main())

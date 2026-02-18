import asyncio
from fastmcp import Client


async def main():
    async with Client("./server_skills_provider.py") as client:
        resources = await client.list_resources()

        print("Discovered resources:")
        for r in resources:
            print(r.uri)

        print("\n--- SKILL.md ---")
        skill = await client.read_resource("skill://greeting_skill/SKILL.md")
        print(skill[0].text)

        print("\n--- _manifest ---")
        manifest = await client.read_resource("skill://greeting_skill/_manifest")
        print(manifest[0].text)

        print("\n--- supporting file ---")
        examples = await client.read_resource("skill://greeting_skill/examples.txt")
        print(examples[0].text)


if __name__ == "__main__":
    asyncio.run(main())

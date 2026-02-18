import asyncio
from fastmcp import Client


async def main():
    client = Client("./server_background_tasks.py")

    async with client:
        task = await client.call_tool(
            "slow_counter",
            {"steps": 5},
            task=True,
        )

        print(f"Started task with  id: {task.task_id}")

        while True:
            status = await client.get_task_status(task.task_id)

            print(f"{status}\n")

            if status.status == "completed":
                break

            await asyncio.sleep(status.pollInterval / 1000)


if __name__ == "__main__":
    asyncio.run(main())

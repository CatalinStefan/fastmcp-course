import asyncio
from fastmcp import Client


def task_status_handler(status):
    if status.status == "working":
        print(f"WORKING {status.taskId}: {status.statusMessage}")
    elif status.status == "completed":
        print(f"COMPLETED {status.taskId}")
    elif status.status == "failed":
        print(f"FAILED {status.taskId}: {status.statusMessage}")
    elif status.status == "cancelled":
        print(f"CANCELLED {status.taskId}")


async def main():
    async with Client("./server_background_task_handler.py") as client:
        task = await client.call_tool(
            "slow_computation",
            {"duration": 5},
            task=True,
        )

        print("Task started:", task.task_id)

        task.on_status_change(task_status_handler)

        result = await task.result()
        print("Final result:", result.data)


if __name__ == "__main__":
    asyncio.run(main())

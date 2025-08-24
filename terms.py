import asyncio
import time
from time import sleep
from icecream import ic


def sync_function(test_param: str) -> str:
    ic('This is a synchronous function.')

    time.sleep(2)

    return f'Sync Result: {test_param}'


# Known as a coroutine function
async def async_function(test_param: str) -> str:
    ic('This is an asynchronous coroutine function.')

    await asyncio.sleep(2)

    return f'Async Result: {test_param}'


async def main():
    # sync_result = sync_function('Test')
    # print(sync_result)

    # coroutine_obj = async_function('I\'m here, ready to go!')
    # ic(coroutine_obj)

    # coroutine_result = await coroutine_obj
    # ic(coroutine_result)

    task = asyncio.create_task(async_function('I\'m here, ready to go!'))
    ic(task)

    task_result = await task
    ic(task_result)


if __name__ == '__main__':
    asyncio.run(main())

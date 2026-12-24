import asyncio
import time


async def func1():
    await asyncio.sleep(1)
    print("Hello")


async def func2():
    await asyncio.sleep(1)
    print("World")


async def main():
    await asyncio.gather(
        func1(),
        func2()
    )

if __name__ == "__main__":
    start = time.perf_counter()
    asyncio.run(main())
    end = time.perf_counter()
    print(end - start)

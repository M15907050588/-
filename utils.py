import asyncio
import os


async def clear_screen():
    cmd = 'cls' if os.name == 'nt' else 'clear'
    process = await asyncio.create_subprocess_shell(cmd)
    await process.wait()

header = []
async def print_header():
    print('===================================')
    for h in header:
        print(h)
    print('===================================')

async def add_header(s):
    header.append(s)

#######################################
##  Synchronours or Normal Version
#######################################

import asyncio
import time




def brew_coffee():
    print("Brewing coffee...")
    time.sleep(2)
    print("Coffee is ready!")

def make_toast():
    print("Making toast...")
    time.sleep(3)
    print("Toast is ready!")


def main():
    start_time = time.time()    
    brew_coffee()
    make_toast()
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Total time taken: {elapsed_time:.2f} seconds")

main()

#######################################
##  Asynchronours 
#######################################

async def brew_coffee():
    print("Brewing coffee...")
    await asyncio.sleep(2)
    print("Coffee is ready!")

async def make_toast():
    print("Making toast...")
    await asyncio.sleep(3)
    print("Toast is ready!")


async def main():
    start_time = time.time()
    await asyncio.gather(brew_coffee(), make_toast())
    end_time = time.time()
    elapsed_time = end_time - start_time
    print(f"Total time taken: {elapsed_time:.2f} seconds")

asyncio.run(main()) 







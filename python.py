import asyncio

async def login(username, password):
    print("Logging in...")
    await asyncio.sleep(2)  # Simulate network delay

    if username == "admin" and password == "1234":
        return "Login successful"
    else:
        raise Exception("Invalid credentials")

async def main():
    try:
        result = await login("admin", "1234")
        print(result)
        print("Continue with next steps...")
    except Exception as e:
        print(e)

asyncio.run(main())
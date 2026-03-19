from pycraft import Client

# Connect to Minecraft
client = Client("localhost", 19132)  # Connect to local Bedrock Edition server
client.connect()

# Send a chat message
client.chat("Hello from Python!")

# Place a block (stone block at coordinates)
client.set_block(10, 10, 10, "stone")

# Create a simple structure (3x3 stone platform)
for x in range(3):
    for z in range(3):
        client.set_block(10 + x, 10, 10 + z, "stone")

# Wait for a few seconds and remove the platform
import time
time.sleep(5)

for x in range(3):
    for z in range(3):
        client.set_block(10 + x, 10, 10 + z, "air")

# Disconnect
client.disconnect()

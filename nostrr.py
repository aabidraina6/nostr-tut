import asyncio
import json
import time
import websockets
from uuid import uuid4


async def listen_to_nostr():
    relay_url = 'wss://relay.damus.io'

    async with websockets.connect(relay_url) as websocket:
        print(f'connected to {relay_url}')

        now = int(time.time())
        sub_id = str(uuid4())[:8]

        filter_request = [
            "REQ",
            sub_id,
            {
                "kinds" : [1],
                "since" : now - 600,
                "limit" : 10
            }
        ]

        await websocket.send(json.dumps(filter_request))
        print(f'ubscription {sub_id} sent. Waiting for serious thoughts...\n')

        while True:
            response = await websocket.recv()
            data = json.loads(response)

            if data[0] == 'EVENT':
                event_content = data[2]['content']
                pubkey = data[2]['pubkey']

                if(len(event_content) > 10):
                    print('-'*30)
                    print(f'AUTHOR: {pubkey[:8]}...')
                    print(f'CONTENT: {event_content}')
                    print('-'*30)

            elif data[0] == 'EOSE':
                print("\n--- Caught up with history. Listening for live updates... ---\n")

try:
    asyncio.run(listen_to_nostr())
except KeyboardInterrupt:
    print('\nDisconnected')

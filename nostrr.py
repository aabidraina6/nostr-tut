import asyncio
import json
import time
import websockets
import hashlib
from ecdsa import SigningKey, SECP256k1
from uuid import uuid4
from pynostr.key import PrivateKey
from pynostr.event import Event, EventKind
from pynostr.relay_manager import RelayManager



async def listen_to_nostr():
    relay_url = 'wss://relay.damus.io'
    #to listen, we don't need 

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
                print(data)
                break

                if(len(event_content) > 10):
                    print('-'*30)
                    print(f'AUTHOR: {pubkey[:8]}...')
                    print(f'CONTENT: {event_content}')
                    
                    print('-'*30)

            elif data[0] == 'EOSE':
                print("\n--- Caught up with history. Listening for live updates... ---\n")

def create_event():
    with open('./file.txt') as f:
        private_key_nsec = f.read()
    private_key = PrivateKey.from_nsec(private_key_nsec)
    print(f'Posting as: {private_key.public_key.bech32()}')
    content = "Hi, I am trying to develop using nostr"

    event = Event(
        content = content,
        kind = EventKind.TEXT_NOTE,
        tags = [["t", "serious"], ["t", "philosophy"]]
    )

    event.sign(private_key.hex())

    relay_manager = RelayManager(timeout=6)
    relay_manager.add_relay("wss://relay.damus.io")
    relay_manager.add_relay("wss://nos.lol")
    relay_manager.add_relay("wss://relay.snort.social")

    relay_manager.publish_event(event)
    relay_manager.run_sync()
    print("Event published! You can now search for your npub on njump.me")


create_event()
# try:
#     asyncio.run(listen_to_nostr())
# except KeyboardInterrupt:
#     print('\nDisconnected')

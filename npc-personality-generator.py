#!/usr/bin/env python3
"""NPC Personality Generator — Monster Gaming 10-Minute Build Challenge
Get your free API key: https://monstergaming.ai/onboard
Run: pip install requests && python npc-personality-generator.py
"""
import os, requests, json

API_KEY = os.environ.get("MONSTER_API_KEY", "mg_live_YOUR_KEY_HERE")
API_URL = "https://gateway.monstergaming.ai/v1/chat/completions"

def generate_npc(world_context, existing_npcs):
    existing_names = [n["name"] for n in existing_npcs] if existing_npcs else []
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}"}, json={
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": f"You are an RPG world builder. Generate ONE unique NPC as JSON. "
             f"Fields: name, race, class, personality_trait, secret, catchphrase, relationship_to (name one existing NPC if any). "
             f"World: {world_context}. Existing NPCs: {', '.join(existing_names) or 'none yet'}. "
             f"Make them memorable. 1 paragraph backstory max. Output ONLY valid JSON, no markdown."},
            {"role": "user", "content": "Generate the next NPC."}
        ],
        "max_tokens": 300, "temperature": 0.9
    })
    return json.loads(r.json()["choices"][0]["message"]["content"])

def main():
    print("\n  🧙 NPC PERSONALITY GENERATOR 🧙")
    print("  Powered by Monster Gaming AI\n")
    world = input("Describe your world (or press Enter for 'medieval fantasy'): ").strip()
    world = world or "medieval fantasy kingdom with political intrigue"
    count = int(input("How many NPCs? (1-20, default 5): ").strip() or "5")
    count = min(max(count, 1), 20)

    npcs = []
    print(f"\nGenerating {count} NPCs for: {world}\n{'='*50}")
    for i in range(count):
        try:
            npc = generate_npc(world, npcs)
            npcs.append(npc)
            print(f"\n[{i+1}/{count}] {npc.get('name', '???')} — {npc.get('race', '?')} {npc.get('class', '?')}")
            print(f"  Personality: {npc.get('personality_trait', '?')}")
            print(f"  Catchphrase: \"{npc.get('catchphrase', '...')}\"")
            if npc.get("relationship_to"):
                print(f"  Knows: {npc['relationship_to']}")
        except (json.JSONDecodeError, KeyError) as e:
            print(f"\n[{i+1}/{count}] (generation failed, retrying...)")
            continue

    outfile = "npcs_generated.json"
    with open(outfile, "w") as f:
        json.dump({"world": world, "npcs": npcs}, f, indent=2)

    print(f"\n{'='*50}")
    print(f"  Generated {len(npcs)} NPCs → saved to {outfile}")
    print(f"  Estimated cost: ~${len(npcs) * 0.001:.4f}")
    print(f"  Import this JSON into Unity/Godot/Unreal!")
    print(f"  Screenshot & share: #MonsterGaming #10MinBuild")
    print(f"  Get your key: https://monstergaming.ai/onboard\n")

if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""AI Dungeon Master — Monster Gaming 10-Minute Build Challenge
Get your free API key: https://monstergaming.ai/onboard
Run: pip install requests && python ai-dungeon-master.py
"""
import os, requests, random

API_KEY = os.environ.get("MONSTER_API_KEY", "mg_live_YOUR_KEY_HERE")
API_URL = "https://gateway.monstergaming.ai/v1/chat/completions"

def ask_ai(system, user):
    r = requests.post(API_URL, headers={"Authorization": f"Bearer {API_KEY}"}, json={
        "model": "deepseek-chat",
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
        "max_tokens": 200, "temperature": 0.9
    })
    return r.json()["choices"][0]["message"]["content"]

def main():
    print("\n  ⚔️  AI DUNGEON MASTER  ⚔️")
    print("  Powered by Monster Gaming AI\n")
    hp, gold, turns = 100, 0, 0
    scene = ask_ai(
        "You are a dramatic fantasy dungeon master. 2-3 sentences max.",
        "Describe the adventurer's starting location. End with a question about what they do next."
    )
    print(f"\n{scene}\n")

    while hp > 0:
        action = input("> ").strip()
        if not action:
            continue
        if action.lower() == "quit":
            break
        turns += 1
        response = ask_ai(
            f"You are a dungeon master. Player HP: {hp}, Gold: {gold}, Turn: {turns}. "
            f"Respond to their action dramatically in 2-3 sentences. "
            f"If combat, subtract 10-30 HP randomly. If loot, add 5-20 gold. "
            f"Always end with what happens next or a choice.",
            f"The adventurer says: '{action}'"
        )
        damage = random.randint(10, 30) if any(w in action.lower() for w in ["fight", "attack", "hit", "stab"]) else 0
        loot = random.randint(5, 20) if any(w in response.lower() for w in ["gold", "coin", "treasure", "loot"]) else 0
        hp -= damage
        gold += loot
        print(f"\n{response}")
        print(f"  [HP: {hp} | Gold: {gold} | Turn: {turns}]\n")

    if hp <= 0:
        print(f"\n  ☠️  GAME OVER  ☠️")
        print(f"  You survived {turns} turns and collected {gold} gold.")
        print(f"  Screenshot this! Share with #MonsterGaming\n")
    else:
        print(f"\n  🏆 You leave with {gold} gold after {turns} turns!")
    print(f"  Estimated cost: ~${turns * 0.003:.4f}")
    print(f"  Get your key: https://monstergaming.ai/onboard\n")

if __name__ == "__main__":
    main()

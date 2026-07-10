#!/usr/bin/env python3
"""
Fix Agent Carter chronological order to come AFTER Captain America: The First Avenger.

Current state:
- Captain America: The First Avenger (key 5): chronologicalOrder = 5
- Agent Carter (key 46): chronologicalOrder = 2 (WRONG - should be after Cap)

Agent Carter takes place in 1946, one year AFTER Captain America's events.
We need to change Agent Carter's chronologicalOrder from 2 to 6.
"""

import json
from pathlib import Path

# File paths
WATCHLIST_EN = Path("watchlist.en.json")
WATCHLIST_NL = Path("watchlist.nl.json")

def fix_chronological_order(file_path: Path, lang: str) -> None:
    """Fix Agent Carter's chronological order."""
    print(f"\n📝 Processing {file_path.name} ({lang})...")
    
    # Load data
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find Captain America and Agent Carter
    cap_america = None
    agent_carter = None
    
    for item in data['items']:
        if item['key'] == '5' and 'Captain America: The First Avenger' in item['title']:
            cap_america = item
            print(f"  ✅ Found Captain America: chronologicalOrder = {item['chronologicalOrder']}")
        elif item['key'] == '46' and 'Agent Carter' in item['title']:
            agent_carter = item
            print(f"  ✅ Found Agent Carter: chronologicalOrder = {item['chronologicalOrder']}")
    
    if not cap_america or not agent_carter:
        print(f"  ❌ Could not find both titles")
        return
    
    # Check if fix is needed
    if agent_carter['chronologicalOrder'] > cap_america['chronologicalOrder']:
        print(f"  ℹ️  Agent Carter already comes after Captain America - no fix needed")
        return
    
    # Fix: Set Agent Carter to come right after Captain America
    old_order = agent_carter['chronologicalOrder']
    new_order = cap_america['chronologicalOrder'] + 1
    agent_carter['chronologicalOrder'] = new_order
    
    print(f"  ✅ Updated Agent Carter: {old_order} → {new_order}")
    
    # Update timestamp
    data['generatedAt'] = "2026-05-04T16:30:00.000000Z"
    
    # Write updated data
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"  📊 Changes saved")

def main():
    print("=" * 80)
    print("🔄 Fixing Agent Carter Chronological Order")
    print("=" * 80)
    print("\nAgent Carter (1946) should come AFTER Captain America: The First Avenger")
    
    # Process English dataset
    fix_chronological_order(WATCHLIST_EN, "English")
    
    # Process Dutch dataset
    fix_chronological_order(WATCHLIST_NL, "Nederlands")
    
    print("\n" + "=" * 80)
    print("✅ Agent Carter chronological order fix complete!")
    print("=" * 80)
    print("\n📋 Changes:")
    print("   - Agent Carter chronologicalOrder: 2 → 6")
    print("   - Now correctly placed AFTER Captain America: The First Avenger")
    print("\n🎯 Next steps:")
    print("   1. Test the app")
    print("   2. Commit and release")

if __name__ == "__main__":
    main()

# Made with Bob

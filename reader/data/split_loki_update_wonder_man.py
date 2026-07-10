#!/usr/bin/env python3
"""
Split Loki into Season 1 and Season 2, and update Wonder Man entry.
"""

import json
from pathlib import Path

# File paths
WATCHLIST_EN = Path("watchlist.en.json")
WATCHLIST_NL = Path("watchlist.nl.json")

# Loki Season 1 data
LOKI_S1_EN = {
    "key": "66",
    "title": "Loki — Season 1 ★",
    "kind": "Series",
    "runtime": "~5 hours",
    "bonus": False,
    "phase": 4,
    "saga": ["multiverse-saga", "doomsday"],
    "what": "The mercurial villain Loki resumes his role as the God of Mischief after the events of Avengers: Endgame. A variant version of Loki is captured by the Time Variance Authority and discovers the TVA is hiding far more than it lets on.",
    "why": "Essential for Doomsday. Introduces the TVA, variants, the Sacred Timeline, and what happens when timelines fall out of balance. Sets up the multiverse crisis.",
    "when": "Outside linear time - After Endgame, Loki escapes with the Tesseract and is captured by the TVA.",
    "who": "Tom Hiddleston as Loki, Owen Wilson as Mobius, Sophia Di Martino as Sylvie, Gugu Mbatha-Raw as Ravonna Renslayer, Wunmi Mosaku as Hunter B-15",
    "officialUrl": "https://www.marvel.com/characters/loki",
    "chronologicalOrder": 47,
    "localImage": "./assets/posters/66.jpg",
    "imageUrl": "https://cdn.marvel.com/content/1x/loki_lob_crd_04.jpg",
    "releaseDate": "2021-06-09",
    "earth": "TVA / Multiverse",
    "status": "ESSENTIAL"
}

LOKI_S2_EN = {
    "key": "67",
    "title": "Loki — Season 2 ★",
    "kind": "Series",
    "runtime": "~5 hours",
    "bonus": False,
    "phase": 5,
    "saga": ["multiverse-saga", "doomsday"],
    "what": "Loki finds himself in a battle for the soul of the Time Variance Authority. He navigates an ever-expanding and increasingly dangerous Multiverse in search of Sylvie, Judge Renslayer, Miss Minutes, and the truth of what it means to possess free will and glorious purpose.",
    "why": "THE most essential series for Doomsday. Season 2 brings Loki to a sacrifice that fundamentally changes the structure of the multiverse - he becomes the living embodiment of the multiverse tree, holding all timelines together. Loki is confirmed for Doomsday.",
    "when": "Outside linear time - Loki must prevent the collapse of all timelines and makes the ultimate sacrifice.",
    "who": "Tom Hiddleston as Loki, Sophia Di Martino as Sylvie, Gugu Mbatha-Raw as Ravonna Renslayer, Wunmi Mosaku as Hunter B-15, Owen Wilson as Mobius, Ke Huy Quan as Ouroboros, Jonathan Majors as Victor Timely",
    "officialUrl": "https://www.marvel.com/tv-shows/loki",
    "chronologicalOrder": 67,
    "localImage": "./assets/posters/67.jpg",
    "imageUrl": "https://cdn.marvel.com/content/2x/lokis2_lob_crd_04.jpg",
    "releaseDate": "2023-10-05",
    "earth": "TVA / Multiverse",
    "status": "ESSENTIAL"
}

# Dutch translations
LOKI_S1_NL = {
    "key": "66",
    "title": "Loki — Season 1 ★",
    "kind": "Series",
    "runtime": "~5 uur",
    "bonus": False,
    "phase": 4,
    "saga": ["multiverse-saga", "doomsday"],
    "what": "De grillige schurk Loki hervat zijn rol als God of Mischief na de gebeurtenissen van Avengers: Endgame. Een variant versie van Loki wordt gevangen genomen door de Time Variance Authority en ontdekt dat de TVA veel meer verbergt dan het laat zien.",
    "why": "Essentieel voor Doomsday. Introduceert de TVA, varianten, de Sacred Timeline, en wat er gebeurt wanneer tijdlijnen uit balans raken. Zet de multiverse crisis op.",
    "when": "Buiten lineaire tijd - Na Endgame, Loki ontsnapt met de Tesseract en wordt gevangen genomen door de TVA.",
    "who": "Tom Hiddleston als Loki, Owen Wilson als Mobius, Sophia Di Martino als Sylvie, Gugu Mbatha-Raw als Ravonna Renslayer, Wunmi Mosaku als Hunter B-15",
    "officialUrl": "https://www.marvel.com/characters/loki",
    "chronologicalOrder": 47,
    "localImage": "./assets/posters/66.jpg",
    "imageUrl": "https://cdn.marvel.com/content/1x/loki_lob_crd_04.jpg",
    "releaseDate": "2021-06-09",
    "earth": "TVA / Multiverse",
    "status": "ESSENTIAL"
}

LOKI_S2_NL = {
    "key": "67",
    "title": "Loki — Season 2 ★",
    "kind": "Series",
    "runtime": "~5 uur",
    "bonus": False,
    "phase": 5,
    "saga": ["multiverse-saga", "doomsday"],
    "what": "Loki bevindt zich in een strijd om de ziel van de Time Variance Authority. Hij navigeert door een steeds uitbreidend en gevaarlijker wordend Multiverse op zoek naar Sylvie, Rechter Renslayer, Miss Minutes, en de waarheid over wat het betekent om vrije wil en glorieus doel te bezitten.",
    "why": "DE meest essentiële serie voor Doomsday. Seizoen 2 brengt Loki tot een offer dat de structuur van het multiverse fundamenteel verandert - hij wordt de levende belichaming van de multiverse boom, die alle tijdlijnen bij elkaar houdt. Loki is bevestigd voor Doomsday.",
    "when": "Buiten lineaire tijd - Loki moet de ineenstorting van alle tijdlijnen voorkomen en brengt het ultieme offer.",
    "who": "Tom Hiddleston als Loki, Sophia Di Martino als Sylvie, Gugu Mbatha-Raw als Ravonna Renslayer, Wunmi Mosaku als Hunter B-15, Owen Wilson als Mobius, Ke Huy Quan als Ouroboros, Jonathan Majors als Victor Timely",
    "officialUrl": "https://www.marvel.com/tv-shows/loki",
    "chronologicalOrder": 67,
    "localImage": "./assets/posters/67.jpg",
    "imageUrl": "https://cdn.marvel.com/content/2x/lokis2_lob_crd_04.jpg",
    "releaseDate": "2023-10-05",
    "earth": "TVA / Multiverse",
    "status": "ESSENTIAL"
}

def process_file(file_path: Path, loki_s1: dict, loki_s2: dict, lang: str) -> None:
    """Split Loki and update Wonder Man."""
    print(f"\n📝 Processing {file_path.name} ({lang})...")
    
    # Load data
    with open(file_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Find and remove the combined Loki entry
    loki_index = None
    for i, item in enumerate(data['items']):
        if item['key'] == '26' and 'Loki' in item['title']:
            loki_index = i
            print(f"  ✅ Found combined Loki entry at index {i}")
            break
    
    if loki_index is not None:
        # Remove the combined entry
        removed = data['items'].pop(loki_index)
        print(f"  ✅ Removed: {removed['title']}")
        
        # Add Season 1 and Season 2
        data['items'].append(loki_s1)
        data['items'].append(loki_s2)
        print(f"  ✅ Added Loki — Season 1 (key 66)")
        print(f"  ✅ Added Loki — Season 2 (key 67)")
    
    # Update Wonder Man if needed
    for item in data['items']:
        if item['key'] == '41' and 'Wonder Man' in item['title']:
            # Update to match the official series
            item['title'] = 'Wonder Man — Season 1'
            item['runtime'] = '~6 hours'
            item['releaseDate'] = '2026-01-27'
            item['chronologicalOrder'] = 78
            print(f"  ✅ Updated Wonder Man to Season 1 format")
    
    # Update counts
    data['count'] = len(data['items'])
    data['generatedAt'] = "2026-05-04T14:55:00.000000Z"
    
    # Write updated data
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
    
    print(f"  📊 Total items: {data['count']}")

def main():
    print("=" * 80)
    print("🔄 Splitting Loki and Updating Wonder Man")
    print("=" * 80)
    
    # Process English dataset
    process_file(WATCHLIST_EN, LOKI_S1_EN, LOKI_S2_EN, "English")
    
    # Process Dutch dataset
    process_file(WATCHLIST_NL, LOKI_S1_NL, LOKI_S2_NL, "Nederlands")
    
    print("\n" + "=" * 80)
    print("✅ Loki split and Wonder Man update complete!")
    print("=" * 80)
    print("\n📋 Changes:")
    print("   - Removed: Loki — Season 1 & 2 (combined)")
    print("   - Added: Loki — Season 1 (key 66, ESSENTIAL)")
    print("   - Added: Loki — Season 2 (key 67, ESSENTIAL)")
    print("   - Updated: Wonder Man → Wonder Man — Season 1")
    print("\n🎯 Next steps:")
    print("   1. Download poster images (66.jpg, 67.jpg)")
    print("   2. Update marvel-images.json")
    print("   3. Test the app")
    print("   4. Commit and release")

if __name__ == "__main__":
    main()

# Made with Bob

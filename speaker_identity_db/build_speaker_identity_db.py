#!/usr/bin/env python3
"""
Build a non-destructive GTA VI Speaker Identity Database in D:\\GTAXI\\speaker_identity_db\\.

Un-collapses the ~2,974 distinct PSIN vh2 / ~2,882 u3 scripted characters that were
previously collapsed into generic vh1 archetype buckets (e.g. Script_Voice_0x01C121F7,
Script_Voice_0x87BFF09A), resolves identities across 6 strict-provenance layers, and
catalogs ALL GXT2 speaker display-name key_hash strings across final:* and story000:593.

Strictly READ-ONLY for all inputs outside D:\\GTAXI\\speaker_identity_db\\.
"""

from __future__ import annotations

import json
import os
import re
import sqlite3
import struct
import sys
import time
from collections import Counter, defaultdict
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

# Read-only import of RPF9/PSIN helpers
CTX_DIR = r"D:\GTAXI\extracted_text\context_enriched"
if CTX_DIR not in sys.path:
    sys.path.insert(0, CTX_DIR)

from export_american_full_context import (  # noqa: E402
    decompress_rpf9_files,
    extract_psin_files_with_offsets,
    parse_psin_sections,
    parse_voice_demographic_groups,
    read_rpf_slice,
    try_joaat,
)

# ---------------------------------------------------------------------------
# Paths (All inputs read-only; all outputs inside OUT_DIR)
# ---------------------------------------------------------------------------
GAME_DIR = r"D:\VI\GTA6.Xbox.v1.0.2.1-CYBERLEEK"
OUT_DIR = r"D:\GTAXI\speaker_identity_db"

AMERICAN_ALL_TEXT_TSV = r"D:\GTAXI\extracted_text\american_all_text.tsv"
FULL_CONTEXT_TSV = r"D:\GTAXI\extracted_text\context_enriched\american_full_context.tsv"
CHARACTERS_TSV = r"D:\GTAXI\extracted_text\context_enriched\characters.tsv"
SPEAKER_TAGS_TSV = r"D:\GTAXI\extracted_text\context_enriched\speaker_display_tags.tsv"
VOICE_PROFILES_TSV = r"D:\GTAXI\extracted_text\context_enriched\voice_profiles.tsv"
MISSIONS_TSV = r"D:\GTAXI\extracted_text\context_enriched\missions.tsv"
SPEAKERS_SUMMARY_JSON = r"D:\GTAXI\extracted_text\american_speakers_summary.json"
MASTER_VI_TSV = r"D:\GTAXI\localization_vi\exports\master_translation_with_speakers.tsv"
SPEAKERS_JSON = r"C:\Users\HP\Desktop\vodka-rdna-win64\mods\gta6_ram_adapter_config\speakers.json"

DATA_RPF = os.path.join(GAME_DIR, "data.rpf")
STORY_RPF = os.path.join(GAME_DIR, "pack", "story000", "story000.rpf")
MINIGAME_RPF = os.path.join(GAME_DIR, "pack", "shared_minigame000", "shared_minigame000.rpf")
STORY_ROW_RPF = os.path.join(GAME_DIR, "pack", "story000_restofworld", "story000_restofworld.rpf")

OUT_ACTORS_TSV = os.path.join(OUT_DIR, "actors_master.tsv")
OUT_DIALOGUE_TSV = os.path.join(OUT_DIR, "dialogue_speakers_resolved.tsv")
OUT_GXT_NAMES_TSV = os.path.join(OUT_DIR, "gxt_speaker_display_names.tsv")
OUT_SQLITE = os.path.join(OUT_DIR, "speaker_identity_db.sqlite")
OUT_REPORT_MD = os.path.join(OUT_DIR, "README_REPORT.md")

# ---------------------------------------------------------------------------
# Fast JOAAT helpers
# ---------------------------------------------------------------------------
def partial_joaat_bytes(bs: bytes, h: int = 0) -> int:
    for b in bs:
        h = (h + b) & 0xFFFFFFFF
        h = (h + ((h << 10) & 0xFFFFFFFF)) & 0xFFFFFFFF
        h ^= h >> 6
    return h


def finalize_joaat(h: int) -> int:
    h = (h + ((h << 3) & 0xFFFFFFFF)) & 0xFFFFFFFF
    h ^= h >> 11
    h = (h + ((h << 15) & 0xFFFFFFFF)) & 0xFFFFFFFF
    return h


def joaat(s: str) -> int:
    return finalize_joaat(partial_joaat_bytes(s.lower().encode("ascii", "ignore"), 0))


# ---------------------------------------------------------------------------
# TSV helpers
# ---------------------------------------------------------------------------
def tsv_escape(val: Any) -> str:
    if val is None:
        return ""
    s = str(val)
    if "\t" in s or "\r" in s or "\n" in s or "\\" in s:
        s = s.replace("\\", "\\\\").replace("\t", "\\t").replace("\r", "\\r").replace("\n", "\\n")
    return s


def write_tsv(path: str, cols: List[str], rows: Iterable[List[Any]]) -> int:
    cnt = 0
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(cols) + "\n")
        for row in rows:
            f.write("\t".join(tsv_escape(v) for v in row) + "\n")
            cnt += 1
    return cnt


# ---------------------------------------------------------------------------
# Vocabularies & filters (strict anti-false-positive rules)
# ---------------------------------------------------------------------------
NAME_LIKE_RE = re.compile(r"^[A-Z][a-zA-Z'.-]+(?: [A-Z][a-zA-Z'.-]+){0,3}$")
PROPER_SINGLE_RE = re.compile(r"^[A-Z][a-z]{2,18}(?:'[A-Z][a-z]+)?$")
PROPER_FULL_RE = re.compile(r"^[A-Z][a-z]{2,16}(?: [A-Z][a-z]{2,16})$")

# Reject non-character UI/item/action/place labels in Layer 2 (JOAAT text match)
JOAAT_STOPWORDS: Set[str] = {
    "player", "default", "reset", "threaten", "cash", "on", "off", "yes", "no", "none",
    "next", "back", "skip", "quit", "exit", "save", "load", "help", "map", "menu", "info",
    "start", "stop", "open", "close", "wait", "hold", "grab", "drop", "take", "give",
    "look", "walk", "run", "jump", "swim", "drive", "fly", "fire", "aim", "shoot", "kill",
    "talk", "enter", "leave", "follow", "attack", "defend", "hide", "search", "check",
    "buy", "sell", "pay", "eat", "drink", "sleep", "rest", "sit", "stand", "move", "go",
    "locked", "unlocked", "empty", "full", "active", "ready", "done", "failed", "passed",
    "won", "lost", "tie", "draw", "new", "old", "high", "low", "fast", "slow", "left",
    "right", "up", "down", "north", "south", "east", "west", "inside", "outside", "home",
    "work", "shop", "bar", "club", "gym", "bank", "hotel", "motel", "house", "office",
    "car", "bike", "boat", "plane", "heli", "truck", "van", "bus", "taxi", "train",
    "gun", "rifle", "pistol", "shotgun", "knife", "bomb", "armor", "ammo", "item", "cash",
    "money", "food", "water", "beer", "wine", "coffee", "soda", "pizza", "burger", "taco",
    "phone", "radio", "camera", "watch", "bag", "box", "key", "door", "gate", "window",
    "white", "black", "red", "blue", "green", "yellow", "pink", "gold", "silver", "gray",
    "grey", "brown", "orange", "purple", "standard", "custom", "classic", "modern",
    "casual", "formal", "sport", "street", "urban", "retro", "vintage", "luxury",
    "medium", "small", "large", "light", "dark", "heavy", "soft", "hard", "hot", "cold",
    "morning", "noon", "evening", "night", "today", "tomorrow", "yesterday", "summer",
    "winter", "spring", "fall", "sunny", "rain", "fog", "clear", "storm", "wind",
    "story", "online", "arcade", "race", "match", "round", "level", "score", "bonus",
    "speed", "power", "health", "stamina", "focus", "energy", "strength", "balance",
    "music", "sound", "audio", "voice", "text", "video", "screen", "camera", "display",
    "quality", "normal", "easy", "hard", "auto", "manual", "local", "global", "public",
    "private", "cancel", "confirm", "accept", "decline", "invite", "join", "warn", "greet",
    "insult", "rob", "steal", "loot", "hack", "burn", "destroy", "detonate", "deliver",
    "escort", "chase", "escape", "survive", "win", "lose", "finish", "retry", "replay",
    "continue", "pause", "resume", "settings", "options", "controls", "credits", "stats",
    "break free", "give up", "on foot", "you won", "final chapter", "cooking", "driving",
    "shooting", "fishing", "hunting", "hiking", "surfing", "boxing", "dancing", "singing",
    "reading", "writing", "playing", "waiting", "resting", "working", "eating", "drinking",
    "story only", "fast walk", "accessible combat", "rack", "opponent", "bears", "feel",
    "reception", "shake", "interrupt", "with lime", "take hand", "find", "return",
    "approach", "challenge", "restart lap", "velodrome", "hamlet", "waning sands",
    "vice city", "leonida", "ambrosia", "port gellhorn", "grassrivers", "mount kalaga",
    "jason and lucia", "coffee shop", "gun store", "hotel guest", "army tanker",
}

# Reject common English words / titles / interjections / places in Layer 5 (self-intro / vocative)
DIALOGUE_NAME_STOPWORDS: Set[str] = {
    # Pronouns / verbs / adjectives / adverbs often after "I'm " or before ","
    "sorry", "fine", "good", "great", "okay", "ok", "alright", "here", "there", "ready",
    "back", "done", "free", "home", "sure", "right", "wrong", "dead", "alive", "crazy",
    "mad", "angry", "happy", "sad", "tired", "hungry", "thirsty", "sick", "hurt", "blind",
    "deaf", "mute", "dumb", "stupid", "smart", "cool", "warm", "cold", "hot", "wet", "dry",
    "clean", "dirty", "safe", "lost", "late", "early", "new", "old", "young", "big", "small",
    "tall", "short", "fat", "thin", "rich", "poor", "busy", "bored", "scared", "afraid",
    "serious", "kidding", "joking", "lying", "trying", "going", "coming", "leaving",
    "staying", "waiting", "looking", "watching", "talking", "calling", "asking", "telling",
    "saying", "doing", "making", "taking", "giving", "getting", "putting", "running",
    "walking", "driving", "flying", "riding", "sitting", "standing", "sleeping", "eating",
    "drinking", "smoking", "drinking", "fighting", "shooting", "killing", "dying", "living",
    "working", "playing", "winning", "losing", "just", "only", "still", "even", "never",
    "always", "maybe", "really", "actually", "literally", "basically", "probably", "totally",
    "finally", "please", "thanks", "thank", "welcome", "hello", "hey", "hi", "yo", "yeah",
    "yes", "yep", "nah", "nope", "well", "now", "then", "wait", "stop", "hold", "look",
    "listen", "hear", "see", "know", "think", "mean", "guess", "bet", "hope", "wish", "love",
    "hate", "like", "need", "want", "feel", "seem", "keep", "let", "help", "save", "move",
    "come", "step", "get", "put", "take", "give", "bring", "grab", "drop", "throw", "catch",
    "open", "close", "shut", "turn", "push", "pull", "kick", "hit", "cut", "tie", "burn",
    "break", "fix", "check", "find", "show", "tell", "ask", "call", "meet", "follow", "watch",
    "hurry", "relax", "chill", "calm", "easy", "careful", "quiet", "loud", "nice", "sweet",
    "pretty", "ugly", "bad", "worse", "worst", "best", "better", "real", "true", "false",
    "fake", "same", "next", "last", "first", "second", "third", "only", "other", "more",
    "less", "much", "many", "some", "any", "all", "both", "none", "nothing", "something",
    "anything", "everything", "someone", "anyone", "everyone", "nobody", "somebody",
    "anybody", "everybody", "time", "day", "night", "morning", "evening", "week", "month",
    "year", "today", "tonight", "tomorrow", "yesterday", "forever", "already", "again",
    "away", "down", "over", "under", "around", "inside", "outside", "behind", "ahead",
    # Generic forms of address / roles / slang
    "man", "men", "woman", "women", "guy", "guys", "girl", "girls", "boy", "boys", "kid",
    "kids", "baby", "babe", "honey", "darling", "sweetheart", "sweetie", "sugar", "love",
    "dear", "friend", "friends", "buddy", "pal", "mate", "bro", "brah", "bruh", "brother",
    "sis", "sister", "dude", "homie", "fam", "cuz", "cousin", "uncle", "aunt", "mom", "mama",
    "mother", "dad", "papa", "father", "son", "daughter", "wife", "husband", "lady", "ladies",
    "miss", "mrs", "mister", "sir", "maam", "madam", "boss", "chief", "cap", "captain",
    "sarge", "sergeant", "officer", "cop", "cops", "guard", "guards", "doc", "doctor",
    "nurse", "judge", "lawyer", "preacher", "priest", "pastor", "coach", "champ", "king",
    "queen", "prince", "princess", "lord", "god", "jesus", "christ", "satan", "devil",
    "hell", "heaven", "damn", "shit", "fuck", "bitch", "ass", "asshole", "bastard", "fool",
    "idiot", "moron", "jerk", "creep", "freak", "psycho", "weirdo", "loser", "winner",
    "killer", "dealer", "thief", "robber", "snitch", "rat", "pig", "dog", "cat", "bird",
    "fish", "bear", "wolf", "lion", "tiger", "snake", "cow", "bull", "horse", "goat",
    "chicken", "turkey", "duck", "monkey", "ape", "bug", "fly", "bee", "ant", "star", "sun",
    "moon", "earth", "sky", "rain", "wind", "fire", "ice", "water", "rock", "sand", "dirt",
    "gold", "silver", "iron", "steel", "lead", "silk", "cash", "money", "dope", "weed",
    "coke", "meth", "crack", "booze", "beer", "wine", "rum", "gin", "vodka", "whiskey",
    "coffee", "tea", "milk", "juice", "soda", "pizza", "burger", "taco", "cake", "pie",
    "inmate", "prisoner", "cellmate", "tourist", "local", "stranger", "guest", "host",
    "player", "driver", "pilot", "teller", "clerk", "vendor", "staff", "crew", "member",
    "agent", "ranger", "sheriff", "deputy", "marshal", "trooper", "warden", "captain",
    "partner", "rookie", "veteran", "legend", "hero", "villain", "angel", "ghost", "shadow",
    "monster", "beast", "devil", "demon", "saint", "sinner", "fool", "clown", "punk", "thug",
    "bouncer", "dancer", "singer", "dj", "rapper", "artist", "model", "actor", "star",
    "barber", "stylist", "cook", "chef", "baker", "maid", "valet", "butler", "hacker",
    "nerd", "geek", "jock", "hippie", "biker", "skater", "surfer", "racer", "hunter",
    "farmer", "sailor", "soldier", "marine", "ninja", "pirate", "cowboy", "bandit",
    # Brands / places / planets / UI words in final:>=650
    "vice", "city", "beach", "keys", "key", "leonida", "miami", "florida", "america",
    "american", "spanish", "english", "french", "creole", "cuban", "haitian", "russian",
    "italian", "german", "chinese", "japanese", "mexican", "colombian", "jamaican",
    "gellhorn", "ambrosia", "kalaga", "grassrivers", "watson", "hamlet", "starlet",
    "waning", "sands", "north", "south", "east", "west", "port", "mount", "lake", "river",
    "bay", "island", "park", "street", "road", "avenue", "highway", "bridge", "airport",
    "station", "prison", "jail", "county", "state", "federal", "national", "royal",
    "venus", "mars", "uranus", "saturn", "jupiter", "mercury", "neptune", "pluto",
    "monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday",
    "january", "february", "march", "april", "may", "june", "july", "august", "september",
    "october", "november", "december", "christmas", "easter", "halloween", "thanksgiving",
    "white", "black", "red", "blue", "green", "yellow", "pink", "brown", "orange", "purple",
    "gray", "grey", "blonde", "silver", "golden", "dark", "light", "bright", "deep",
    "armed", "default", "reset", "normal", "standard", "custom", "classic", "special",
    "gotcha", "respect", "later", "congrats", "understood", "package", "sniper", "chat", "mommy", "daddy",
    "double", "triple", "single", "major", "minor", "super", "ultra", "mega", "mini",
    "bonus", "extra", "total", "final", "speed", "power", "magic", "lucky", "happy",
    "wild", "free", "fast", "slow", "hard", "soft", "rich", "poor", "dirty", "clean",
    "fresh", "royal", "noble", "grand", "great", "prime", "alpha", "beta", "gamma", "delta",
    "omega", "zero", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine",
    "ten", "hundred", "thousand", "million", "billion",
    # Major named chars guarded against false-positive vocative misattribution onto unrelated vh2
    "lucia", "jason", "cal", "brian", "raul", "boobie", "dre'quan", "drequan", "stefanie",
    "yolanda", "caminos", "duval", "gates",
    # Extra short words that collide with common nouns/verbs in dialogue
    "will", "bill", "mark", "jack", "john", "chase", "grace", "hope", "faith", "joy",
    "rose", "lily", "iris", "violet", "ivy", "jade", "ruby", "pearl", "amber", "ash",
    "clay", "cole", "dale", "dean", "drew", "earl", "gene", "glen", "grant", "guy", "hank",
    "heath", "hunt", "kent", "lane", "lee", "max", "miles", "nick", "page", "park", "paul",
    "ray", "reed", "rob", "roy", "russ", "sam", "scott", "sean", "seth", "skip", "troy",
    "van", "wade", "ward", "way", "west", "wood", "york", "dawn", "eve", "fay", "fern",
    "flora", "gail", "ginger", "hazel", "holly", "june", "kit", "mae", "mel", "may", "mint",
    "olive", "penny", "rain", "robin", "sage", "sky", "skye", "spring", "storm", "summer",
    "sunny", "sue", "tess", "val", "wren", "cash", "buck", "chip", "dick", "don", "frank",
    "bud", "art", "pat", "ted", "tom", "ben", "bob", "dan", "ed", "hal", "jim", "joe",
    "ken", "leo", "lou", "mac", "ned", "ron", "sal", "sid", "stu", "tim", "vic",
    "miss", "deal", "word", "game", "life", "love", "care", "fear", "pain", "hate",
    "play", "work", "rest", "food", "drink", "smoke", "ride", "walk", "talk", "call",
    "look", "face", "hand", "head", "body", "mind", "soul", "heart", "eyes", "ears",
    "back", "side", "line", "part", "spot", "turn", "plan", "idea", "fact", "case",
    "kind", "sort", "type", "form", "rate", "size", "step", "pass", "shot", "drop",
    "load", "pack", "kick", "push", "pull", "grab", "hold", "keep", "take", "give",
    "make", "have", "come", "stay", "move", "stop", "exit", "save", "wait", "hear",
    "read", "know", "want", "need", "feel", "seem", "mean", "sure", "okay", "yeah",
    "nah", "damn", "fuck", "shit", "bitch", "crap", "bull", "dude", "mama", "papa",
    "babe", "baby", "home", "town", "club", "shop", "bank", "jail", "cell", "yard",
    "room", "hall", "wall", "door", "gate", "roof", "deck", "dock", "boat", "ship",
    "bike", "cars", "vans", "cops", "feds", "thug", "punk", "gang", "crew", "boss",
    "chef", "cook", "guru", "yogi", "nerd", "dork", "simp", "karen", "chad", "bro",
    "real", "fake", "true", "good", "evil", "cool", "sick", "dope", "fire", "lit",
    "dead", "live", "free", "paid", "sold", "left", "right", "high", "low", "fast",
    "slow", "hard", "soft", "warm", "cold", "long", "tall", "wide", "deep", "full",
    "open", "shut", "lost", "safe", "mine", "ours", "your", "ours", "some", "none",
    "more", "most", "less", "many", "much", "such", "same", "next", "last", "past",
    "here", "away", "down", "back", "over", "into", "onto", "from", "with", "that",
    "this", "what", "when", "where", "which", "while", "whose", "whom", "them", "they",
    "then", "than", "also", "even", "only", "just", "very", "well", "ever", "once",
    "twice", "soon", "ever", "never", "both", "each", "half", "self", "wise", "wild",
    "mild", "nice", "fine", "cute", "sexy", "hot", "mean", "rude", "kind", "glad",
    "poor", "rich", "hurt", "ill", "fit", "fat", "big", "lil", "old", "new", "raw",
    "wet", "dry", "red", "blue", "tan", "wax", "oil", "gas", "air", "sun", "sea",
    "bay", "sky", "mud", "ice", "ash", "fog", "box", "bag", "hat", "cap", "tie",
    "cup", "mug", "can", "jar", "pan", "pot", "bed", "rug", "key", "map", "pen",
    "gun", "bat", "bar", "gym", "pub", "inn", "spa", "zoo", "lab", "cab", "bus",
    "car", "van", "jet", "dog", "cat", "pig", "cow", "hen", "rat", "bat", "bug",
    "fly", "ant", "bee", "owl", "fox", "elk", "ram", "yak", "cod", "eel", "nut",
    "pea", "egg", "ham", "jam", "tea", "ale", "rum", "gin", "pie", "bun", "fig",
    "rip", "god", "jesus", "lord", "holy", "dude", "bruh", "mate", "folks", "yall",
    "guys", "girls", "boys", "kids", "bros", "hoes", "pigs", "feds", "cops", "rats",
    "chicks", "bitches", "bastards", "assholes", "idiots", "morons", "motherfucker",
    "fucker", "dickhead", "dipshit", "dumbass", "jackass", "bullshit", "goddamn",
    "hell", "heck", "whoa", "wow", "yay", "aww", "ooh", "ugh", "huh", "hmm", "pss",
    "psst", "shh", "hey", "bye", "cya", "yup", "yep", "nah", "nope", "nope", "sure",
    "fine", "cool", "neat", "darn", "dang", "geez", "jeez", "lordy", "christ", "amen",
    "oops", "ouch", "yikes", "bam", "pow", "bang", "boom", "pop", "snap", "zap",
    "alright", "okay", "okie", "okey", "kiddo", "champ", "chief", "sport", "slick",
    "tiger", "honey", "sugar", "angel", "sunny", "lucky", "buddy", "pal", "amigo",
    "papi", "mami", "hermano", "hermana", "senor", "senora", "senorita", "chica",
    "chico", "loco", "loca", "puta", "puto", "cabron", "pendejo", "mierda", "dios",
    "madre", "padre", "hola", "adios", "gracias", "por", "favor", "esta", "este",
    "eso", "aqui", "alla", "bien", "mal", "muy", "mas", "pero", "como", "para",
    "todo", "nada", "solo", "algo", "bueno", "malo", "chulo", "papa", "mama",
    "tengo", "vamos", "dale", "mira", "oye", "verdad", "claro", "basta", "cuidado",
    "policia", "dinero", "casa", "agua", "vida", "amor", "gente", "amigo", "amiga",
    "mujer", "hombre", "nino", "nina", "perro", "gato", "diablo", "cielo", "mundo",
    "santo", "santa", "bonita", "bonito", "guapo", "guapa", "feo", "fea", "gordo",
    "gorda", "flaco", "flaca", "negro", "negra", "blanco", "blanca", "verde", "azul",
    "rojo", "roja", "rosa", "gris", "oro", "plata", "sol", "luna", "mar", "rio",
    "calle", "playa", "isla", "ciudad", "pueblo", "pais", "mundo", "tiempo", "noche",
    "tarde", "manana", "ahora", "luego", "nunca", "siempre", "mucho", "poco", "otro",
    "otra", "mismo", "misma", "nuevo", "nueva", "viejo", "vieja", "grande", "pequeno",
    "alto", "alta", "bajo", "baja", "rapido", "lento", "fuerte", "debil", "feliz",
    "triste", "loco", "loca", "tonto", "tonta", "listo", "lista", "seguro", "segura",
    "claro", "libre", "lleno", "vacio", "abierto", "cerrado", "limpio", "sucio",
    "caliente", "frio", "dulce", "amargo", "caro", "barato", "facil", "dificil",
    # Non-name words commonly appearing in story000:593 / final >= 650
    "armed", "hood", "chef", "cook", "host", "guest", "nurse", "maid", "valet", "pilot",
    "driver", "guard", "clerk", "vendor", "dealer", "hacker", "biker", "racer", "boxer",
    "hunter", "farmer", "lawyer", "judge", "mayor", "doctor", "agent", "ranger", "miner",
    "baker", "butler", "model", "actor", "singer", "dancer", "artist", "barber", "guide",
    "owner", "staff", "squad", "union", "corps", "media", "press", "radio", "music",
    "video", "photo", "studio", "center", "centre", "plaza", "tower", "manor", "villa",
    "lodge", "motel", "hotel", "diner", "grill", "bistro", "cafe", "salon", "shop",
    "mart", "store", "depot", "market", "mall", "bank", "vault", "trust", "fund",
    "corp", "inc", "ltd", "llc", "group", "team", "club", "crew", "gang", "pack",
    "mob", "ring", "clan", "tribe", "sect", "cult", "order", "house", "home", "base",
    "camp", "fort", "post", "port", "pier", "dock", "yard", "farm", "ranch", "mine",
    "mill", "plant", "works", "labs", "tech", "soft", "data", "link", "sync", "core",
    "edge", "zone", "area", "site", "spot", "view", "peak", "hill", "vale", "glen",
    "wood", "pine", "palm", "oak", "elm", "ash", "reed", "moss", "fern", "rock",
    "stone", "sand", "clay", "dust", "coal", "salt", "lime", "mint", "sage", "herb",
    "spice", "sugar", "honey", "cream", "milk", "butter", "cheese", "bread", "toast",
    "pasta", "rice", "corn", "bean", "meat", "beef", "pork", "lamb", "fish", "crab",
    "shrimp", "clam", "soup", "stew", "salad", "sauce", "gravy", "cake", "tart", "pie",
    "donut", "cookie", "candy", "gum", "beer", "wine", "soda", "cola", "juice", "water",
    "ice", "steam", "smoke", "flame", "spark", "flash", "light", "shade", "glow", "beam",
    "wave", "tide", "surf", "foam", "mist", "haze", "fog", "cloud", "rain", "snow",
    "hail", "sleet", "frost", "wind", "gale", "gust", "breeze", "storm", "flood", "quake",
    "earth", "world", "globe", "space", "orbit", "star", "comet", "nova", "lunar", "solar",
    "metal", "glass", "brick", "wood", "paper", "cloth", "linen", "denim", "nylon", "latex",
    "vinyl", "plush", "suede", "satin", "velvet", "cotton", "wool", "silk", "lace", "mesh",
    "gold", "brass", "bronze", "copper", "chrome", "nickel", "titan", "cobalt", "pearl",
    "amber", "coral", "ivory", "ebony", "jade", "onyx", "opal", "ruby", "topaz", "quartz",
    "azure", "cyan", "teal", "aqua", "navy", "indigo", "violet", "lilac", "plum", "berry",
    "cherry", "peach", "mango", "lemon", "melon", "apple", "grape", "olive", "sage", "moss",
    "khaki", "beige", "taupe", "cream", "ivory", "slate", "steel", "smoke", "charcoal",
    "bronze", "copper", "rust", "rose", "blush", "coral", "salmon", "maroon", "crimson",
    "scarlet", "garnet", "umber", "ochre", "amber", "honey", "wheat", "linen", "sand",
    "dusk", "dawn", "noon", "night", "winter", "spring", "summer", "autumn", "fall",
    "north", "south", "east", "west", "upper", "lower", "inner", "outer", "front", "rear",
    "major", "minor", "prime", "first", "final", "last", "next", "back", "side", "main",
    "high", "low", "wide", "long", "tall", "short", "thin", "slim", "trim", "neat",
    "tidy", "clean", "clear", "pure", "true", "real", "full", "half", "open", "shut",
    "safe", "sure", "calm", "cool", "warm", "cold", "mild", "wild", "bold", "firm",
    "hard", "soft", "smooth", "rough", "sharp", "dull", "flat", "steep", "deep", "dark",
    "light", "bright", "pale", "rich", "poor", "rare", "fine", "good", "well", "best",
    "evil", "bad", "poor", "sick", "dead", "live", "free", "busy", "lazy", "slow", "fast",
    "quick", "swift", "keen", "kind", "nice", "sweet", "cute", "fair", "glad", "proud",
    "brave", "wise", "smart", "sharp", "loud", "quiet", "still", "soft", "calm", "mild",
    "young", "fresh", "crisp", "dry", "wet", "damp", "hot", "warm", "cool", "cold", "icy",
    "sunny", "rainy", "foggy", "windy", "dusty", "muddy", "sandy", "rocky", "hilly", "flat",
    "plain", "grand", "great", "huge", "giant", "tiny", "mini", "micro", "macro", "mega",
    "ultra", "super", "hyper", "cyber", "retro", "turbo", "nitro", "hydro", "aero", "astro",
    "multi", "inter", "intra", "trans", "cross", "over", "under", "anti", "auto", "semi",
    "para", "meta", "poly", "mono", "dual", "solo", "trio", "quad", "pent", "hexa", "octa",
    "deca", "kilo", "nano", "pico", "zero", "null", "void", "none", "unit", "item", "part",
    "tool", "gear", "kit", "set", "pack", "case", "box", "bag", "bin", "tub", "vat", "can",
    "cup", "mug", "jug", "jar", "pot", "pan", "lid", "cap", "top", "end", "tip", "nib",
    "bit", "pin", "peg", "rod", "bar", "ray", "arc", "orb", "dot", "pad", "mat", "rug",
    "bed", "cot", "tab", "tag", "map", "log", "key", "code", "lock", "bolt", "nut", "nail",
    "wire", "cord", "rope", "belt", "band", "ring", "loop", "hook", "clip", "snap", "zip",
    "slot", "hole", "gap", "pit", "cut", "rip", "tear", "dent", "bump", "spot", "mark",
    "sign", "flag", "seal", "star", "icon", "logo", "name", "word", "text", "line", "page",
    "book", "note", "memo", "list", "plan", "file", "data", "info", "news", "fact", "rule",
    "law", "act", "bill", "tax", "fee", "fine", "cost", "rate", "rent", "loan", "debt",
    "cash", "coin", "gold", "bank", "fund", "bond", "risk", "loss", "gain", "sale", "deal",
    "bid", "buy", "pay", "owe", "tip", "tip", "job", "gig", "task", "work", "duty", "role",
    "post", "rank", "care", "cure", "aid", "help", "save", "risk", "harm", "pain", "ache",
    "burn", "itch", "rash", "cold", "flu", "bug", "germ", "dose", "pill", "drug", "herb",
    "shot", "test", "scan", "exam", "quiz", "game", "play", "race", "bout", "duel", "war",
    "riot", "raid", "trap", "plot", "plan", "ploy", "scam", "hoax", "lie", "fib", "myth",
    "tale", "lore", "song", "tune", "beat", "note", "tone", "hymn", "poem", "joke", "pun",
    "quip", "slam", "diss", "rant", "rave", "yell", "call", "ring", "beep", "buzz", "hum",
    "sigh", "gasp", "sob", "cry", "weep", "grin", "wink", "nod", "bow", "wave", "clap",
    "kiss", "hug", "pat", "tap", "rub", "hit", "slap", "kick", "stab", "shoot", "kill",
    "die", "rot", "live", "grow", "rise", "fall", "sink", "swim", "dive", "jump", "leap",
    "hop", "skip", "run", "jog", "walk", "pace", "step", "trip", "slip", "skid", "spin",
    "turn", "roll", "flip", "flop", "drop", "pour", "drip", "leak", "flow", "gush", "rush",
    "dash", "dart", "race", "zoom", "soar", "fly", "ride", "sail", "row", "pad", "camp",
    "park", "stay", "wait", "stop", "halt", "rest", "nap", "doze", "snooze", "wake",
    "eat", "chew", "bite", "lick", "sip", "gulp", "suck", "spit", "cook", "bake", "fry",
    "boil", "roast", "grill", "toast", "brew", "mix", "stir", "chop", "dice", "peel",
    "wash", "wipe", "dust", "sweep", "mop", "scrub", "wax", "buff", "iron", "fold", "sew",
    "knit", "mend", "fix", "patch", "tape", "glue", "nail", "bolt", "weld", "saw", "cut",
    "sand", "paint", "stain", "seal", "coat", "wrap", "pack", "load", "haul", "lift",
    "toss", "hurl", "lob", "pass", "kick", "punt", "hit", "bat", "bowl", "putt", "dunk",
    "block", "guard", "save", "score", "win", "lose", "tie", "draw", "quit", "fold",
    "bet", "call", "raise", "deal", "shuffle", "cut", "roll", "spin", "move", "take",
    "find", "seek", "hunt", "fish", "trap", "snare", "catch", "keep", "hold", "grab",
    "snatch", "steal", "rob", "loot", "pick", "pluck", "pull", "yank", "tug", "drag",
    "push", "shove", "ram", "slam", "bang", "crash", "smash", "crush", "bend", "twist",
    "snap", "pop", "crack", "chip", "nick", "dent", "scratch", "scuff", "stain", "smear",
    "blot", "drip", "spill", "splash", "spray", "mist", "fog", "blur", "dim", "fade",
    "glow", "shine", "gleam", "glint", "spark", "flare", "blaze", "burn", "char", "scorch",
    "melt", "thaw", "freeze", "chill", "cool", "warm", "heat", "boil", "steam", "smoke",
    "choke", "cough", "sneeze", "yawn", "snore", "burp", "fart", "puke", "bleed", "sweat",
    "blush", "pale", "faint", "dizzy", "numb", "sore", "stiff", "weak", "frail", "ill",
    "sick", "mad", "glad", "sad", "shy", "coy", "sly", "wry", "dry", "raw", "odd", "bad",
    "ace", "pro", "vet", "newb", "noob", "rook", "boss", "king", "czar", "duke", "earl",
    "lord", "lady", "dame", "maid", "lass", "lad", "kid", "tot", "cub", "pup", "kit",
    "colt", "foal", "calf", "lamb", "fawn", "joey", "chick", "duck", "gosling", "piglet",
    "kitty", "puppy", "bunny", "teddy", "dolly", "binky", "blanky", "potty", "tummy",
    "belly", "booty", "booby", "titty", "pussy", "dicky", "cocky", "horny", "nasty",
    "dirty", "filthy", "kinky", "freaky", "trashy", "classy", "sassy", "bossy", "nosy",
    "pushy", "moody", "broody", "loopy", "goofy", "doofy", "silly", "dorky", "nerdy",
    "geeky", "corny", "cheesy", "tacky", "wacky", "zany", "crazy", "nutty", "batty",
    "loony", "balmy", "dippy", "giddy", "dizzy", "woozy", "boozy", "tipsy", "drunk",
    "stoned", "baked", "fried", "wired", "tired", "burnt", "spent", "broke", "bust",
    "flat", "dead", "done", "gone", "lost", "shot", "beat", "whipped", "toasted",
    "cooked", "roast", "baked", "steamed", "boiled", "pickled", "salted", "peppered",
    "spiced", "sugared", "iced", "chilled", "frozen", "melted", "cracked", "broken",
    "busted", "smashed", "crushed", "wrecked", "ruined", "trashed", "wasted", "fucked",
    "damned", "cursed", "blessed", "saved", "loved", "hated", "liked", "wanted", "needed",
    "missed", "kissed", "hugged", "held", "kept", "left", "sent", "lent", "bent", "spent",
    "rent", "pent", "vent", "dent", "tent", "cent", "went", "meant", "built", "spilt",
    "felt", "dealt", "knelt", "dwelt", "dreamt", "learnt", "burnt", "slept", "swept",
    "wept", "crept", "kept", "leapt", "paid", "laid", "said", "made", "bade", "had",
    "did", "got", "sat", "ran", "won", "begun", "sung", "rung", "hung", "swung", "clung",
    "flung", "stung", "wrung", "drunk", "shrunk", "stunk", "sunk", "spun", "struck",
    "stuck", "dug", "fought", "bought", "brought", "sought", "thought", "caught", "taught",
    "found", "bound", "wound", "ground", "heard", "sold", "told", "held", "led", "fed",
    "bled", "fled", "bred", "sped", "read", "shot", "lost", "cost", "cast", "cut", "put",
    "shut", "hurt", "burst", "hit", "fit", "bit", "lit", "quit", "split", "knit", "spit",
    "set", "let", "bet", "wet", "met", "get", "yet", "net", "pet", "jet", "vet", "rot",
    "got", "hot", "lot", "not", "pot", "dot", "cot", "jot", "tot", "sod", "rod", "nod",
    "mod", "pod", "cod", "god", "log", "fog", "hog", "bog", "cog", "dog", "jog", "tog",
    "sob", "mob", "rob", "bob", "cob", "gob", "hob", "lob", "job", "fob", "sub", "tub",
    "pub", "hub", "rub", "cub", "dub", "nub", "bud", "cud", "dud", "mud", "sud", "bug",
    "dug", "hug", "jug", "lug", "mug", "pug", "rug", "tug", "gum", "hum", "mum", "rum",
    "sum", "bum", "fun", "gun", "nun", "pun", "run", "sun", "bun", "dun", "gut", "hut",
    "jut", "nut", "rut", "tut", "cup", "pup", "sup", "yup", "bit", "hit", "kit", "lit",
    "nit", "pit", "sit", "wit", "zit", "bid", "did", "hid", "kid", "lid", "mid", "rid",
    "big", "dig", "fig", "gig", "jig", "pig", "rig", "wig", "zig", "dim", "him", "rim",
    "vim", "bin", "din", "fin", "gin", "kin", "pin", "sin", "tin", "win", "dip", "hip",
    "lip", "nip", "pip", "rip", "sip", "tip", "yip", "zip", "fix", "mix", "nix", "pix",
    "six", "bad", "dad", "fad", "gad", "had", "lad", "mad", "pad", "rad", "sad", "tad",
    "bag", "gag", "hag", "jag", "lag", "nag", "rag", "sag", "tag", "wag", "zag", "cam",
    "dam", "ham", "jam", "ram", "tam", "yam", "ban", "can", "fan", "man", "pan", "ran",
    "tan", "van", "cap", "gap", "lap", "map", "nap", "pap", "rap", "sap", "tap", "yap",
    "zap", "bat", "cat", "fat", "hat", "mat", "pat", "rat", "sat", "tat", "vat", "cab",
    "dab", "fab", "gab", "jab", "lab", "nab", "tab", "fax", "lax", "max", "sax", "tax",
    "wax", "bay", "day", "gay", "hay", "jay", "lay", "may", "nay", "pay", "ray", "say",
    "way", "yea", "bye", "dye", "eye", "lye", "rye", "aye", "bow", "cow", "how", "low",
    "mow", "now", "pow", "row", "sow", "tow", "vow", "wow", "box", "fox", "lox", "pox",
    "boy", "coy", "joy", "soy", "toy", "buy", "guy", "cry", "dry", "fly", "fry", "pry",
    "shy", "sky", "sly", "spy", "sty", "try", "wry", "beg", "keg", "leg", "peg", "bed",
    "fed", "led", "red", "wed", "zed", "den", "hen", "men", "pen", "ten", "yen", "zen",
    "bet", "get", "jet", "let", "met", "net", "pet", "set", "vet", "wet", "yet", "dew",
    "few", "hew", "jew", "mew", "new", "pew", "sew", "yew", "hey", "key", "hex", "sex",
    "vex", "car", "bar", "far", "jar", "mar", "par", "tar", "war", "ear", "oar", "her",
    "per", "fir", "sir", "for", "nor", "fur", "cur", "bur", "air", "urn", "elf", "ink",
    "oak", "owl", "elk", "emu", "ape", "asp", "ant", "bee", "boa", "cod", "doe", "eel",
    "ewe", "gnu", "hen", "jay", "koi", "orb", "ore", "pie", "rye", "ski", "spa", "tea",
    "toe", "urn", "via", "yea", "yew", "zip", "zoo", "ace", "act", "add", "age", "ago",
    "aid", "ail", "aim", "ale", "all", "amp", "and", "any", "arc", "are", "ark", "arm",
    "art", "ash", "ask", "ate", "auk", "awe", "awl", "awn", "axe", "aye", "ego", "end",
    "era", "ere", "erg", "err", "eve", "far", "fed", "fee", "fen", "few", "fib", "fig",
    "fin", "fit", "foe", "fop", "for", "fro", "fry", "gad", "gas", "get", "gig", "gin",
    "got", "gum", "gun", "gut", "had", "ham", "has", "hat", "hay", "hem", "her", "hew",
    "hey", "hid", "him", "hip", "his", "hit", "hoe", "hop", "hot", "how", "hub", "hue",
    "hug", "huh", "hum", "hut", "ice", "icy", "ill", "imp", "inn", "ion", "ire", "irk",
    "ism", "its", "ivy", "jab", "jam", "jar", "jaw", "jay", "jet", "jig", "job", "jog",
    "jot", "joy", "jug", "jut", "keg", "ken", "key", "kid", "kin", "kit", "lab", "lac",
    "lad", "lag", "lam", "lap", "law", "lax", "lay", "lea", "led", "lee", "leg", "let",
    "lid", "lie", "lip", "lit", "lob", "log", "lop", "lot", "low", "lug", "lye", "mad",
    "man", "map", "mar", "mat", "maw", "may", "men", "met", "mew", "mid", "mix", "mob",
    "mod", "mop", "mow", "mud", "mug", "mum", "nab", "nag", "nap", "nay", "net", "new",
    "nib", "nil", "nip", "nit", "nob", "nod", "nor", "not", "now", "nub", "nun", "nut",
    "oaf", "oak", "oar", "oat", "odd", "ode", "off", "oft", "ohm", "oil", "old", "ole",
    "one", "opt", "orb", "ore", "ort", "our", "out", "ova", "owe", "owl", "own", "pad",
    "pal", "pan", "pap", "par", "pat", "paw", "pay", "pea", "peg", "pen", "pep", "per",
    "pet", "pew", "phi", "pie", "pig", "pin", "pip", "pit", "ply", "pod", "poi", "pop",
    "pot", "pow", "pro", "pry", "pub", "pug", "pun", "pup", "pus", "put", "pyx", "qua",
    "rad", "rag", "rah", "ram", "ran", "rap", "rat", "raw", "ray", "red", "ref", "rep",
    "rev", "rib", "rid", "rig", "rim", "rip", "rob", "rod", "roe", "rot", "row", "rub",
    "rue", "rug", "rum", "run", "rut", "rye", "sac", "sad", "sag", "sap", "sat", "saw",
    "sax", "say", "sea", "sec", "see", "set", "sew", "she", "shy", "sic", "sin", "sip",
    "sir", "sis", "sit", "six", "ski", "sky", "sly", "sob", "sod", "sol", "son", "sop",
    "sot", "sow", "sox", "soy", "spa", "spy", "sty", "sub", "sue", "sum", "sun", "sup",
    "tab", "tad", "tag", "tan", "tap", "tar", "tat", "tau", "tax", "tea", "ted", "tee",
    "ten", "the", "thy", "tic", "tie", "tin", "tip", "tit", "toe", "tog", "tom", "ton",
    "too", "top", "tor", "tot", "tow", "toy", "try", "tub", "tug", "tun", "tut", "two",
    "ugh", "ump", "urn", "use", "van", "vat", "vet", "vex", "via", "vie", "vig", "vim",
    "vow", "wad", "wag", "wan", "war", "was", "wax", "way", "web", "wed", "wee", "wen",
    "wet", "who", "why", "wig", "win", "wit", "woe", "wok", "won", "woo", "wow", "wry",
    "yak", "yam", "yap", "yaw", "yea", "yen", "yep", "yes", "yet", "yew", "yin", "yip",
    "yon", "you", "yow", "zap", "zed", "zee", "zen", "zig", "zip", "zit", "zoo",
}

ROLE_CRACK_WORDS: List[str] = sorted(
    {
        "GUARD", "COP", "OFFICER", "SWAT", "TELLER", "CUSTOMER", "CLERK", "MANAGER", "OWNER", "BOSS",
        "DRIVER", "PILOT", "CAPTAIN", "DOCTOR", "NURSE", "LAWYER", "DEALER", "BUYER", "SELLER",
        "BARTENDER", "BOUNCER", "WAITRESS", "WAITER", "HOSTESS", "HOST", "CHEF", "COOK", "MECHANIC",
        "THUG", "GOON", "GANG", "LEADER", "TARGET", "HOSTAGE", "WITNESS", "VICTIM", "SUSPECT",
        "PRISONER", "INMATE", "CELLMATE", "WARDEN", "AGENT", "FED", "FBI", "DEA", "SOLDIER", "MERC",
        "DANCER", "STRIPPER", "SINGER", "DJ", "PRODUCER", "DIRECTOR", "ACTOR", "MODEL", "REPORTER",
        "CAMERAMAN", "SECURITY", "BODYGUARD", "HENCHMAN", "SNIPER", "GUNNER", "LOOKOUT", "SPOTTER",
        "PASSENGER", "BIKER", "RACER", "COACH", "TRAINER", "REFEREE", "ANNOUNCER", "COMMENTATOR",
        "VENDOR", "SHOPKEEPER", "CASHIER", "BARISTA", "RECEPTIONIST", "SECRETARY", "ASSISTANT",
        "JANITOR", "CLEANER", "WORKER", "FOREMAN", "ENGINEER", "HACKER", "TECH", "SCIENTIST",
        "FISHERMAN", "HUNTER", "RANGER", "LIFEGUARD", "PARAMEDIC", "FIREFIGHTER", "TOURIST",
        "LOCAL", "RESIDENT", "NEIGHBOR", "STRANGER", "MAN", "WOMAN", "GIRL", "GUY", "BOY", "KID",
        "FRIEND", "CLIENT", "VIP", "GUEST", "PED", "NPC", "MALE", "FEMALE", "DISPATCH", "PA",
        "RADIO", "INTERCOM", "VOICE", "SPEAKER", "CREW", "STAFF", "MEMBER", "ENEMY", "ALLY",
        "PARTNER", "BANKGUARD", "PRISONGUARD", "SECURITYGUARD", "STEFANIE", "STEF", "YOLANDA",
        "LUCIA", "JASON", "CAL", "BRIAN", "RAUL", "BOOBIE", "DREQUAN", "WILSON", "JOHNSON", "GATES",
        "ATTENDANT", "BARBER", "STYLIST", "VALET", "MAID", "BUTLER", "SKIPPER", "SAILOR", "DIVER",
        "SURFER", "SKATER", "JOGGER", "TRUCKER", "CABBIE", "PRIEST", "PASTOR", "NUN", "YOGI",
        "INSTRUCTOR", "TEACHER", "STUDENT", "GUIDE", "ANCHOR", "JOURNALIST", "PHOTOGRAPHER",
        "STREAMER", "RAPPER", "MUSICIAN", "COMEDIAN", "PAINTER", "ARTIST", "BOXER", "FIGHTER",
        "GOLFER", "GAMBLER", "POKER", "BOOKIE", "JEWELER", "BANKER", "BROKER", "CEO", "JUDGE",
        "MAYOR", "ACTIVIST", "PROTESTER", "PATRON", "DINER", "SHOPPER", "BYSTANDER", "PARAMEDIC",
        "EMT", "MEDIC", "SURGEON", "PATIENT", "DETECTIVE", "SHERIFF", "DEPUTY", "TROOPER", "MARSHAL",
        "COASTGUARD", "KINGPIN", "HITMAN", "ASSASSIN", "ENFORCER", "LIEUTENANT", "CAPO", "CARTEL",
        "MOBSTER", "PIMP", "ESCORT", "PROSTITUTE", "JUNKIE", "HOMELESS", "BEGGAR", "SMUGGLER",
        "ROBBER", "THIEF", "BURGLAR", "FAN", "CROWD", "AUDIENCE", "HECKLER", "CALLER", "OPERATOR",
        "COHOST", "SPK", "CHAR", "GIRLFRIEND", "BOYFRIEND", "WIFE", "HUSBAND", "MOM", "DAD",
        "BROTHER", "SISTER", "COUSIN", "UNCLE", "AUNT", "A", "B", "C", "D", "E", "F", "G", "H",
        "BRAIDER", "READER", "CARDPLAYER", "BARMAN", "WAITSTAFF", "CONCIERGE", "BELLHOP",
        "RECEPTION", "COUNSELOR", "THERAPIST", "PARAMED", "SECURITY_GUARD", "PRISON_GUARD",
        "BANK_GUARD", "BANK_TELLER", "COP_M", "COP_F", "GUARD_M", "GUARD_F",
        "GANGMEMBER", "GANG_MEMBER", "CREWMEMBER", "CREW_MEMBER", "BIKER_M", "BIKER_F",
        "PRISONER_F", "PRISONER_M", "INMATE_F", "INMATE_M", "CELLMATE_F", "CELLMATE_M",
        "HELI", "SWAT_M", "SWAT_F", "GOON_M", "GOON_F", "MERC_M", "MERC_F", "THUG_M", "THUG_F",
    }
)

CRACK_NUMS: List[str] = (
    [""]
    + [str(i) for i in range(1, 21)]
    + [f"_{i}" for i in range(1, 21)]
    + [f"{i:02d}" for i in range(1, 21)]
    + [f"_{i:02d}" for i in range(1, 21)]
    + ["A", "B", "C", "D", "_A", "_B", "_C", "_D"]
)
CRACK_NUM_BYTES = [(n, n.lower().encode("ascii")) for n in CRACK_NUMS]
ROLE_CRACK_BYTES = [(r, r.lower().encode("ascii")) for r in ROLE_CRACK_WORDS]

# Self-intro and direct vocative regexes for Layer 5
SELF_INTRO_RE = re.compile(
    r"(?:^|[.!?]\s+)(?:I'm|I am|My name is|My name's|Name's|Call me)\s+([A-Z][a-z]{2,16}(?:\s+[A-Z][a-z]{2,16})?)(?:[.,!?]|$)",
)
VOCATIVE_GREET_RE = re.compile(
    r"\b(?:Hey|Yo|'Ey|Ey|Ay|Aye|Hi|Hello|Sup|What's up|Wassup|Listen|Look|Wait|Thanks|Thank you|Sorry|Please|Come on|C'mon|Shut up|Bye|See ya|Peace|Goodnight|Morning|Watch out|Move|Stop|Hold on|Freeze|Help)[,\s]+([A-Z][a-z]{2,16})(?:[.,!?;]|$)"
)
VOCATIVE_START_RE = re.compile(
    r"^(?:~[^~]+~)*([A-Z][a-z]{2,16})(?:,\s+[a-z]|[!?](?:\s|$))"
)
VOCATIVE_STANDALONE_RE = re.compile(r"^(?:~[^~]+~)*([A-Z][a-z]{2,16})[.!]$")
VOCATIVE_END_RE = re.compile(r",\s+([A-Z][a-z]{2,16})[.!?]$")
TAG_STRIP_RE = re.compile(r"~[^~]+~")


def clean_dialogue_text(s: str) -> str:
    return TAG_STRIP_RE.sub("", s).strip()


def is_clean_name_for_joaat(txt: str) -> bool:
    if not (2 <= len(txt) <= 32):
        return False
    if not txt.isascii() or "~" in txt or "." in txt or "?" in txt or "!" in txt or ":" in txt:
        return False
    if any(ch.isdigit() for ch in txt):
        return False
    low = txt.lower().strip()
    if low in JOAAT_STOPWORDS:
        return False
    if not NAME_LIKE_RE.match(txt):
        return False
    return True


def is_clean_proper_name(txt: str) -> bool:
    if not (3 <= len(txt) <= 24):
        return False
    if not txt.isascii() or "~" in txt or "." in txt or "?" in txt or "!" in txt or ":" in txt:
        return False
    if any(ch.isdigit() for ch in txt):
        return False
    parts = txt.split()
    if len(parts) == 1:
        if not PROPER_SINGLE_RE.match(txt):
            return False
        return txt.lower() not in DIALOGUE_NAME_STOPWORDS
    if len(parts) == 2:
        if not PROPER_FULL_RE.match(txt):
            return False
        if parts[0].lower() in JOAAT_STOPWORDS or parts[1].lower() in JOAAT_STOPWORDS:
            return False
        return True
    return False


def main() -> None:
    t0 = time.time()
    os.makedirs(OUT_DIR, exist_ok=True)
    print(f"[1/8] Loading read-only reference tables -> {OUT_DIR}")

    # ------------------------------------------------------------------
    # Load american_all_text.tsv (579,495 rows)
    # ------------------------------------------------------------------
    kh_to_rows: Dict[int, List[int]] = defaultdict(list)
    rows_basic: List[Tuple[str, str, str, int, str, str]] = []  # (record_id, pack, tidx, kh_int, kh_hex, text)
    name_tables_text: Dict[Tuple[str, int], List[Tuple[str, int, str, str]]] = defaultdict(list)  # (pack,tidx) -> [(record_id,kh,kh_hex,text)]
    final_kh_map: Dict[int, Tuple[int, str, str]] = {}  # kh -> (tidx, record_id, text)
    text_joaat_map: Dict[int, Tuple[str, str, str]] = {}  # joaat(variant) -> (orig_text, pack:tidx, kh_hex)
    proper_vocab: Dict[str, Set[str]] = defaultdict(set)  # lower_name -> {source_table}
    proper_canon: Dict[str, str] = {}  # lower_name -> Canonical Case

    with open(AMERICAN_ALL_TEXT_TSV, "r", encoding="utf-8", errors="replace") as f:
        f.readline()
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            if len(p) < 6:
                continue
            pack, tidx_s, _toff, eidx_s, kh_s, txt = p[0], p[1], p[2], p[3], p[4], p[5]
            tidx = int(tidx_s)
            rid = f"{pack}:{tidx_s}:{eidx_s}"
            kh = int(kh_s, 16) if kh_s.startswith(("0x", "0X")) else 0
            ri = len(rows_basic)
            rows_basic.append((rid, pack, tidx_s, kh, kh_s, txt))
            if kh:
                kh_to_rows[kh].append(ri)
            if pack == "final" and kh:
                # Keep non-dialogue tables preferentially for mission display-name lookup
                if kh not in final_kh_map or tidx >= 650:
                    final_kh_map[kh] = (tidx, rid, txt)
            # Candidate name tables: final >= 650 (excluding 924/919/907/912/915/922/926/927/925/909/908/917/1090/1092/1111 item/mod/social catalogs for vocab)
            is_item_catalog = pack == "final" and tidx in {
                907, 908, 909, 912, 915, 917, 919, 922, 924, 925, 926, 927, 1090, 1092, 1111
            }
            is_name_source_table = (pack == "final" and tidx >= 650 and not is_item_catalog) or (pack == "story000" and tidx == 593)
            if is_name_source_table:
                if is_clean_name_for_joaat(txt):
                    name_tables_text[(pack, tidx)].append((rid, kh, kh_s, txt))
                    variants = {
                        txt,
                        txt.replace(" ", "_"),
                        txt.replace(" ", ""),
                        txt.replace("'", ""),
                        txt.replace("'", "").replace(" ", "_"),
                    }
                    for v in variants:
                        vh = joaat(v)
                        if vh not in text_joaat_map:
                            text_joaat_map[vh] = (txt, f"{pack}:{tidx}", kh_s)
                if is_clean_proper_name(txt):
                    low = txt.lower()
                    proper_vocab[low].add(f"{pack}:{tidx}")
                    proper_canon.setdefault(low, txt)

    print(f"  american_all_text: {len(rows_basic):,} rows, {len(text_joaat_map):,} JOAAT name variants, {len(proper_vocab):,} clean proper names ({time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # Load characters.tsv, speaker_display_tags.tsv, voice_profiles.tsv, missions.tsv, speakers.json
    # ------------------------------------------------------------------
    verified_char_by_hash: Dict[int, Dict[str, Any]] = {}
    with open(CHARACTERS_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        idx = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            if len(p) < 4:
                continue
            cid_s = p[idx["character_id"]]
            cname = p[idx["character_name"]]
            if not cname or cname.isdigit() or cname.startswith("0x"):
                continue
            info = {
                "name": cname,
                "char_id": cid_s,
                "gender": p[idx["gender"]] if idx["gender"] < len(p) else "UNKNOWN",
                "role": p[idx["role"]] if idx["role"] < len(p) else "",
                "source": "characters.tsv",
            }
            if cid_s.startswith(("0x", "0X")):
                verified_char_by_hash[int(cid_s, 16)] = info
            if idx["voice_hashes"] < len(p) and p[idx["voice_hashes"]]:
                for vh_s in p[idx["voice_hashes"]].split(","):
                    vh_s = vh_s.strip()
                    if vh_s.startswith(("0x", "0X")):
                        verified_char_by_hash.setdefault(int(vh_s, 16), info)
            if is_clean_proper_name(cname):
                proper_vocab[cname.lower()].add("characters.tsv")
                proper_canon.setdefault(cname.lower(), cname)

    # Also merge verified named speakers from speakers.json (read-only)
    if os.path.exists(SPEAKERS_JSON):
        with open(SPEAKERS_JSON, "r", encoding="utf-8") as f:
            sp_json = json.load(f)
        for vh_s, nm in sp_json.get("voice_hash_to_character", {}).items():
            if vh_s.startswith(("0x", "0X")) and nm and not nm.startswith(("Script_Voice_", "Ambient_Voice_")):
                verified_char_by_hash.setdefault(int(vh_s, 16), {
                    "name": nm, "char_id": vh_s, "gender": "UNKNOWN", "role": "", "source": "speakers.json",
                })
        for vh_s, nm in sp_json.get("voice_names", {}).items():
            if vh_s.startswith(("0x", "0X")) and nm and not nm.startswith(("Script_Voice_", "Ambient_Voice_")):
                verified_char_by_hash.setdefault(int(vh_s, 16), {
                    "name": nm, "char_id": vh_s, "gender": "UNKNOWN", "role": "", "source": "speakers.json",
                })

    # Load voice_profiles.tsv (category, gender, role)
    voice_profiles: Dict[int, Dict[str, str]] = {}
    with open(VOICE_PROFILES_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        idx = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            if len(p) >= 8 and p[0].startswith(("0x", "0X")):
                vh = int(p[0], 16)
                voice_profiles[vh] = {
                    "cat": p[idx["voice_category_id"]],
                    "gender": p[idx["inferred_gender"]],
                    "role": p[idx["inferred_role"]],
                    "resolved": p[idx["resolved_speaker"]],
                    "is_named": p[idx["speaker_is_named"]],
                }

    # Load PSIN 0xA64CF9B4 voice demographic groups (data.rpf @ 0x1BD62000) for vh2 gender lookup!
    demo_gender_map: Dict[int, str] = {}
    try:
        dg_raw, _ = parse_voice_demographic_groups(DATA_RPF)
        demo_gender_map = dg_raw
        print(f"  PSIN 0xA64CF9B4 voice demographics: {len(demo_gender_map):,} hashes")
    except Exception as exc:
        print(f"  WARN: Could not read PSIN 0xA64CF9B4: {exc}")

    # Load speaker_display_tags.tsv (368 rows)
    tag_info_by_kh: Dict[int, Dict[str, str]] = {}
    with open(SPEAKER_TAGS_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        idx = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            if len(p) >= 7 and p[0].startswith(("0x", "0X")):
                tag_info_by_kh[int(p[0], 16)] = {
                    "tag_kind": p[idx["tag_kind"]],
                    "tag_gender": p[idx["tag_gender"]],
                    "english_tag": p[idx["english_tag"]],
                    "source_schema": p[idx["source_schema"]],
                }

    # Load missions.tsv (642 mission IDs)
    mission_ids: Set[str] = set()
    mission_names: Dict[str, str] = {}
    with open(MISSIONS_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        idx = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            if p and p[0]:
                mid = p[0].upper()
                mission_ids.add(mid)
                if idx["mission_name"] < len(p):
                    mission_names[mid] = p[idx["mission_name"]]

    # Load existing vietnamese translations by record_id (read-only)
    vi_by_rid: Dict[str, str] = {}
    if os.path.exists(MASTER_VI_TSV):
        with open(MASTER_VI_TSV, "r", encoding="utf-8", errors="replace") as f:
            hdr = f.readline().rstrip("\r\n").split("\t")
            i_rid = hdr.index("record_id")
            i_vi = hdr.index("vietnamese")
            for ln in f:
                p = ln.rstrip("\r\n").split("\t")
                if len(p) > i_vi and p[i_vi]:
                    vi_by_rid[p[i_rid]] = p[i_vi]
    print(f"  Loaded verified_char_hashes={len(verified_char_by_hash):,}, missions={len(mission_ids):,}, vi_rows={len(vi_by_rid):,}")

    # Load summary info from american_full_context.tsv (needed to preserve non-PSIN ambient/movie rows)
    ctx_by_ri: Dict[int, Tuple[str, str, str, str, str, str, str, str, str, str]] = {}
    # (old_sp, sp_is_named, sp_gender, old_lst, conv_id, d_order, key_name, audio_file, mission_id, sp_tag)
    rid_to_ri = {r[0]: i for i, r in enumerate(rows_basic)}
    with open(FULL_CONTEXT_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        ic = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            rid = p[ic["record_id"]]
            ri = rid_to_ri.get(rid)
            if ri is None:
                continue
            ctx_by_ri[ri] = (
                p[ic["speaker"]],
                p[ic["speaker_is_named"]],
                p[ic["speaker_gender"]],
                p[ic["listener"]],
                p[ic["conversation_id"]],
                p[ic["dialogue_order"]],
                p[ic["key_name"]],
                p[ic["audio_file"]],
                p[ic["mission_id"]],
                p[ic["speaker_display_tag"]],
            )
    print(f"  Loaded american_full_context cache: {len(ctx_by_ri):,} rows ({time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # [2/8] Parse ALL 3 PSIN 0x254DA006 sources preserving (vh1, slot, vh2, u3)
    # ------------------------------------------------------------------
    print("[2/8] Parsing PSIN 0x254DA006 resources (preserving full vh2 & u3)...")
    psin_sources = [
        ("story000", STORY_RPF, 0x011B0E5000, 17190912),
        ("minigame000", MINIGAME_RPF, 0x1000, 0x28000),
        ("story000_row", STORY_ROW_RPF, 0x3AF5000, 0x1B000),
    ]

    # Per-vh2 actor metadata
    class ActorRec:
        __slots__ = (
            "vh2", "vh1_set", "u3_set", "missions", "sub_tokens", "sub_prefixes",
            "line_count", "sample_lines", "resolved_name", "script_role_name",
            "display_name_gxt_hash", "resolution_method", "confidence",
            "evidence", "gender", "role_hint", "mission_candidates",
        )
        def __init__(self, vh2: int) -> None:
            self.vh2 = vh2
            self.vh1_set: Set[int] = set()
            self.u3_set: Set[int] = set()
            self.missions: Counter = Counter()
            self.sub_tokens: Counter = Counter()
            self.sub_prefixes: Counter = Counter()
            self.line_count = 0
            self.sample_lines: List[str] = []
            self.resolved_name = ""
            self.script_role_name = ""
            self.display_name_gxt_hash = ""
            self.resolution_method = "UNRESOLVED_SCRIPT_ACTOR"
            self.confidence = "UNKNOWN"
            self.evidence = ""
            self.gender = "UNKNOWN"
            self.role_hint = ""
            self.mission_candidates = ""

    actors: Dict[int, ActorRec] = {}
    def get_actor(vh2: int) -> ActorRec:
        a = actors.get(vh2)
        if a is None:
            a = ActorRec(vh2)
            actors[vh2] = a
        return a

    # Map row index -> best PSIN record (preferring exact vh2 > 0)
    row_psin: Dict[int, Dict[str, Any]] = {}
    # Store dialogue observations for Layer 5 (self-intro & direct vocative address)
    dialogue_obs: List[Tuple[int, int, int, str, str, str, str]] = []
    # (spk_vh2, lst_vh2, lst_slot, mission_pf, kh_hex, key_name, text)
    mission_pf_counts: Counter = Counter()
    all_psin_sub_prefixes: Dict[str, Counter] = defaultdict(Counter)
    psin_file_idx = 0
    total_conv = 0
    total_part_entries = 0

    for src_pack, rpf_abs, base_off, span in psin_sources:
        pfiles = extract_psin_files_with_offsets(rpf_abs, base_off, span)
        for _foff, b in pfiles:
            if not b.startswith(b"PSIN"):
                continue
            secs_idx, secs_sh = parse_psin_sections(b)
            if not secs_sh or 0x254DA006 not in secs_sh or 0xB433AFED not in secs_sh or 0xF9C72276 not in secs_sh:
                continue
            psin_file_idx += 1
            sb4 = secs_sh[0xB433AFED]
            saa = secs_sh.get(0xAAFD3816, b"")
            s254 = secs_sh[0x254DA006]
            sf9 = secs_sh[0xF9C72276]
            sp_bytes = secs_sh.get(0x10000000, b"")
            sp_strs = [s.decode("ascii", "ignore") for s in sp_bytes.split(b"\x00") if len(s) >= 4]
            aud_pfs = Counter(s.split("AU_")[0].upper() for s in sp_strs if "AU_" in s)
            aud_prefix = aud_pfs.most_common(1)[0][0] if aud_pfs else ""
            if aud_prefix:
                mission_pf_counts[aud_prefix] += 1

            # Register all participants even if unused by a text row
            n_all_p = len(saa) // 20
            total_part_entries += n_all_p
            for pi in range(n_all_p):
                vh1, slot, vh2, u3, _u4 = struct.unpack_from("<5I", saa, pi * 20)
                key_vh = vh2 if (vh2 and vh2 != 0xFFFFFFFF) else vh1
                if not key_vh or key_vh == 0xFFFFFFFF:
                    continue
                ar = get_actor(key_vh)
                if vh1 and vh1 != 0xFFFFFFFF:
                    ar.vh1_set.add(vh1)
                if u3:
                    ar.u3_set.add(u3)
                if aud_prefix:
                    ar.missions[aud_prefix] += 1

            n_conv = len(sb4) // 0x58
            for ci in range(n_conv):
                total_conv += 1
                crec = sb4[ci * 0x58 : (ci + 1) * 0x58]
                pq = struct.unpack_from("<Q", crec, 0x10)[0]
                p_cnt = struct.unpack_from("<H", crec, 0x18)[0]
                lq = struct.unpack_from("<Q", crec, 0x20)[0]
                l_cnt = struct.unpack_from("<H", crec, 0x28)[0]
                is_random = bool(crec[0x45])
                p_off, l_off = pq >> 20, lq >> 20

                slot_map: Dict[int, Tuple[int, int, int]] = {}  # slot -> (vh2_key, vh1, u3)
                for pi in range(p_cnt):
                    po = p_off + pi * 20
                    if po + 20 > len(saa):
                        break
                    vh1, slot, vh2, u3, _u4 = struct.unpack_from("<5I", saa, po)
                    vh_key = vh2 if (vh2 and vh2 != 0xFFFFFFFF) else vh1
                    slot_map[slot] = (vh_key, vh1, u3)

                cid_str = f"CONV_{psin_file_idx:03d}_{ci:04d}"
                order_idx = 0
                for li in range(l_cnt):
                    lo = l_off + li * 64
                    if lo + 64 > len(s254):
                        break
                    lrec = s254[lo : lo + 64]
                    vq = struct.unpack_from("<Q", lrec, 0x00)[0]
                    v_cnt = struct.unpack_from("<H", lrec, 0x08)[0]
                    spk_slot, lst_slot = struct.unpack_from("<II", lrec, 0x18)
                    v_off = vq >> 20

                    sp_t = slot_map.get(spk_slot, (0, 0, 0))
                    ls_t = slot_map.get(lst_slot, (0, 0, 0)) if lst_slot != 9 else (0, 0, 0)
                    sp_vh2, sp_vh1, sp_u3 = sp_t
                    ls_vh2, ls_vh1, ls_u3 = ls_t

                    for vi in range(v_cnt):
                        vo = v_off + vi * 40
                        if vo + 40 > len(sf9):
                            break
                        vrec = sf9[vo : vo + 40]
                        sq = struct.unpack_from("<Q", vrec, 0x08)[0]
                        ssi, sbo = sq & 0xFFF, sq >> 20
                        if ssi not in secs_idx or sbo >= len(secs_idx[ssi]):
                            continue
                        end_z = secs_idx[ssi].find(b"\x00", sbo)
                        sk = secs_idx[ssi][sbo:end_z].decode("utf-8", "replace") if end_z != -1 else ""
                        kh = try_joaat(sk) if sk else None
                        if kh is None or kh not in kh_to_rows:
                            continue
                        order_idx += 1
                        target_ris = [ri for ri in kh_to_rows[kh] if rows_basic[ri][1] == src_pack] or kh_to_rows[kh]
                        d_order_s = str(order_idx) if not is_random else ""
                        txt0 = rows_basic[target_ris[0]][5]

                        if sp_vh2:
                            ar = get_actor(sp_vh2)
                            ar.line_count += 1
                            if len(ar.sample_lines) < 2 and txt0:
                                cleaned = clean_dialogue_text(txt0)[:100]
                                if cleaned:
                                    ar.sample_lines.append(cleaned)
                            # Harvest key_name tokens (skip pure digits / short noise / common tags)
                            sk_up = sk.upper()
                            toks = sk_up.split("_")
                            for tok in toks:
                                if len(tok) >= 3 and not tok.isdigit() and tok not in {
                                    "INT", "EXT", "PROLO", "COMMON", "POS", "NEG", "NEU", "ALT",
                                    "OPENING", "WAIT", "EXIT", "ENTER", "MCS", "CUT", "START", "END",
                                    "CONV", "LINE", "VAR", "ACT", "REACT", "IDLE", "GREET", "PART",
                                    "INTRO", "OUTRO", "FAIL", "PASS", "WIN", "LOSE", "CALL", "TEXT",
                                    "LOOP", "PLAY", "STOP", "MAIN", "SIDE", "FLOW", "TEMP", "TEST",
                                    "COM", "COMN", "CON", "REQ", "RES", "ANS", "QUE", "YES", "NO",
                                }:
                                    tok_stem = re.sub(r"\d+$", "", tok)
                                    if len(tok_stem) >= 3:
                                        ar.sub_tokens[tok_stem] += 1
                            if len(toks) >= 2:
                                pf2 = "_".join(toks[:2])
                                ar.sub_prefixes[pf2] += 1
                                if aud_prefix:
                                    all_psin_sub_prefixes[aud_prefix][pf2] += 1

                        dialogue_obs.append((sp_vh2, ls_vh2, lst_slot, aud_prefix, f"0x{kh:08X}", sk, txt0))

                        for ri in target_ris:
                            prev = row_psin.get(ri)
                            if prev is None or (prev["sp_vh2"] == 0 and sp_vh2 != 0):
                                row_psin[ri] = {
                                    "sp_vh2": sp_vh2,
                                    "sp_vh1": sp_vh1,
                                    "sp_u3": sp_u3,
                                    "ls_vh2": ls_vh2,
                                    "ls_slot": lst_slot,
                                    "mission_pf": aud_prefix,
                                    "conv_id": cid_str,
                                    "d_order": d_order_s,
                                    "key_name": sk,
                                }

    print(
        f"  Parsed {psin_file_idx} PSIN files, {total_conv:,} convs, {total_part_entries:,} participant slots, "
        f"{len(actors):,} unique vh2 actors, {len(row_psin):,} matched text rows ({time.time()-t0:.1f}s)"
    )

    # Populate initial gender from PSIN 0xA64CF9B4 + voice_profiles.tsv
    for vh2, ar in actors.items():
        g = demo_gender_map.get(vh2, "")
        if not g and vh2 in voice_profiles:
            g = voice_profiles[vh2]["gender"]
        if not g:
            for vh1 in ar.vh1_set:
                g = demo_gender_map.get(vh1, "") or voice_profiles.get(vh1, {}).get("gender", "")
                if g and g != "UNKNOWN":
                    break
        ar.gender = g if g in ("MALE", "FEMALE") else "UNKNOWN"
        # Carry role hint from vh1 voice_profiles if available
        if vh2 in voice_profiles and voice_profiles[vh2]["role"]:
            ar.role_hint = voice_profiles[vh2]["role"]
        elif len(ar.vh1_set) == 1:
            vh1_only = next(iter(ar.vh1_set))
            if vh1_only in voice_profiles and voice_profiles[vh1_only]["role"]:
                ar.role_hint = voice_profiles[vh1_only]["role"]

    # ------------------------------------------------------------------
    # [3/8] Layer 1 — VERIFIED_CHARDIR (characters.tsv + speakers.json)
    # ------------------------------------------------------------------
    print("[3/8] Layer 1: VERIFIED_CHARDIR...")
    l1_cnt = 0
    for vh2, ar in actors.items():
        info = verified_char_by_hash.get(vh2)
        # Only fall back to vh1 if vh1 == vh2 (already covered) or vh1 is explicitly unique to this actor
        if info:
            ar.resolved_name = info["name"]
            ar.resolution_method = "VERIFIED_CHARDIR"
            ar.confidence = "VERIFIED"
            ar.evidence = f"{info['source']} hash=0x{vh2:08X}"
            if ar.gender == "UNKNOWN" and info["gender"] in ("MALE", "FEMALE"):
                ar.gender = info["gender"]
            if info["role"] and not ar.role_hint:
                ar.role_hint = info["role"]
            l1_cnt += 1
    print(f"  Layer 1 resolved: {l1_cnt} actors")

    # ------------------------------------------------------------------
    # [4/8] Layer 2 — VERIFIED_VH2_JOAAT_TEXT (non-dialogue GXT2 JOAAT match)
    # ------------------------------------------------------------------
    print("[4/8] Layer 2: VERIFIED_VH2_JOAAT_TEXT...")
    l2_cnt = 0
    for vh2, ar in actors.items():
        if ar.resolved_name:
            continue
        hit = text_joaat_map.get(vh2)
        if hit:
            txt, loc, kh_hex = hit
            ar.resolved_name = txt
            ar.display_name_gxt_hash = kh_hex
            ar.resolution_method = "VERIFIED_VH2_JOAAT_TEXT"
            ar.confidence = "VERIFIED"
            ar.evidence = f"joaat({txt!r})==0x{vh2:08X} [{loc} {kh_hex}]"
            l2_cnt += 1
    print(f"  Layer 2 resolved: {l2_cnt} actors")

    # ------------------------------------------------------------------
    # [5/8] Layer 3 — VERIFIED_VH2_SCRIPT_ROLE (fast partial-JOAAT crack)
    # ------------------------------------------------------------------
    print("[5/8] Layer 3: VERIFIED_VH2_SCRIPT_ROLE...")
    all_vh2_set = set(actors.keys())
    pf_to_vh2: Dict[str, Set[int]] = defaultdict(set)
    for vh2, ar in actors.items():
        for pf in ar.missions.keys():
            pf_to_vh2[pf].add(vh2)
            parts = pf.split("_")
            if len(parts) >= 2:
                pf_to_vh2[parts[0]].add(vh2)
                pf_to_vh2[parts[1]].add(vh2)
                pf_to_vh2["_".join(parts[1:])].add(vh2)

    cracked_role_by_vh2: Dict[int, str] = {}

    # 3a. Bare <ROLE><NUM>
    for r, rb in ROLE_CRACK_BYTES:
        hr = partial_joaat_bytes(rb, 0)
        for n, nb in CRACK_NUM_BYTES:
            h = finalize_joaat(partial_joaat_bytes(nb, hr))
            if h in all_vh2_set and h not in cracked_role_by_vh2:
                cracked_role_by_vh2[h] = r + n

    # 3b. Per-mission prefix <PF>_<ROLE><NUM>
    for pf, vh_set in pf_to_vh2.items():
        if not vh_set:
            continue
        hp = partial_joaat_bytes((pf + "_").lower().encode("ascii", "ignore"), 0)
        for r, rb in ROLE_CRACK_BYTES:
            hr = partial_joaat_bytes(rb, hp)
            for n, nb in CRACK_NUM_BYTES:
                h = finalize_joaat(partial_joaat_bytes(nb, hr))
                if h in vh_set and h not in cracked_role_by_vh2:
                    cracked_role_by_vh2[h] = f"{pf}_{r}{n}"

    # 3c. Actor-specific key_name tokens <PF>_<TOKEN><NUM> (huge precision boost!)
    for vh2, ar in actors.items():
        if vh2 in cracked_role_by_vh2:
            continue
        pfs: Set[str] = set()
        for pf in ar.missions.keys():
            pfs.add(pf)
            parts = pf.split("_")
            if len(parts) >= 2:
                pfs.add(parts[0])
                pfs.add(parts[1])
                pfs.add("_".join(parts[1:]))
        toks = [t for t, _ in ar.sub_tokens.most_common(12)]
        found = False
        for pf in pfs:
            hp = partial_joaat_bytes((pf + "_").lower().encode("ascii", "ignore"), 0)
            for tok in toks:
                ht = partial_joaat_bytes(tok.lower().encode("ascii", "ignore"), hp)
                for n, nb in CRACK_NUM_BYTES:
                    h = finalize_joaat(partial_joaat_bytes(nb, ht))
                    if h == vh2:
                        cracked_role_by_vh2[vh2] = f"{pf}_{tok}{n}"
                        found = True
                        break
                if found:
                    break
            if found:
                break

    l3_cnt = 0
    for vh2, role_name in cracked_role_by_vh2.items():
        ar = actors[vh2]
        ar.script_role_name = role_name
        if not ar.resolved_name:
            ar.resolution_method = "VERIFIED_VH2_SCRIPT_ROLE"
            ar.confidence = "VERIFIED"
            ar.evidence = f"joaat({role_name!r})==0x{vh2:08X}"
            l3_cnt += 1
    print(f"  Layer 3 cracked script_role_name for {len(cracked_role_by_vh2)} actors ({l3_cnt} newly attributed)")

    # ------------------------------------------------------------------
    # [6/8] Layer 4 — DERIVED_MISSION_GXT_KEYNAME (<MISSION_ID>_NAME_<ROLE><NUM>)
    # ------------------------------------------------------------------
    print("[6/8] Layer 4: DERIVED_MISSION_GXT_KEYNAME (mission display-name tables)...")
    # Restrict target final GXT map to non-dialogue tables >= 650 (excluding item/mod catalogs)
    mission_gxt_targets: Dict[int, Tuple[int, str, str]] = {}
    for (pack, tidx), items in name_tables_text.items():
        if pack == "final" and tidx >= 650 and tidx != 898:
            for rid, kh, _khs, txt in items:
                if kh:
                    mission_gxt_targets[kh] = (tidx, rid, txt)

    all_mids = sorted(mission_ids | set(mission_pf_counts.keys()))
    gxt_label_cracks: Dict[int, Tuple[str, str, str, int, str]] = {}  # kh -> (mid, label, role_part, tidx, txt)
    mission_to_tables: Dict[str, Counter] = defaultdict(Counter)
    mission_role_to_gxt: Dict[Tuple[str, str], Tuple[str, str, str]] = {}  # (mid, role_key) -> (kh_hex, label, txt)

    for mid in all_mids:
        hp = partial_joaat_bytes((mid + "_NAME_").lower().encode("ascii", "ignore"), 0)
        for r, rb in ROLE_CRACK_BYTES:
            hr = partial_joaat_bytes(rb, hp)
            for n, nb in CRACK_NUM_BYTES:
                h = finalize_joaat(partial_joaat_bytes(nb, hr))
                tgt = mission_gxt_targets.get(h)
                if tgt is not None:
                    tidx, rid, txt = tgt
                    label = f"{mid}_NAME_{r}{n}"
                    role_key = re.sub(r"_0*(\d+)", r"\1", (r + n).upper())
                    gxt_label_cracks[h] = (mid, label, role_key, tidx, txt)
                    mission_to_tables[mid][tidx] += 1
                    mission_role_to_gxt[(mid, role_key)] = (f"0x{h:08X}", label, txt)
                    # Also index base role if single-instance
                    if n == "":
                        mission_role_to_gxt[(mid, r.upper())] = (f"0x{h:08X}", label, txt)

    # Link mission -> dominant final:<tidx> display-name table
    mission_best_table: Dict[str, int] = {}
    mission_table_names: Dict[str, Dict[str, Tuple[str, str]]] = {}  # mid -> {lower_name: (kh_hex, txt)}
    for mid, cnts in mission_to_tables.items():
        best_tidx = cnts.most_common(1)[0][0]
        mission_best_table[mid] = best_tidx
        nmap: Dict[str, Tuple[str, str]] = {}
        for _rid, _kh, kh_s, txt in name_tables_text.get(("final", best_tidx), []):
            if is_clean_proper_name(txt):
                nmap[txt.lower()] = (kh_s, txt)
                # Also index first/last word for >=4-char tokens of multi-word names like "CO Wilson" / "Stefanie Gates"
                for tok in txt.split():
                    if len(tok) >= 4 and tok.lower() not in DIALOGUE_NAME_STOPWORDS and tok.lower() not in JOAAT_STOPWORDS:
                        nmap.setdefault(tok.lower(), (kh_s, txt))
        mission_table_names[mid] = nmap

    # Apply Layer 4 role->display-name mapping onto actors
    l4_cnt = 0
    for vh2, ar in actors.items():
        if ar.resolved_name:
            continue
        matched = None
        for mid in ar.missions.keys():
            if mid not in mission_to_tables:
                continue
            # Try script_role_name suffix (e.g. PROLO_TELLER -> TELLER, PROLO_CUSTOMER1 -> CUSTOMER1 / CUSTOMER)
            cand_keys: List[str] = []
            if ar.script_role_name:
                sr_up = ar.script_role_name.upper()
                sr_tail = sr_up.split("_")[-1]
                sr_norm = re.sub(r"_0*(\d+)", r"\1", sr_tail)
                sr_base = re.sub(r"\d+$", "", sr_norm)
                cand_keys.extend([sr_norm, sr_base])
                # Also handle 2-word tail like GUARD_01
                if len(sr_up.split("_")) >= 2:
                    t2 = re.sub(r"_0*(\d+)", r"\1", "_".join(sr_up.split("_")[-2:]))
                    cand_keys.append(t2)
            # Also try dominant key_name token (e.g. GUARD2 -> GUARD2)
            for tok, _ in ar.sub_tokens.most_common(5):
                cand_keys.append(tok.upper())
            for ck in cand_keys:
                if (mid, ck) in mission_role_to_gxt:
                    kh_hex, label, disp_txt = mission_role_to_gxt[(mid, ck)]
                    matched = (disp_txt, kh_hex, label, mid)
                    break
            if matched:
                break
        if matched:
            disp_txt, kh_hex, label, mid = matched
            ar.resolved_name = disp_txt
            ar.display_name_gxt_hash = kh_hex
            ar.resolution_method = "DERIVED_MISSION_GXT_KEYNAME"
            ar.confidence = "DERIVED"
            ar.evidence = f"{label} -> {disp_txt!r} ({kh_hex}) in mission {mid}"
            l4_cnt += 1

    print(f"  Layer 4 cracked {len(gxt_label_cracks)} <MID>_NAME_* labels across {len(mission_best_table)} missions; resolved {l4_cnt} actors")

    # ------------------------------------------------------------------
    # [7/8] Layer 5 — INFERRED_SELF_INTRO & INFERRED_DIALOGUE_ADDRESS
    # ------------------------------------------------------------------
    print("[7/8] Layer 5: INFERRED_SELF_INTRO & INFERRED_DIALOGUE_ADDRESS...")
    self_intro_votes: Dict[int, Counter] = defaultdict(Counter)
    self_intro_ev: Dict[Tuple[int, str], str] = {}
    voc_votes: Dict[int, Counter] = defaultdict(Counter)
    voc_ev: Dict[Tuple[int, str], str] = {}

    def accept_name_for_actor(cand: str, target_vh2: int) -> Optional[Tuple[str, bool, str]]:
        """Return (canonical_name, in_mission_table, gxt_kh_hex) or None."""
        low = cand.lower()
        if low in DIALOGUE_NAME_STOPWORDS or low in JOAAT_STOPWORDS:
            return None
        # Also reject if multi-word where any word is a generic stopword
        wds = low.split()
        if any(w in JOAAT_STOPWORDS for w in wds):
            return None
        ar = actors.get(target_vh2)
        if ar:
            for mid in ar.missions.keys():
                nmap = mission_table_names.get(mid)
                if nmap and low in nmap:
                    kh_hex, full_disp = nmap[low]
                    return full_disp, True, kh_hex
        if low in proper_vocab:
            return proper_canon[low], False, ""
        return None

    for sp_vh2, ls_vh2, ls_slot, _pf, kh_hex, sk, raw_txt in dialogue_obs:
        if not raw_txt or "~" in raw_txt and len(clean_dialogue_text(raw_txt)) < 3:
            continue
        txt = clean_dialogue_text(raw_txt)
        if not txt:
            continue

        # 5a. Self-introduction by unresolved speaker
        if sp_vh2 and sp_vh2 in actors and not actors[sp_vh2].resolved_name:
            for m in SELF_INTRO_RE.finditer(txt):
                cand = m.group(1).strip()
                res = accept_name_for_actor(cand, sp_vh2)
                if res:
                    cname, in_tbl, gkh = res
                    # Double-check single-word self-intros: must be in mission table OR a strong proper name
                    if in_tbl or len(cname.split()) == 2 or ("story000:593" in proper_vocab.get(cand.lower(), set()) or "characters.tsv" in proper_vocab.get(cand.lower(), set())):
                        self_intro_votes[sp_vh2][cname] += (3 if in_tbl else 1)
                        self_intro_ev.setdefault((sp_vh2, cname), f"{kh_hex} {sk}: {txt[:90]}")

        # 5b. Direct vocative address to fixed listener (lst_slot != 9 and listener != speaker)
        if ls_vh2 and ls_slot != 9 and ls_vh2 != sp_vh2 and ls_vh2 in actors and not actors[ls_vh2].resolved_name:
            found_cands: Set[str] = set()
            for rx in (VOCATIVE_GREET_RE, VOCATIVE_START_RE, VOCATIVE_STANDALONE_RE, VOCATIVE_END_RE):
                for m in rx.finditer(txt):
                    found_cands.add(m.group(1).strip())
            for cand in found_cands:
                res = accept_name_for_actor(cand, ls_vh2)
                if res:
                    cname, in_tbl, _gkh = res
                    voc_votes[ls_vh2][cname] += (2 if in_tbl else 1)
                    voc_ev.setdefault((ls_vh2, cname), f"{kh_hex} {sk}: {txt[:90]}")

    l5_intro_cnt = 0
    l5_voc_cnt = 0
    for vh2, ar in actors.items():
        if ar.resolved_name:
            continue
        # Check self-intro first
        if vh2 in self_intro_votes:
            top_name, top_score = self_intro_votes[vh2].most_common(1)[0]
            total_score = sum(self_intro_votes[vh2].values())
            if top_score / max(1, total_score) >= 0.75 and (top_score >= 2 or len(self_intro_votes[vh2]) == 1):
                # Find gxt_kh if inside mission table
                gkh = ""
                for mid in ar.missions.keys():
                    nmap = mission_table_names.get(mid, {})
                    if top_name.lower() in nmap:
                        gkh = nmap[top_name.lower()][0]
                        break
                ar.resolved_name = top_name
                if gkh:
                    ar.display_name_gxt_hash = gkh
                ar.resolution_method = "INFERRED_SELF_INTRO"
                ar.confidence = "INFERRED"
                ar.evidence = f"score={top_score}/{total_score} | {self_intro_ev.get((vh2, top_name), '')}"
                l5_intro_cnt += 1
                continue
        # Check vocative address
        if vh2 in voc_votes:
            top_name, top_score = voc_votes[vh2].most_common(1)[0]
            total_score = sum(voc_votes[vh2].values())
            in_tbl = False
            gkh = ""
            for mid in ar.missions.keys():
                nmap = mission_table_names.get(mid, {})
                for k_low, (k_hex, full_disp) in nmap.items():
                    if full_disp == top_name:
                        in_tbl = True
                        gkh = k_hex
                        break
                if in_tbl:
                    break
            # Require either confirmed in mission table (score>=2) OR >=2 independent non-table votes with >=75% majority
            if top_score >= 2 and (top_score / max(1, total_score)) >= 0.75:
                ar.resolved_name = top_name
                if gkh:
                    ar.display_name_gxt_hash = gkh
                ar.resolution_method = "INFERRED_DIALOGUE_ADDRESS"
                ar.confidence = "INFERRED"
                ar.evidence = f"votes={top_score}/{total_score} in_mission_tbl={in_tbl} | {voc_ev.get((vh2, top_name), '')}"
                l5_voc_cnt += 1

    print(f"  Layer 5 resolved: self_intro={l5_intro_cnt}, dialogue_address={l5_voc_cnt}")

    # Assign mission display-name candidate pools to unresolved actors in missions with a mapped final:* table
    for vh2, ar in actors.items():
        if ar.resolved_name:
            continue
        assigned_lower = {
            a.resolved_name.lower()
            for a in actors.values()
            if a.resolved_name and (set(a.missions.keys()) & set(ar.missions.keys()))
        }
        cand_list: List[str] = []
        seen_c: Set[str] = set()
        for mid in ar.missions.keys():
            tidx = mission_best_table.get(mid)
            if tidx is None:
                continue
            for _rid, _kh, kh_s, txt in name_tables_text.get(("final", tidx), []):
                if is_clean_proper_name(txt) and txt.lower() not in assigned_lower and kh_s not in seen_c:
                    seen_c.add(kh_s)
                    cand_list.append(f"{txt}({kh_s})")
        if cand_list:
            ar.mission_candidates = "|".join(cand_list[:20])

    # Build quick lookup from resolved vh2 -> display string
    def actor_display_label(vh2: int) -> str:
        ar = actors.get(vh2)
        if not ar:
            return f"Script_Actor_0x{vh2:08X}" if vh2 else ""
        if ar.resolved_name:
            return ar.resolved_name
        if ar.script_role_name:
            return ar.script_role_name
        return f"Script_Actor_0x{vh2:08X}"

    # ------------------------------------------------------------------
    # [8/8] Write TSVs, SQLite DB, and README_REPORT.md
    # ------------------------------------------------------------------
    print("[8/8] Writing TSVs, SQLite DB, and README_REPORT.md...")

    # 8a. actors_master.tsv
    actors_cols = [
        "actor_uid", "vh2_hash", "vh1_archetype_hashes", "psin_actor_ids_u3",
        "resolved_name", "script_role_name", "display_name_gxt_hash",
        "resolution_method", "confidence", "gender", "role_hint",
        "missions", "line_count", "sample_lines", "mission_candidate_names", "evidence",
    ]
    actors_rows_data: List[List[Any]] = []
    for vh2, ar in sorted(actors.items(), key=lambda kv: (-kv[1].line_count, kv[0])):
        vh1_s = "|".join(f"0x{x:08X}" for x in sorted(ar.vh1_set))
        u3_s = "|".join(f"0x{x:04X}" for x in sorted(ar.u3_set))
        ms_s = "|".join(m for m, _ in ar.missions.most_common(6))
        actors_rows_data.append([
            f"ACTOR_0x{vh2:08X}",
            f"0x{vh2:08X}",
            vh1_s,
            u3_s,
            ar.resolved_name,
            ar.script_role_name,
            ar.display_name_gxt_hash,
            ar.resolution_method,
            ar.confidence,
            ar.gender,
            ar.role_hint,
            ms_s,
            ar.line_count,
            " // ".join(ar.sample_lines),
            ar.mission_candidates,
            ar.evidence,
        ])
    n_actors = write_tsv(OUT_ACTORS_TSV, actors_cols, actors_rows_data)

    # 8b. gxt_speaker_display_names.tsv
    gxt_cols = [
        "key_hash", "record_id", "pack", "table_index", "english_name", "vietnamese_name",
        "name_source", "cracked_gxt_label", "linked_mission", "linked_vh2_hash", "linked_actor_uid",
    ]
    # Reverse link gxt_kh_hex -> (vh2_hex, actor_uid)
    gxt_to_actor: Dict[str, Tuple[str, str]] = {}
    for vh2, ar in actors.items():
        if ar.display_name_gxt_hash:
            gxt_to_actor.setdefault(ar.display_name_gxt_hash.upper(), (f"0x{vh2:08X}", f"ACTOR_0x{vh2:08X}"))

    table_to_mission: Dict[int, str] = {}
    for mid, tidx in mission_best_table.items():
        table_to_mission.setdefault(tidx, mid)

    gxt_rows_data: List[List[Any]] = []
    seen_gxt_rids: Set[str] = set()
    # Include all 368 verified final:898 speaker tags
    for kh, tinfo in sorted(tag_info_by_kh.items()):
        for ri in kh_to_rows.get(kh, []):
            rid, pack, tidx_s, _khi, kh_s, txt = rows_basic[ri]
            if pack == "final" and tidx_s == "898" and rid not in seen_gxt_rids:
                seen_gxt_rids.add(rid)
                lvh, luid = gxt_to_actor.get(kh_s.upper(), ("", ""))
                gxt_rows_data.append([
                    kh_s, rid, pack, tidx_s, txt, vi_by_rid.get(rid, ""),
                    f"speaker_display_tags.tsv:{tinfo['tag_kind']}", "", "", lvh, luid,
                ])
    # Include all name-like rows from mission final:* tables (>= 650, excl. item catalogs) and story000:593
    for (pack, tidx), items in sorted(name_tables_text.items()):
        if pack == "final" and tidx == 898:
            continue
        for rid, kh, kh_s, txt in items:
            if rid in seen_gxt_rids:
                continue
            seen_gxt_rids.add(rid)
            crack = gxt_label_cracks.get(kh)
            cracked_lbl = crack[1] if crack else ""
            linked_mid = crack[0] if crack else (table_to_mission.get(tidx, "") if pack == "final" else "")
            nsrc = f"{pack}:{tidx}" + (f" ({cracked_lbl})" if cracked_lbl else "")
            lvh, luid = gxt_to_actor.get(kh_s.upper(), ("", ""))
            gxt_rows_data.append([
                kh_s, rid, pack, str(tidx), txt, vi_by_rid.get(rid, ""),
                nsrc, cracked_lbl, linked_mid, lvh, luid,
            ])
    n_gxt = write_tsv(OUT_GXT_NAMES_TSV, gxt_cols, gxt_rows_data)

    # 8c. dialogue_speakers_resolved.tsv (all 579,495 rows in original record_id order)
    dlg_cols = [
        "record_id", "key_hash", "english", "vietnamese", "old_speaker", "resolved_speaker",
        "script_role_name", "actor_uid", "vh2_hash", "vh1_archetype_hash", "psin_actor_id_u3",
        "display_name_gxt_hash", "resolution_method", "speaker_confidence", "speaker_gender",
        "resolved_listener", "listener_vh2_hash", "mission_id", "conversation_id",
        "dialogue_order", "key_name", "audio_file",
    ]
    method_counts: Counter = Counter()

    def iter_dlg_rows() -> Iterable[List[Any]]:
        for ri, (rid, _pack, _tidx_s, _kh, kh_s, txt) in enumerate(rows_basic):
            old_sp, sp_named, sp_gen, old_lst, conv_id, d_order, kname, aud_file, mid, _sp_tag = ctx_by_ri.get(
                ri, ("", "", "", "", "", "", "", "", "", "")
            )
            vi_txt = vi_by_rid.get(rid, "")
            ps = row_psin.get(ri)
            if ps and ps["sp_vh2"]:
                sp_vh2 = ps["sp_vh2"]
                ar = actors[sp_vh2]
                res_sp = actor_display_label(sp_vh2)
                role_nm = ar.script_role_name
                actor_uid = f"ACTOR_0x{sp_vh2:08X}"
                vh2_hex = f"0x{sp_vh2:08X}"
                vh1_hex = f"0x{ps['sp_vh1']:08X}" if ps["sp_vh1"] else ""
                u3_hex = f"0x{ps['sp_u3']:04X}" if ps["sp_u3"] else ""
                gxt_h = ar.display_name_gxt_hash
                rmethod = ar.resolution_method
                rconf = ar.confidence
                rgen = ar.gender if ar.gender != "UNKNOWN" else sp_gen
                ls_vh2 = ps["ls_vh2"]
                res_lst = actor_display_label(ls_vh2) if ls_vh2 else old_lst
                ls_hex = f"0x{ls_vh2:08X}" if ls_vh2 else ""
                use_mid = mid or ps["mission_pf"]
                use_conv = ps["conv_id"] or conv_id
                use_ord = ps["d_order"] or d_order
                use_kn = ps["key_name"] or kname
            else:
                res_sp = old_sp
                role_nm = ""
                actor_uid = ""
                vh2_hex = ""
                vh1_hex = ""
                u3_hex = ""
                gxt_h = ""
                if old_sp.startswith("Ambient_Voice_"):
                    rmethod = "AMBIENT_VOICE"
                    rconf = "DERIVED"
                elif sp_named == "TRUE" and old_sp:
                    rmethod = "EXISTING_NAMED"
                    rconf = "VERIFIED"
                elif old_sp:
                    rmethod = "EXISTING_UNRESOLVED"
                    rconf = "UNKNOWN"
                else:
                    rmethod = "NON_DIALOGUE_OR_UNKNOWN"
                    rconf = "NOT_APPLICABLE"
                rgen = sp_gen
                res_lst = old_lst
                ls_hex = ""
                use_mid = mid
                use_conv = conv_id
                use_ord = d_order
                use_kn = kname
            method_counts[rmethod] += 1
            yield [
                rid, kh_s, txt, vi_txt, old_sp, res_sp,
                role_nm, actor_uid, vh2_hex, vh1_hex, u3_hex,
                gxt_h, rmethod, rconf, rgen,
                res_lst, ls_hex, use_mid, use_conv,
                use_ord, use_kn, aud_file,
            ]

    n_dlg = write_tsv(OUT_DIALOGUE_TSV, dlg_cols, iter_dlg_rows())

    # 8d. speaker_identity_db.sqlite
    if os.path.exists(OUT_SQLITE):
        os.remove(OUT_SQLITE)
    conn = sqlite3.connect(OUT_SQLITE)
    cur = conn.cursor()
    cur.execute("PRAGMA journal_mode=OFF")
    cur.execute("PRAGMA synchronous=OFF")

    def load_tsv_to_sqlite(table: str, tsv_path: str, cols: List[str], pk_col: Optional[str] = None) -> None:
        col_defs = []
        for c in cols:
            ctype = "INTEGER" if c == "line_count" else "TEXT"
            if pk_col and c == pk_col:
                col_defs.append(f'"{c}" {ctype} PRIMARY KEY')
            else:
                col_defs.append(f'"{c}" {ctype}')
        cur.execute(f'CREATE TABLE "{table}" ({", ".join(col_defs)})')
        placeholders = ",".join("?" for _ in cols)
        sql = f'INSERT INTO "{table}" VALUES ({placeholders})'
        batch: List[List[str]] = []
        with open(tsv_path, "r", encoding="utf-8") as f:
            f.readline()
            for ln in f:
                vals = ln.rstrip("\r\n").split("\t")
                if len(vals) < len(cols):
                    vals.extend([""] * (len(cols) - len(vals)))
                batch.append(vals[: len(cols)])
                if len(batch) >= 10000:
                    cur.executemany(sql, batch)
                    batch.clear()
        if batch:
            cur.executemany(sql, batch)

    load_tsv_to_sqlite("actors_master", OUT_ACTORS_TSV, actors_cols, pk_col="actor_uid")
    load_tsv_to_sqlite("gxt_speaker_display_names", OUT_GXT_NAMES_TSV, gxt_cols, pk_col="record_id")
    load_tsv_to_sqlite("dialogue_speakers_resolved", OUT_DIALOGUE_TSV, dlg_cols, pk_col="record_id")

    for idx_sql in [
        'CREATE INDEX idx_actors_vh2 ON actors_master("vh2_hash")',
        'CREATE INDEX idx_actors_method ON actors_master("resolution_method")',
        'CREATE INDEX idx_actors_name ON actors_master("resolved_name")',
        'CREATE INDEX idx_gxt_kh ON gxt_speaker_display_names("key_hash")',
        'CREATE INDEX idx_gxt_mission ON gxt_speaker_display_names("linked_mission")',
        'CREATE INDEX idx_dlg_kh ON dialogue_speakers_resolved("key_hash")',
        'CREATE INDEX idx_dlg_vh2 ON dialogue_speakers_resolved("vh2_hash")',
        'CREATE INDEX idx_dlg_mission ON dialogue_speakers_resolved("mission_id")',
        'CREATE INDEX idx_dlg_method ON dialogue_speakers_resolved("resolution_method")',
        'CREATE INDEX idx_dlg_speaker ON dialogue_speakers_resolved("resolved_speaker")',
    ]:
        cur.execute(idx_sql)
    conn.commit()
    integrity = cur.execute("PRAGMA integrity_check").fetchone()[0]
    conn.close()

    # 8e. README_REPORT.md
    actor_method_counts = Counter(ar.resolution_method for ar in actors.values())
    multi_vh1_count = sum(1 for vh1 in {x for a in actors.values() for x in a.vh1_set} if sum(1 for a in actors.values() if vh1 in a.vh1_set) > 1)
    elapsed = time.time() - t0
    report_lines = [
        "# GTA VI Speaker Identity Database — Report",
        "",
        f"- **Generated in**: `{elapsed:.1f}s`",
        f"- **Output Directory**: `D:\\GTAXI\\speaker_identity_db\\`",
        f"- **SQLite Integrity**: `{integrity}`",
        "- **Non-destructive guarantee**: Zero existing files outside `D:\\GTAXI\\speaker_identity_db\\` were modified.",
        "",
        "## 1. Key Findings",
        "",
        "1. **Every on-screen speaker name is already a GXT2 text entry** inside `american_all_text.tsv` / `localization.tsv` (not just `final:898`, also mission tables such as `final:1061` where `Antonia = 0x37B36DBC`, `CO Wilson = 0x97811E4A`, `CO Johnson = 0xCDC50AD1`, `Stefanie Gates = 0x525A4345`). Editing those `key_hash` rows directly in `localization.tsv` renames the speaker on screen without needing `speakers.json`.",
        "2. **Why `Antonia` was mislabeled `Prison_Guard__Script_Voice_0x01C121F7`**: The old pipeline kept `vh1` (base ambient archetype hash, e.g. `0x01C121F7`, `0x87BFF09A` shared by 323 characters) and discarded **`vh2`** (exact script actor voice hash) and **`u3`** (16-bit global actor ID) inside `PSIN 0x254DA006` (`CParticipant` schema `0xAAFD3816`, 20 bytes `<5I`).",
        "   - For Antonia's prologue line (`INT_PROLO_IG46_OPENING_1`, `0xFBABC121`): `vh1 = 0x01C121F7`, **`vh2 = 0x3DF53282` (`joaat(\"PROLO_CELLMATE4\")`)**, **`u3 = 0x7EDF`**.",
        "   - The final runtime binding `PROLO_CELLMATE4 -> 0x37B36DBC (Antonia)` executes inside the compiled mission script `int_prolo.ysc` (encrypted in `story000_script.rpf @ 0x18000..0x3127000`), which sets `[ped_speech_comp + 0x184]` read by `SubtitleTagEngine (0x142845530)`.",
        "",
        "## 2. Output Files",
        "",
        f"| File | Rows | Description |",
        f"|---|---:|---|",
        f"| `actors_master.tsv` | {n_actors:,} | One row per unique `vh2` script actor (un-collapsed from {multi_vh1_count:,} shared `vh1` archetypes) |",
        f"| `dialogue_speakers_resolved.tsv` | {n_dlg:,} | All `579,495` text records with resolved speaker, `script_role_name`, `vh2`, `vh1`, `u3`, GXT display hash, confidence, and listener |",
        f"| `gxt_speaker_display_names.tsv` | {n_gxt:,} | All speaker display-name GXT2 hashes across `final:898`, mission `final:*` tables (`>=650`), and `story000:593` |",
        f"| `speaker_identity_db.sqlite` | 3 tables | Indexed SQLite database (`actors_master`, `dialogue_speakers_resolved`, `gxt_speaker_display_names`) |",
        "",
        "## 3. Actor Resolution Breakdown (`actors_master.tsv`)",
        "",
        "| Method | Unique `vh2` Actors |",
        "|---|---:|",
    ]
    for m, c in actor_method_counts.most_common():
        report_lines.append(f"| `{m}` | {c:,} |")
    report_lines.extend([
        "",
        f"Total actors with cracked `script_role_name`: **{len(cracked_role_by_vh2):,}** / **{len(actors):,}**",
        f"Total cracked `<MISSION_ID>_NAME_*` GXT labels: **{len(gxt_label_cracks):,}** across **{len(mission_best_table):,}** missions",
        "",
        "## 4. Dialogue Row Breakdown (`dialogue_speakers_resolved.tsv`)",
        "",
        "| Method | Rows |",
        "|---|---:|",
    ])
    for m, c in method_counts.most_common():
        report_lines.append(f"| `{m}` | {c:,} |")
    report_lines.extend([
        "",
        "## 5. Next Step for Encrypted `.ysc` Bindings (Optional)",
        "",
        "To auto-capture runtime-assigned names like `PROLO_CELLMATE4 -> 0x37B36DBC (Antonia)` that live only inside encrypted `.ysc` bytecode, a lightweight read-only logger hook on `SubtitleTagEngine` (`0x142845530`) in `gta6_vi_dub_hook.dll` can log `(voiceHash, keyHash, displayNameGxtHash)` during gameplay.",
    ])
    with open(OUT_REPORT_MD, "w", encoding="utf-8") as f:
        f.write("\n".join(report_lines) + "\n")

    print(
        f"DONE in {elapsed:.1f}s! actors={n_actors:,}, gxt_names={n_gxt:,}, "
        f"dialogue={n_dlg:,}, sqlite_integrity={integrity}"
    )


if __name__ == "__main__":
    main()

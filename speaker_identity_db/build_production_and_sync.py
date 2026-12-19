#!/usr/bin/env python3
"""
Step 1 + 2A + 2B Pipeline (Non-destructive):
  1. Apply 3 user-verified gameplay bindings (Antonia, CO Wilson, CO Johnson) and resolve
     Story_Voice_0x<VH2> rows in D:\\GTAXI\\speaker_identity_db\\speaker_identity_db.sqlite (+ TSVs).
  2. Reclassify D:\\GTAXI\\extracted_voices\\ via NTFS hard links (os.link, ZERO extra disk space)
     so mixed _Script_Voices mega-folders are cleanly separated per vh2 actor and resolved named
     characters get top-level folders (with anti-contamination <Name>__0x<VH2> guard).
  3. Build D:\\GTAXI\\speaker_identity_db\\production_translation_dubbing_master.tsv + SQLite table.
  4. Sync DumbGta: create audio_catalog_synced.sqlite & context_database_synced.sqlite in
     D:\\GTAXI\\speaker_identity_db\\, update C:\\Users\\HP\\Desktop\\DumbGta\\project\\dubbing_project.sqlite
     (NEVER modifying dubbing_uploads!) and app_config.json (with .bak backups).

Original source databases & game files are STRICTLY READ-ONLY.
"""

from __future__ import annotations

import json
import os
import re
import shutil
import sqlite3
import time
import unicodedata
from collections import Counter, defaultdict
from typing import Any, Dict, Iterable, List, Optional, Set, Tuple

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------
ID_DIR = r"D:\GTAXI\speaker_identity_db"
BACKUP_DIR = os.path.join(ID_DIR, "backups")
ID_DB = os.path.join(ID_DIR, "speaker_identity_db.sqlite")
ACTORS_TSV = os.path.join(ID_DIR, "actors_master.tsv")
DIALOGUE_TSV = os.path.join(ID_DIR, "dialogue_speakers_resolved.tsv")
GXT_TSV = os.path.join(ID_DIR, "gxt_speaker_display_names.tsv")
PROD_TSV = os.path.join(ID_DIR, "production_translation_dubbing_master.tsv")
AUDIO_SYNCED_DB = os.path.join(ID_DIR, "audio_catalog_synced.sqlite")
CTX_SYNCED_DB = os.path.join(ID_DIR, "context_database_synced.sqlite")

ORIG_AUDIO_DB = r"D:\GTAXI\extracted_audio\audio_catalog\audio_catalog.sqlite"
ORIG_CTX_DB = r"D:\GTAXI\extracted_text\context_enriched\context_database.sqlite"
FULL_CTX_TSV = r"D:\GTAXI\extracted_text\context_enriched\american_full_context.tsv"
CHARACTERS_TSV = r"D:\GTAXI\extracted_text\context_enriched\characters.tsv"

AUDIO_ROOT = r"D:\GTAXI\extracted_audio"
VOICES_ROOT = r"D:\GTAXI\extracted_voices"

DUMBGTA_DIR = r"C:\Users\HP\Desktop\DumbGta"
DUMBGTA_PROJECT_DB = os.path.join(DUMBGTA_DIR, "project", "dubbing_project.sqlite")
DUMBGTA_CONFIG = os.path.join(DUMBGTA_DIR, "app_config.json")

WINDOWS_RESERVED = {
    "CON", "PRN", "AUX", "NUL",
    "COM1", "COM2", "COM3", "COM4", "COM5", "COM6", "COM7", "COM8", "COM9",
    "LPT1", "LPT2", "LPT3", "LPT4", "LPT5", "LPT6", "LPT7", "LPT8", "LPT9",
}
TAG_STRIP_RE = re.compile(r"~[^~]+~")

RESOLVED_NAMED_METHODS = {
    "VERIFIED_CHARDIR",
    "USER_VERIFIED_GAMEPLAY",
    "VERIFIED_VH2_JOAAT_TEXT",
    "INFERRED_SELF_INTRO",
    "INFERRED_DIALOGUE_ADDRESS",
}
USER_VERIFIED_BINDINGS: Dict[str, Dict[str, str]] = {
    "0x3DF53282": {
        "resolved_name": "Antonia",
        "display_name_gxt_hash": "0x37B36DBC",
        "resolution_method": "USER_VERIFIED_GAMEPLAY",
        "confidence": "VERIFIED",
        "evidence": "User verified in-game + DumbGta dubs 0xFBABC121/0xC7885907/0xEA00BCA5/0x5CDDD837",
    },
    "0x52AD9F46": {
        "resolved_name": "CO Wilson",
        "display_name_gxt_hash": "0x97811E4A",
        "resolution_method": "USER_VERIFIED_GAMEPLAY",
        "confidence": "VERIFIED",
        "evidence": "User gameplay screenshot INT_PROLO_WNT_TO_OFFICE1_4 + INT_PROLO_NAME_GUARD_01 + Lucia vocative",
    },
    "0x7E01F5EE": {
        "resolved_name": "CO Johnson",
        "display_name_gxt_hash": "0xCDC50AD1",
        "resolution_method": "DERIVED_MISSION_GXT_KEYNAME",
        "confidence": "DERIVED",
        "evidence": "INT_PROLO_GUARD2_* + INT_PROLO_NAME_GUARD_02 (0xCDC50AD1) + refers to C.O. Wilson in 3rd person",
    },
}

PROD_COLS = [
    "record_id", "key_hash", "english", "vietnamese", "text_type", "text_subtype",
    "actor_uid", "vh2_hash", "vh1_archetype_hash", "psin_actor_id_u3", "old_speaker",
    "resolved_speaker", "unique_voice_folder", "script_role_name", "display_name_gxt_hash",
    "speaker_display_tag_resolved", "resolution_method", "speaker_confidence",
    "speaker_gender", "speaker_age", "speaker_role", "speaker_faction",
    "speaker_personality", "speaker_tone", "speaker_emotion",
    "resolved_listener", "listener_vh2_hash", "listener_gender", "listener_age",
    "listener_role", "listener_type", "listener_candidates_resolved", "relationship",
    "conversation_participants_resolved",
    "mission_id", "mission_name", "chapter_id", "scene_id", "scene_name",
    "location_name", "active_protagonist",
    "conversation_id", "conversation_name", "dialogue_order",
    "previous_speaker_resolved", "next_speaker_resolved",
    "dialogue_start_time", "dialogue_end_time", "referenced_characters", "formatting_tags",
    "pronoun_self", "pronoun_target", "pronoun_rule", "translation_note", "key_name",
    "stream_uid", "orig_audio_rel_path", "duration_sec", "voice_dataset_rel_path",
]


def log(msg: str) -> None:
    print(msg, flush=True)


def sanitize_folder_name(name: str, fallback: str = "Unknown") -> str:
    s = unicodedata.normalize("NFKC", name or "").strip()
    s = re.sub(r'[<>:"/\\|?*\x00-\x1f]+', "_", s)
    s = re.sub(r"\s+", " ", s).strip(" .")
    if not s:
        s = fallback
    if s.upper() in WINDOWS_RESERVED:
        s = "_" + s
    return s[:80]


def clean_tag_for_folder(speaker_display_tag: str) -> str:
    raw = (speaker_display_tag or "").strip()
    if " (" in raw:
        raw = raw.split(" (", 1)[0].strip()
    if raw in ("DYNAMIC_PED_TAG_OR_STRANGER", "DYNAMIC_PED_ARCHETYPE_OR_STRANGER", ""):
        return "NPC"
    if "Cop" in raw or "Police" in raw or "SWAT" in raw or "Officer" in raw:
        return "Cop"
    if "Prison Guard" in raw:
        return "Prison_Guard"
    return sanitize_folder_name(raw.replace("|", "_"), "NPC")[:32]


def clean_tagname_ui(speaker_display_tag: str, speaker: str = "") -> str:
    raw = (speaker_display_tag or "").strip()
    if raw:
        if " (" in raw:
            raw = raw.split(" (", 1)[0].strip()
        if raw in ("DYNAMIC_PED_ARCHETYPE_OR_STRANGER", "DYNAMIC_PED_TAG_OR_STRANGER"):
            return "Stranger / NPC"
        return raw
    return (speaker or "").strip() or "UNKNOWN"


def sanitize_snippet(text: str, max_len: int = 44) -> str:
    cleaned = TAG_STRIP_RE.sub(" ", text or "")
    cleaned = re.sub(r"[^A-Za-z0-9]+", "_", cleaned).strip("_")
    if len(cleaned) > max_len:
        cleaned = cleaned[:max_len].rstrip("_")
    return cleaned


def clean_tsv_cell(val: Any) -> str:
    if val is None:
        return ""
    s = str(val)
    return s.replace("\r\n", " ").replace("\n", " ").replace("\r", " ").replace("\t", " ")


def tsv_escape(val: Any) -> str:
    if val is None:
        return ""
    s = str(val)
    if "\t" in s or "\r" in s or "\n" in s or "\\" in s:
        s = s.replace("\\", "\\\\").replace("\t", "\\t").replace("\r", "\\r").replace("\n", "\\n")
    return s


def rvc_readiness_label(clean_minutes: float) -> str:
    if clean_minutes >= 15.0:
        return "EXCELLENT (>=15m)"
    if clean_minutes >= 5.0:
        return "GOOD (5-15m)"
    if clean_minutes >= 1.0:
        return "USABLE (1-5m)"
    return "LIMITED (<1m)"


def export_table_to_tsv(conn: sqlite3.Connection, table: str, out_path: str) -> int:
    cur = conn.cursor()
    cols = [r[1] for r in cur.execute(f'PRAGMA table_info("{table}")').fetchall()]
    cnt = 0
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write("\t".join(cols) + "\n")
        for row in cur.execute(f'SELECT * FROM "{table}"'):
            f.write("\t".join(tsv_escape(v) for v in row) + "\n")
            cnt += 1
    return cnt


def main() -> None:
    t0 = time.time()
    os.makedirs(BACKUP_DIR, exist_ok=True)

    # ------------------------------------------------------------------
    # [1/6] Update speaker_identity_db.sqlite with user-verified bindings
    #       + resolve Story_Voice_0x<VH2> rows
    # ------------------------------------------------------------------
    log("[1/6] Updating speaker_identity_db.sqlite (user bindings + Story_Voice_0x<VH2>)...")
    id_con = sqlite3.connect(ID_DB)
    id_con.execute("PRAGMA journal_mode=OFF")
    id_con.execute("PRAGMA synchronous=OFF")
    id_cur = id_con.cursor()

    # Apply 3 user-verified bindings on actors_master, dialogue_speakers_resolved, gxt_speaker_display_names
    for vh2_hex, binfo in USER_VERIFIED_BINDINGS.items():
        uid = f"ACTOR_{vh2_hex}"
        id_cur.execute(
            """
            UPDATE actors_master
            SET resolved_name=?, display_name_gxt_hash=?, resolution_method=?, confidence=?, evidence=?
            WHERE UPPER(vh2_hash)=?
            """,
            (
                binfo["resolved_name"],
                binfo["display_name_gxt_hash"],
                binfo["resolution_method"],
                binfo["confidence"],
                binfo["evidence"],
                vh2_hex.upper(),
            ),
        )
        id_cur.execute(
            """
            UPDATE dialogue_speakers_resolved
            SET resolved_speaker=?, display_name_gxt_hash=?, resolution_method=?, speaker_confidence=?
            WHERE UPPER(vh2_hash)=?
            """,
            (
                binfo["resolved_name"],
                binfo["display_name_gxt_hash"],
                binfo["resolution_method"],
                binfo["confidence"],
                vh2_hex.upper(),
            ),
        )
        id_cur.execute(
            """
            UPDATE dialogue_speakers_resolved
            SET resolved_listener=?
            WHERE UPPER(listener_vh2_hash)=?
            """,
            (binfo["resolved_name"], vh2_hex.upper()),
        )
        id_cur.execute(
            """
            UPDATE gxt_speaker_display_names
            SET linked_vh2_hash=?, linked_actor_uid=?
            WHERE UPPER(key_hash)=?
            """,
            (vh2_hex, uid, binfo["display_name_gxt_hash"].upper()),
        )

    # Load all actors_master into dict keyed by UPPER vh2_hash
    actors_by_vh2: Dict[str, Dict[str, str]] = {}
    for row in id_cur.execute(
        """
        SELECT actor_uid, vh2_hash, vh1_archetype_hashes, psin_actor_ids_u3,
               resolved_name, script_role_name, display_name_gxt_hash,
               resolution_method, confidence, gender, role_hint, missions
        FROM actors_master
        """
    ):
        vh2_u = (row[1] or "").upper()
        actors_by_vh2[vh2_u] = {
            "actor_uid": row[0] or "",
            "vh2_hash": row[1] or "",
            "vh1_hashes": row[2] or "",
            "u3": row[3] or "",
            "resolved_name": row[4] or "",
            "script_role_name": row[5] or "",
            "gxt_hash": row[6] or "",
            "method": row[7] or "",
            "confidence": row[8] or "",
            "gender": row[9] or "UNKNOWN",
            "role_hint": row[10] or "",
            "missions": row[11] or "",
        }

    # Resolve Story_Voice_0x<VH2> rows in dialogue_speakers_resolved
    sv_updates: List[Tuple[Any, ...]] = []
    for rid, old_sp, sp_gen in id_cur.execute(
        """
        SELECT record_id, old_speaker, speaker_gender
        FROM dialogue_speakers_resolved
        WHERE old_speaker LIKE 'Story_Voice_0x%' AND (vh2_hash = '' OR vh2_hash IS NULL)
        """
    ):
        vh_hex = old_sp[len("Story_Voice_"):].upper()
        ar = actors_by_vh2.get(vh_hex)
        if not ar:
            continue
        disp = ar["resolved_name"] or ar["script_role_name"]
        if not disp:
            continue
        new_gen = ar["gender"] if ar["gender"] in ("MALE", "FEMALE") else sp_gen
        sv_updates.append((
            disp,
            ar["script_role_name"],
            ar["actor_uid"],
            ar["vh2_hash"],
            ar["gxt_hash"],
            ar["method"],
            ar["confidence"],
            new_gen,
            rid,
        ))
    if sv_updates:
        id_cur.executemany(
            """
            UPDATE dialogue_speakers_resolved
            SET resolved_speaker=?, script_role_name=?, actor_uid=?, vh2_hash=?,
                display_name_gxt_hash=?, resolution_method=?, speaker_confidence=?, speaker_gender=?
            WHERE record_id=?
            """,
            sv_updates,
        )
    id_con.commit()
    log(f"  Applied 3 user-verified bindings + resolved {len(sv_updates):,} Story_Voice_0x<VH2> text rows ({time.time()-t0:.1f}s)")

    # Build canonical named speakers set (existing NAMED_CHARACTERs, excluding Story_Voice_*, Ambient_Voice_*, Script_Voice_*)
    canonical_names_lower: Set[str] = set()
    canonical_vh2_by_name_lower: Dict[str, str] = {}
    for row in id_cur.execute(
        "SELECT DISTINCT old_speaker FROM dialogue_speakers_resolved "
        "WHERE old_speaker != '' AND old_speaker NOT LIKE 'Ambient_Voice_%' "
        "AND old_speaker NOT LIKE 'Script_Voice_%' AND old_speaker NOT LIKE 'Story_Voice_%'"
    ):
        nm_low = (row[0] or "").strip().lower()
        if nm_low:
            canonical_names_lower.add(nm_low)
    for vh2_u, ar in actors_by_vh2.items():
        if ar["method"] == "VERIFIED_CHARDIR" and ar["resolved_name"]:
            nm_low = ar["resolved_name"].strip().lower()
            canonical_names_lower.add(nm_low)
            canonical_vh2_by_name_lower.setdefault(nm_low, vh2_u)

    # Also track collisions among newly resolved names across different vh2s
    new_name_vh2s: Dict[str, List[str]] = defaultdict(list)
    for vh2_u, ar in actors_by_vh2.items():
        if ar["method"] in RESOLVED_NAMED_METHODS and ar["method"] != "VERIFIED_CHARDIR" and ar["resolved_name"]:
            new_name_vh2s[ar["resolved_name"].strip().lower()].append(vh2_u)
        elif ar["method"] == "DERIVED_MISSION_GXT_KEYNAME" and ar["resolved_name"] == "CO Johnson":
            new_name_vh2s[ar["resolved_name"].strip().lower()].append(vh2_u)

    # Determine unique_voice_folder per vh2 actor (STRICT ANTI-CONTAMINATION!)
    def is_actor_top_level_named(ar: Dict[str, str]) -> bool:
        if not ar["resolved_name"]:
            return False
        if ar["method"] in RESOLVED_NAMED_METHODS:
            return True
        if ar["method"] == "DERIVED_MISSION_GXT_KEYNAME" and ar["resolved_name"] == "CO Johnson":
            return True
        return False

    actor_unique_folder: Dict[str, str] = {}
    for vh2_u, ar in actors_by_vh2.items():
        if is_actor_top_level_named(ar):
            base = sanitize_folder_name(ar["resolved_name"])
            low = ar["resolved_name"].strip().lower()
            if ar["method"] == "VERIFIED_CHARDIR":
                actor_unique_folder[vh2_u] = base
            else:
                collides_canon = low in canonical_names_lower and canonical_vh2_by_name_lower.get(low) != vh2_u
                collides_new = len(new_name_vh2s.get(low, [])) > 1
                if collides_canon or collides_new:
                    actor_unique_folder[vh2_u] = f"{base}__{ar['vh2_hash']}"
                else:
                    actor_unique_folder[vh2_u] = base
        else:
            # Un-collapsed script actor folder inside _Script_Voices/
            primary_ms = (ar["missions"].split("|")[0] if ar["missions"] else "") or "SCRIPT"
            primary_ms = sanitize_folder_name(primary_ms, "SCRIPT")[:20]
            gen_s = ar["gender"] if ar["gender"] in ("MALE", "FEMALE") else "U"
            role_or_act = ar["resolved_name"] or ar["script_role_name"] or f"Actor_{ar['vh2_hash']}"
            role_or_act = sanitize_folder_name(role_or_act, "Actor")[:32]
            actor_unique_folder[vh2_u] = f"_Script_Voices/{primary_ms}__{gen_s}__{role_or_act}__{ar['vh2_hash']}"

    # Re-export updated actors_master.tsv, dialogue_speakers_resolved.tsv, gxt_speaker_display_names.tsv
    export_table_to_tsv(id_con, "actors_master", ACTORS_TSV)
    export_table_to_tsv(id_con, "dialogue_speakers_resolved", DIALOGUE_TSV)
    export_table_to_tsv(id_con, "gxt_speaker_display_names", GXT_TSV)
    log(f"  Re-exported updated actors/dialogue/gxt TSVs ({time.time()-t0:.1f}s)")

    # Build fast in-memory maps from dialogue_speakers_resolved for extracted_voices + production build
    # key_hash -> list of resolved rows (for audio_catalog matching)
    rid_res: Dict[str, Tuple[Any, ...]] = {}
    kh_res: Dict[str, List[Tuple[Any, ...]]] = defaultdict(list)
    for r in id_cur.execute(
        """
        SELECT record_id, key_hash, old_speaker, resolved_speaker, script_role_name,
               actor_uid, vh2_hash, vh1_archetype_hash, psin_actor_id_u3,
               display_name_gxt_hash, resolution_method, speaker_confidence,
               speaker_gender, resolved_listener, listener_vh2_hash,
               mission_id, conversation_id, dialogue_order, key_name, vietnamese
        FROM dialogue_speakers_resolved
        """
    ):
        rid = r[0]
        kh_u = (r[1] or "").upper()
        rid_res[rid] = r
        if kh_u:
            kh_res[kh_u].append(r)

    # ------------------------------------------------------------------
    # [2/6] Reclassify D:\GTAXI\extracted_voices\ via NTFS hard links
    # ------------------------------------------------------------------
    log("[2/6] Backing up old manifests & reclassifying D:\\GTAXI\\extracted_voices\\ via NTFS hard links...")
    for fn in ("voices_manifest_v2.tsv", "rvc_dataset_summary.tsv"):
        src_p = os.path.join(VOICES_ROOT, fn)
        dst_p = os.path.join(BACKUP_DIR, f"{fn}.bak_before_vh2")
        if os.path.isfile(src_p) and not os.path.isfile(dst_p):
            shutil.copy2(src_p, dst_p)
            log(f"  Backed up {fn} -> {dst_p}")

    # Test NTFS hard link capability BEFORE deleting old folders!
    test_src = None
    adb_ro = sqlite3.connect(f"file:{ORIG_AUDIO_DB}?mode=ro", uri=True)
    for (rp,) in adb_ro.execute(
        "SELECT rel_path FROM audio_streams WHERE classification_confidence='VERIFIED' AND audio_category LIKE 'VOICE_%' LIMIT 10"
    ):
        cand = os.path.join(AUDIO_ROOT, rp.replace("/", os.sep))
        if os.path.isfile(cand):
            test_src = cand
            break
    if not test_src:
        raise RuntimeError("No sample audio file found to test NTFS hard linking!")
    test_dst = os.path.join(VOICES_ROOT, ".__hardlink_probe__")
    try:
        if os.path.exists(test_dst):
            os.remove(test_dst)
        os.link(test_src, test_dst)
        os.remove(test_dst)
    except OSError as exc:
        raise RuntimeError(f"NTFS os.link failed across {AUDIO_ROOT} -> {VOICES_ROOT}: {exc}")

    # Clean old folders & regenerated manifests (preserve backup json & any .bak files)
    removed_dirs = 0
    for entry in os.listdir(VOICES_ROOT):
        ep = os.path.join(VOICES_ROOT, entry)
        if os.path.isdir(ep):
            shutil.rmtree(ep)
            removed_dirs += 1
        elif entry in ("rvc_dataset_summary.tsv", "voices_manifest_v2.tsv", "voices_manifest.json"):
            os.remove(ep)
    log(f"  Cleaned {removed_dirs} old folders in {VOICES_ROOT} ({time.time()-t0:.1f}s)")

    # Helper to pick best resolved identity for an audio_streams row
    def resolve_audio_row(
        rec_id: str,
        kh_raw: str,
        old_sp: str,
        sdt: str,
        sgen: str,
        srole: str,
        min_dur: float = 0.5,
    ) -> Tuple[str, str, str, str, str, str, str]:
        """Return (grp, unique_speaker_label, primary_folder_rel, clean_tag, gender, role, resolved_vh2)."""
        r = rid_res.get(rec_id) if rec_id else None
        if r is None and kh_raw:
            cands = kh_res.get(kh_raw.upper())
            if cands:
                # Prefer exact vh2 match or matching old_speaker
                chosen = cands[0]
                if len(cands) > 1:
                    for c in cands:
                        if c[2] == old_sp and c[6]:
                            chosen = c
                            break
                        if c[6]:
                            chosen = c
                r = chosen

        # Ambient voice (always 1 unique speaker per hash)
        if old_sp.startswith("Ambient_Voice_"):
            ctag = clean_tag_for_folder(sdt)
            gen_s = sanitize_folder_name(sgen or "U", "U")[:12]
            folder = f"_Ambient_Voices/{ctag}__{gen_s}__{sanitize_folder_name(old_sp)}"
            return "AMBIENT_VOICE", old_sp, folder, ctag, (sgen or "UNKNOWN"), (srole or ""), ""

        # Check resolved vh2 actor from speaker_identity_db
        vh2_hex = (r[6] if r else "") or ""
        if not vh2_hex and old_sp.startswith("Story_Voice_0x"):
            vh2_hex = old_sp[len("Story_Voice_"):]
        ar = actors_by_vh2.get(vh2_hex.upper()) if vh2_hex else None

        if ar is not None:
            folder_rel = actor_unique_folder[vh2_hex.upper()]
            gen_use = ar["gender"] if ar["gender"] in ("MALE", "FEMALE") else (sgen or "UNKNOWN")
            role_use = ar["role_hint"] or srole or ar["script_role_name"]
            if is_actor_top_level_named(ar):
                # Unique speaker label matches folder name if disambiguated
                disp = folder_rel if "__0x" in folder_rel else ar["resolved_name"]
                return "NAMED_CHARACTER", disp, folder_rel, disp, gen_use, role_use, ar["vh2_hash"]
            else:
                # Un-collapsed script actor inside _Script_Voices/<mission>__<gender>__<role>__<vh2>
                role_or_act = ar["resolved_name"] or ar["script_role_name"] or f"Actor_{ar['vh2_hash']}"
                unique_sp = f"{role_or_act}__{ar['vh2_hash']}" if not role_or_act.endswith(ar["vh2_hash"]) else role_or_act
                ctag = ar["resolved_name"] or ar["script_role_name"] or clean_tag_for_folder(sdt)
                return "SCRIPT_VOICE", unique_sp, folder_rel, ctag, gen_use, role_use, ar["vh2_hash"]

        # Fallback: unresolved Script_Voice_0x* (not matched to any PSIN vh2)
        if old_sp.startswith("Script_Voice_"):
            ctag = clean_tag_for_folder(sdt)
            gen_s = sanitize_folder_name(sgen or "U", "U")[:12]
            folder = f"_Script_Voices/{ctag}__{gen_s}__{sanitize_folder_name(old_sp)}"
            return "SCRIPT_VOICE", old_sp, folder, ctag, (sgen or "UNKNOWN"), (srole or ""), ""

        # Fallback: unresolved Story_Voice_0x* (keep top-level clean!)
        if old_sp.startswith("Story_Voice_"):
            safe_sv = sanitize_folder_name(old_sp)
            return "STORY_VOICE_UNRESOLVED", old_sp, f"_Story_Voices_Unresolved/{safe_sv}", clean_tag_for_folder(sdt), (sgen or "UNKNOWN"), (srole or ""), ""

        # Existing canonical named character (Lucia, Jason, etc.)
        safe_nm = sanitize_folder_name(old_sp)
        return "NAMED_CHARACTER", old_sp, safe_nm, old_sp, (sgen or "UNKNOWN"), (srole or ""), ""

    sql_audio = """
        SELECT
            stream_uid, bank_off_hex, stream_id_hex, rel_path,
            sample_rate, duration_sec, record_id, key_hash, variation,
            speaker, speaker_display_tag, speaker_gender, speaker_role,
            mission_id, english_text
        FROM audio_streams
        WHERE classification_confidence = 'VERIFIED'
          AND audio_category LIKE 'VOICE_%'
          AND speaker != ''
          AND speaker != 'UNKNOWN'
        ORDER BY speaker,
                 CASE WHEN english_text != '' THEN 0 ELSE 1 END,
                 duration_sec DESC,
                 stream_uid
    """

    folder_counters: Dict[str, int] = {}
    created_dirs: Set[str] = set()
    summary_acc: Dict[Tuple[str, str], Dict[str, Any]] = {}
    hardlinks_created = 0
    skipped_missing = 0
    skipped_short_npc = 0

    # Also track best audio stream per record_id and per key_hash for production master TSV!
    best_audio_by_rid: Dict[str, Tuple[str, str, float, str]] = {}  # rid -> (stream_uid, rel_path, dur, voice_dataset_rel)
    best_audio_by_kh: Dict[str, Tuple[str, str, float, str]] = {}   # kh_u -> (stream_uid, rel_path, dur, voice_dataset_rel)

    manifest_path = os.path.join(VOICES_ROOT, "voices_manifest_v2.tsv")
    summary_path = os.path.join(VOICES_ROOT, "rvc_dataset_summary.tsv")

    with open(manifest_path, "w", encoding="utf-8", newline="\n") as mf:
        mf.write(
            "speaker_group\tspeaker\tdst_rel_path\tsrc_rel_path\tstream_uid\t"
            "key_hash\tvariation\tduration_sec\tsample_rate\tspeaker_display_tag\t"
            "mission_id\tenglish_text\n"
        )
        for row in adb_ro.execute(sql_audio):
            (
                suid, _boff, sid_hex, rel_path, sr, dur, rec_id, kh, var_val,
                old_sp, sdt, sgen, srole, mid, eng_txt
            ) = row
            dur_f = float(dur or 0.0)
            has_text = bool((eng_txt or "").strip())
            is_clean = (dur_f >= 0.5) and has_text

            grp, sp_label, primary_folder, ctag, gen_use, role_use, _vh2 = resolve_audio_row(
                rec_id or "", kh or "", old_sp or "", sdt or "", sgen or "", srole or ""
            )

            # Skip short/unsubtitled clips for ambient & unresolved script voices (same policy as original builder)
            if grp in ("AMBIENT_VOICE", "SCRIPT_VOICE") and not is_clean:
                skipped_short_npc += 1
                # Still record raw audio path for production TSV if missing
                if rec_id and rec_id not in best_audio_by_rid:
                    best_audio_by_rid[rec_id] = (suid, rel_path, dur_f, "")
                if kh and kh.upper() not in best_audio_by_kh:
                    best_audio_by_kh[kh.upper()] = (suid, rel_path, dur_f, "")
                continue

            src_abs = os.path.join(AUDIO_ROOT, rel_path.replace("/", os.sep))
            if not os.path.isfile(src_abs):
                skipped_missing += 1
                continue

            if grp == "NAMED_CHARACTER":
                sub_dir = primary_folder if is_clean else f"_short_and_reactions/{primary_folder}"
            elif grp == "STORY_VOICE_UNRESOLVED":
                leaf = primary_folder.split("/")[-1]
                sub_dir = primary_folder if is_clean else f"_short_and_reactions/{leaf}"
            else:
                sub_dir = primary_folder

            skey = (grp, sp_label)
            sinfo = summary_acc.get(skey)
            if sinfo is None:
                sinfo = {
                    "speaker_group": grp,
                    "speaker": sp_label,
                    "folder_rel_path": primary_folder,
                    "clean_tag": ctag,
                    "gender": gen_use,
                    "role": role_use,
                    "clean_clips": 0,
                    "clean_sec": 0.0,
                    "short_or_grunt_clips": 0,
                }
                summary_acc[skey] = sinfo

            if is_clean:
                sinfo["clean_clips"] += 1
                sinfo["clean_sec"] += dur_f
            else:
                sinfo["short_or_grunt_clips"] += 1

            dst_dir_abs = os.path.join(VOICES_ROOT, sub_dir.replace("/", os.sep))
            if dst_dir_abs not in created_dirs:
                os.makedirs(dst_dir_abs, exist_ok=True)
                created_dirs.add(dst_dir_abs)

            idx_num = folder_counters.get(sub_dir, 0) + 1
            folder_counters[sub_dir] = idx_num

            ext = os.path.splitext(rel_path)[1] or ".ogg"
            hash_part = kh if kh else sid_hex
            if is_clean:
                snip = sanitize_snippet(eng_txt)
                fname = f"{idx_num:05d}_{hash_part}_{snip}{ext}" if snip else f"{idx_num:05d}_{hash_part}{ext}"
            else:
                fname = f"{idx_num:05d}_{hash_part}_{dur_f:.2f}s{ext}"

            dst_abs = os.path.join(dst_dir_abs, fname)
            os.link(src_abs, dst_abs)
            hardlinks_created += 1

            dst_rel = f"{sub_dir}/{fname}"
            if rec_id and (rec_id not in best_audio_by_rid or (not best_audio_by_rid[rec_id][3] and dst_rel)):
                best_audio_by_rid[rec_id] = (suid, rel_path, dur_f, dst_rel)
            if kh:
                ku = kh.upper()
                if ku not in best_audio_by_kh or (not best_audio_by_kh[ku][3] and dst_rel):
                    best_audio_by_kh[ku] = (suid, rel_path, dur_f, dst_rel)

            mf.write(
                "\t".join(
                    clean_tsv_cell(x)
                    for x in (
                        grp, sp_label, dst_rel, rel_path, suid, kh, var_val,
                        round(dur_f, 3), sr, ctag, mid, eng_txt,
                    )
                )
                + "\n"
            )

    adb_ro.close()

    with open(summary_path, "w", encoding="utf-8", newline="\n") as sf:
        sf.write(
            "speaker_group\tspeaker\tfolder_rel_path\tclean_tag\tgender\trole\t"
            "clean_clips\tclean_minutes\tshort_or_grunt_clips\trvc_readiness\n"
        )
        grp_order = {"NAMED_CHARACTER": 0, "SCRIPT_VOICE": 1, "STORY_VOICE_UNRESOLVED": 2, "AMBIENT_VOICE": 3}
        ordered = sorted(
            summary_acc.values(),
            key=lambda d: (grp_order.get(d["speaker_group"], 9), -d["clean_sec"], d["speaker"]),
        )
        for d in ordered:
            mins = round(d["clean_sec"] / 60.0, 2)
            sf.write(
                "\t".join(
                    clean_tsv_cell(x)
                    for x in (
                        d["speaker_group"], d["speaker"], d["folder_rel_path"], d["clean_tag"],
                        d["gender"], d["role"], d["clean_clips"], mins,
                        d["short_or_grunt_clips"], rvc_readiness_label(mins),
                    )
                )
                + "\n"
            )

    grp_counts = Counter(d["speaker_group"] for d in summary_acc.values())
    log(
        f"  Rebuilt extracted_voices: hardlinks={hardlinks_created:,}, skipped_short_npc={skipped_short_npc:,}, "
        f"skipped_missing={skipped_missing:,}, folders={dict(grp_counts)} ({time.time()-t0:.1f}s)"
    )

    # ------------------------------------------------------------------
    # [3/6] Build production_translation_dubbing_master.tsv + SQLite table
    # ------------------------------------------------------------------
    log("[3/6] Building production_translation_dubbing_master.tsv (579,495 rows, 59 cols)...")
    # Load character metadata for age/role/personality lookup by lowercase name
    char_meta_by_name: Dict[str, Tuple[str, str, str]] = {}  # lower -> (gender, age_group, role)
    with open(CHARACTERS_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        ic = {c: i for i, c in enumerate(hdr)}
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            nm = (p[ic["character_name"]] if ic["character_name"] < len(p) else "").strip()
            if nm:
                char_meta_by_name[nm.lower()] = (
                    p[ic["gender"]] if ic["gender"] < len(p) else "UNKNOWN",
                    p[ic["age_group"]] if ic["age_group"] < len(p) else "UNKNOWN",
                    p[ic["role"]] if ic["role"] < len(p) else "",
                )

    # Pass 1 over american_full_context.tsv: collect conversation participants & sequential speaker turns
    conv_participants: Dict[str, Set[str]] = defaultdict(set)
    conv_seq_turns: Dict[str, List[Tuple[int, str, str]]] = defaultdict(list)  # conv_id -> [(order, rid, res_sp)]

    with open(FULL_CTX_TSV, "r", encoding="utf-8", errors="replace") as f:
        hdr = f.readline().rstrip("\r\n").split("\t")
        ic = {c: i for i, c in enumerate(hdr)}
        i_rid = ic["record_id"]
        i_conv = ic["conversation_id"]
        i_ord = ic["dialogue_order"]
        for ln in f:
            p = ln.rstrip("\r\n").split("\t")
            rid = p[i_rid]
            r = rid_res.get(rid)
            if not r:
                continue
            res_sp = r[3]
            cid = r[16] or (p[i_conv] if i_conv < len(p) else "")
            dord = r[17] or (p[i_ord] if i_ord < len(p) else "")
            if cid and res_sp:
                conv_participants[cid].add(res_sp)
                if dord.isdigit():
                    conv_seq_turns[cid].append((int(dord), rid, res_sp))

    prev_sp_by_rid: Dict[str, str] = {}
    next_sp_by_rid: Dict[str, str] = {}
    for cid, turns in conv_seq_turns.items():
        turns.sort(key=lambda x: (x[0], x[1]))
        n = len(turns)
        for i, (_ord_v, rid, _sp) in enumerate(turns):
            if i > 0:
                prev_sp_by_rid[rid] = turns[i - 1][2]
            if i + 1 < n:
                next_sp_by_rid[rid] = turns[i + 1][2]

    # Pass 2: stream write production_translation_dubbing_master.tsv AND collect sync tuples for context/audio DBs
    ctx_sync_map: Dict[str, Tuple[str, str, str, str, str, str, str, str]] = {}
    # rid -> (speaker, sp_disp_tag, sp_gender, listener, lst_gender, conv_participants, prev_sp, next_sp)
    n_prod = 0
    listener_gender_filled = 0
    with open(FULL_CTX_TSV, "r", encoding="utf-8", errors="replace") as fin, \
         open(PROD_TSV, "w", encoding="utf-8", newline="") as fout:
        hdr = fin.readline().rstrip("\r\n").split("\t")
        ic = {c: i for i, c in enumerate(hdr)}
        fout.write("\t".join(PROD_COLS) + "\n")

        def g(p: List[str], col: str) -> str:
            idx = ic.get(col, -1)
            return p[idx] if (0 <= idx < len(p)) else ""

        for ln in fin:
            p = ln.rstrip("\r\n").split("\t")
            rid = g(p, "record_id")
            kh_s = g(p, "key_hash")
            kh_u = kh_s.upper()
            r = rid_res.get(rid)
            if r:
                old_sp, res_sp, role_nm, actor_uid, vh2_h, vh1_h, u3_h, gxt_h, rmethod, rconf, rgen, res_lst, ls_vh2, r_mid, r_cid, r_ord, r_kn, vi_txt = r[2:]
            else:
                old_sp = g(p, "speaker")
                res_sp = old_sp
                role_nm = ""
                actor_uid = ""
                vh2_h = ""
                vh1_h = ""
                u3_h = ""
                gxt_h = ""
                rmethod = "NON_DIALOGUE_OR_UNKNOWN"
                rconf = "NOT_APPLICABLE"
                rgen = g(p, "speaker_gender")
                res_lst = g(p, "listener")
                ls_vh2 = ""
                r_mid = g(p, "mission_id")
                r_cid = g(p, "conversation_id")
                r_ord = g(p, "dialogue_order")
                r_kn = g(p, "key_name")
                vi_txt = g(p, "vietnamese")

            # Compute unique_voice_folder for this row
            if vh2_h and vh2_h.upper() in actor_unique_folder:
                u_folder = actor_unique_folder[vh2_h.upper()]
            elif res_sp.startswith("Ambient_Voice_"):
                u_folder = f"_Ambient_Voices/{clean_tag_for_folder(g(p, 'speaker_display_tag'))}__{sanitize_folder_name(rgen or 'U', 'U')[:12]}__{sanitize_folder_name(res_sp)}"
            elif res_sp.startswith("Story_Voice_"):
                u_folder = f"_Story_Voices_Unresolved/{sanitize_folder_name(res_sp)}"
            elif res_sp.startswith("Script_Voice_"):
                u_folder = f"_Script_Voices/{clean_tag_for_folder(g(p, 'speaker_display_tag'))}__{sanitize_folder_name(rgen or 'U', 'U')[:12]}__{sanitize_folder_name(res_sp)}"
            elif res_sp:
                u_folder = sanitize_folder_name(res_sp)
            else:
                u_folder = ""

            # speaker_display_tag_resolved
            sp_tag_old = g(p, "speaker_display_tag")
            if vh2_h and vh2_h.upper() in actors_by_vh2:
                ar_sp = actors_by_vh2[vh2_h.upper()]
                if is_actor_top_level_named(ar_sp):
                    sp_tag_res = ar_sp["resolved_name"]
                elif ar_sp["script_role_name"]:
                    sp_tag_res = f"{ar_sp['script_role_name']} ({sp_tag_old.split(' (')[0]})" if sp_tag_old and "DYNAMIC" not in sp_tag_old else ar_sp["script_role_name"]
                else:
                    sp_tag_res = sp_tag_old
            else:
                sp_tag_res = sp_tag_old

            # Speaker gender/age/role enrichment
            sp_gen = rgen if rgen in ("MALE", "FEMALE") else g(p, "speaker_gender")
            sp_age = g(p, "speaker_age")
            sp_role = g(p, "speaker_role")
            cm_sp = char_meta_by_name.get((res_sp or "").lower())
            if cm_sp:
                if sp_gen not in ("MALE", "FEMALE") and cm_sp[0] in ("MALE", "FEMALE"):
                    sp_gen = cm_sp[0]
                if (not sp_age or sp_age == "UNKNOWN") and cm_sp[1] and cm_sp[1] != "UNKNOWN":
                    sp_age = cm_sp[1]
                if not sp_role and cm_sp[2]:
                    sp_role = cm_sp[2]

            # Listener gender/age/role recomputed from listener_vh2_hash & resolved_listener!
            ls_gen = g(p, "listener_gender")
            ls_age = g(p, "listener_age")
            ls_role = g(p, "listener_role")
            if ls_vh2 and ls_vh2.upper() in actors_by_vh2:
                ar_ls = actors_by_vh2[ls_vh2.upper()]
                if ar_ls["gender"] in ("MALE", "FEMALE"):
                    ls_gen = ar_ls["gender"]
                if not ls_role and ar_ls["role_hint"]:
                    ls_role = ar_ls["role_hint"]
            cm_ls = char_meta_by_name.get((res_lst or "").lower())
            if cm_ls:
                if ls_gen not in ("MALE", "FEMALE") and cm_ls[0] in ("MALE", "FEMALE"):
                    ls_gen = cm_ls[0]
                if (not ls_age or ls_age == "UNKNOWN") and cm_ls[1] and cm_ls[1] != "UNKNOWN":
                    ls_age = cm_ls[1]
                if not ls_role and cm_ls[2]:
                    ls_role = cm_ls[2]
            if ls_gen in ("MALE", "FEMALE"):
                listener_gender_filled += 1

            # Conversation participants & candidates (ONLY for real PSIN CONV_* conversations, NOT CTX_0x* ambient buckets!)
            cid = r_cid or g(p, "conversation_id")
            is_real_conv = cid.startswith("CONV_")
            parts_set = conv_participants.get(cid) if is_real_conv else None
            if parts_set:
                parts_str = ", ".join(sorted(parts_set))
            elif is_real_conv:
                parts_str = g(p, "conversation_participants")
            else:
                parts_str = ""
            if res_lst:
                cands_str = res_lst
            elif parts_set:
                others = sorted(x for x in parts_set if x != res_sp)
                cands_str = ", ".join(others) if others else ""
            elif is_real_conv:
                cands_str = g(p, "listener_candidates")
            else:
                cands_str = ""

            prev_sp = prev_sp_by_rid.get(rid, "")
            next_sp = next_sp_by_rid.get(rid, "")

            # Best audio stream link
            aud_info = best_audio_by_rid.get(rid) or (best_audio_by_kh.get(kh_u) if kh_u else None)
            if aud_info:
                suid, orig_rp, dur_f, ds_rp = aud_info
                dur_s = f"{dur_f:.3f}"
            else:
                suid = ""
                orig_rp = g(p, "audio_file")
                dur_s = g(p, "duration_sec")
                ds_rp = ""

            out_row = [
                rid, kh_s, g(p, "text"), vi_txt or g(p, "vietnamese"), g(p, "text_type"), g(p, "text_subtype"),
                actor_uid, vh2_h, vh1_h, u3_h, old_sp,
                res_sp, u_folder, role_nm, gxt_h,
                sp_tag_res, rmethod, rconf,
                sp_gen, sp_age, sp_role, g(p, "speaker_faction"),
                g(p, "speaker_personality"), g(p, "speaker_tone"), g(p, "speaker_emotion"),
                res_lst, ls_vh2, ls_gen, ls_age,
                ls_role, g(p, "listener_type"), cands_str, g(p, "relationship"),
                parts_str,
                r_mid or g(p, "mission_id"), g(p, "mission_name"), g(p, "chapter_id"), g(p, "scene_id"), g(p, "scene_name"),
                g(p, "location_name"), g(p, "active_protagonist"),
                cid, g(p, "conversation_name"), r_ord or g(p, "dialogue_order"),
                prev_sp, next_sp,
                g(p, "dialogue_start_time"), g(p, "dialogue_end_time"), g(p, "referenced_characters"), g(p, "formatting_tags"),
                g(p, "pronoun_self"), g(p, "pronoun_target"), g(p, "pronoun_rule"), g(p, "translation_note"), r_kn or g(p, "key_name"),
                suid, orig_rp, dur_s, ds_rp,
            ]
            fout.write("\t".join(tsv_escape(v) for v in out_row) + "\n")
            ctx_sync_map[rid] = (res_sp, sp_tag_res, sp_gen, res_lst, ls_gen, parts_str, prev_sp, next_sp)
            n_prod += 1

    log(f"  Wrote production_translation_dubbing_master.tsv: {n_prod:,} rows, listener_gender filled={listener_gender_filled:,} ({time.time()-t0:.1f}s)")

    # Import production_translation_dubbing_master into speaker_identity_db.sqlite
    id_cur.execute("DROP TABLE IF EXISTS production_translation_dubbing_master")
    col_defs = ", ".join(f'"{c}" TEXT PRIMARY KEY' if c == "record_id" else f'"{c}" TEXT' for c in PROD_COLS)
    id_cur.execute(f"CREATE TABLE production_translation_dubbing_master ({col_defs})")
    ph = ",".join("?" for _ in PROD_COLS)
    ins_sql = f"INSERT INTO production_translation_dubbing_master VALUES ({ph})"
    batch: List[List[str]] = []
    with open(PROD_TSV, "r", encoding="utf-8") as f:
        f.readline()
        for ln in f:
            vals = ln.rstrip("\r\n").split("\t")
            if len(vals) < len(PROD_COLS):
                vals.extend([""] * (len(PROD_COLS) - len(vals)))
            batch.append(vals[: len(PROD_COLS)])
            if len(batch) >= 10000:
                id_cur.executemany(ins_sql, batch)
                batch.clear()
    if batch:
        id_cur.executemany(ins_sql, batch)
    for isql in [
        'CREATE INDEX idx_prod_kh ON production_translation_dubbing_master("key_hash")',
        'CREATE INDEX idx_prod_vh2 ON production_translation_dubbing_master("vh2_hash")',
        'CREATE INDEX idx_prod_sp ON production_translation_dubbing_master("resolved_speaker")',
        'CREATE INDEX idx_prod_mission ON production_translation_dubbing_master("mission_id")',
        'CREATE INDEX idx_prod_conv ON production_translation_dubbing_master("conversation_id")',
        'CREATE INDEX idx_prod_method ON production_translation_dubbing_master("resolution_method")',
    ]:
        id_cur.execute(isql)
    id_con.commit()
    id_integ = id_cur.execute("PRAGMA integrity_check").fetchone()[0]
    id_con.close()
    log(f"  Imported production_translation_dubbing_master into speaker_identity_db.sqlite (integrity={id_integ}, {time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # [4/6] Create synced audio_catalog_synced.sqlite (original untouched)
    # ------------------------------------------------------------------
    log("[4/6] Creating audio_catalog_synced.sqlite...")
    if os.path.exists(AUDIO_SYNCED_DB):
        os.remove(AUDIO_SYNCED_DB)
    shutil.copy2(ORIG_AUDIO_DB, AUDIO_SYNCED_DB)
    acon = sqlite3.connect(AUDIO_SYNCED_DB)
    acon.execute("PRAGMA journal_mode=OFF")
    acon.execute("PRAGMA synchronous=OFF")
    acur = acon.cursor()

    audio_updates: List[Tuple[str, str, str, str, str, str]] = []
    for suid, rec_id, kh_raw, old_sp, sdt, sgen, srole, old_lst in acur.execute(
        """
        SELECT stream_uid, record_id, key_hash, speaker, speaker_display_tag,
               speaker_gender, speaker_role, listener
        FROM audio_streams
        WHERE audio_category LIKE 'VOICE_%' AND speaker != '' AND speaker != 'UNKNOWN'
        """
    ):
        r = rid_res.get(rec_id) if rec_id else None
        if r is None and kh_raw:
            cands = kh_res.get(kh_raw.upper())
            if cands:
                r = next((c for c in cands if c[2] == old_sp and c[6]), cands[0])
        if not r:
            continue
        vh2_h = (r[6] or "").upper()
        if not vh2_h and old_sp.startswith("Story_Voice_0x"):
            vh2_h = old_sp[len("Story_Voice_"):].upper()
        ar = actors_by_vh2.get(vh2_h) if vh2_h else None
        if not ar:
            continue

        if is_actor_top_level_named(ar):
            new_sp = ar["resolved_name"]
            new_tag = ar["resolved_name"]
        elif ar["script_role_name"]:
            new_sp = ar["script_role_name"]
            new_tag = ar["script_role_name"]
        else:
            new_sp = f"Script_Actor_{ar['vh2_hash']}"
            new_tag = sdt or new_sp
        new_gen = ar["gender"] if ar["gender"] in ("MALE", "FEMALE") else (sgen or "")
        new_role = ar["role_hint"] or srole or ar["script_role_name"]
        new_lst = r[13] or old_lst or ""
        if new_sp != old_sp or new_tag != sdt or new_gen != sgen or new_lst != old_lst:
            audio_updates.append((new_sp, new_tag, new_gen, new_role, new_lst, suid))

    if audio_updates:
        acur.executemany(
            """
            UPDATE audio_streams
            SET speaker=?, speaker_display_tag=?, speaker_gender=?, speaker_role=?, listener=?
            WHERE stream_uid=?
            """,
            audio_updates,
        )
    acon.commit()
    a_integ = acur.execute("PRAGMA integrity_check").fetchone()[0]
    acon.close()
    log(f"  audio_catalog_synced.sqlite updated {len(audio_updates):,} VOICE_* rows (integrity={a_integ}, {time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # [5/6] Create synced context_database_synced.sqlite (original untouched)
    # ------------------------------------------------------------------
    log("[5/6] Creating context_database_synced.sqlite...")
    if os.path.exists(CTX_SYNCED_DB):
        os.remove(CTX_SYNCED_DB)
    shutil.copy2(ORIG_CTX_DB, CTX_SYNCED_DB)
    ccon = sqlite3.connect(CTX_SYNCED_DB)
    ccon.execute("PRAGMA journal_mode=OFF")
    ccon.execute("PRAGMA synchronous=OFF")
    ccur = ccon.cursor()

    ctx_updates: List[Tuple[str, str, str, str, str, str, str, str, str]] = []
    for rid, old_sp, old_tag, old_gen, old_lst, old_lg, old_cp, old_ps, old_ns in ccur.execute(
        """
        SELECT record_id, speaker, speaker_display_tag, speaker_gender, listener,
               listener_gender, conversation_participants, previous_speaker, next_speaker
        FROM text_entries
        """
    ):
        nw = ctx_sync_map.get(rid)
        if not nw:
            continue
        if nw != (old_sp, old_tag, old_gen, old_lst, old_lg, old_cp, old_ps, old_ns):
            ctx_updates.append((*nw, rid))

    if ctx_updates:
        ccur.executemany(
            """
            UPDATE text_entries
            SET speaker=?, speaker_display_tag=?, speaker_gender=?, listener=?,
                listener_gender=?, conversation_participants=?, previous_speaker=?, next_speaker=?
            WHERE record_id=?
            """,
            ctx_updates,
        )
    ccon.commit()
    c_integ = ccur.execute("PRAGMA integrity_check").fetchone()[0]
    ccon.close()
    log(f"  context_database_synced.sqlite updated {len(ctx_updates):,} text_entries rows (integrity={c_integ}, {time.time()-t0:.1f}s)")

    # ------------------------------------------------------------------
    # [6/6] Update DumbGta dubbing_project.sqlite & app_config.json
    #       (with .bak backups; NEVER modify dubbing_uploads!)
    # ------------------------------------------------------------------
    log("[6/6] Syncing C:\\Users\\HP\\Desktop\\DumbGta\\project\\dubbing_project.sqlite & app_config.json...")
    proj_bak = DUMBGTA_PROJECT_DB + ".bak"
    if not os.path.exists(proj_bak):
        shutil.copy2(DUMBGTA_PROJECT_DB, proj_bak)
    cfg_bak = DUMBGTA_CONFIG + ".bak"
    if not os.path.exists(cfg_bak):
        shutil.copy2(DUMBGTA_CONFIG, cfg_bak)

    pcon = sqlite3.connect(DUMBGTA_PROJECT_DB)
    pcur = pcon.cursor()
    dub_cnt_before = pcur.execute("SELECT COUNT(*) FROM dubbing_uploads").fetchone()[0]

    sub_updates: List[Tuple[str, str, str, int]] = []
    gid_tags: Dict[str, Set[str]] = defaultdict(set)
    for sid_pk, gid, rec_id, kh_raw, old_sp, old_tag, old_lst in pcur.execute(
        "SELECT id, group_id, record_id, key_hash, speaker, speaker_display_tag, listener FROM cutscene_group_subtitles"
    ):
        nw = ctx_sync_map.get(rec_id) if rec_id else None
        if nw is None and kh_raw:
            cands = kh_res.get(kh_raw.upper())
            if cands:
                nw = ctx_sync_map.get(cands[0][0])
        if nw:
            n_sp, n_tag, _ng, n_lst = nw[0], nw[1], nw[2], nw[3]
            if (n_sp, n_tag, n_lst) != (old_sp, old_tag, old_lst):
                sub_updates.append((n_sp, n_tag, n_lst, sid_pk))
            ctag = clean_tagname_ui(n_tag, n_sp)
            if ctag:
                gid_tags[gid].add(ctag)
        else:
            ctag = clean_tagname_ui(old_tag, old_sp)
            if ctag:
                gid_tags[gid].add(ctag)

    if sub_updates:
        pcur.executemany(
            "UPDATE cutscene_group_subtitles SET speaker=?, speaker_display_tag=?, listener=? WHERE id=?",
            sub_updates,
        )

    grp_updates: List[Tuple[str, str, str]] = []
    for gid, old_stxt in pcur.execute("SELECT group_id, search_text FROM cutscene_groups"):
        tset = gid_tags.get(gid)
        if not tset:
            continue
        tlist = sorted(tset)
        stxt = old_stxt or ""
        add_tokens = [t for t in tlist if t.lower() not in stxt.lower()]
        if add_tokens:
            stxt = (stxt + " " + " ".join(add_tokens)).strip()
        grp_updates.append((json.dumps(tlist, ensure_ascii=False), stxt, gid))
    if grp_updates:
        pcur.executemany(
            "UPDATE cutscene_groups SET tagnames_json=?, search_text=? WHERE group_id=?",
            grp_updates,
        )

    pcon.commit()
    dub_cnt_after = pcur.execute("SELECT COUNT(*) FROM dubbing_uploads").fetchone()[0]
    p_integ = pcur.execute("PRAGMA integrity_check").fetchone()[0]
    pcon.close()
    assert dub_cnt_before == dub_cnt_after, f"dubbing_uploads count changed: {dub_cnt_before} -> {dub_cnt_after}"

    # Update app_config.json cleanly preserving all other user settings
    with open(DUMBGTA_CONFIG, "r", encoding="utf-8") as f:
        app_cfg = json.load(f)
    app_cfg["extracted_voices_dir"] = VOICES_ROOT
    app_cfg["audio_db"] = AUDIO_SYNCED_DB
    app_cfg["context_db"] = CTX_SYNCED_DB
    tmp_cfg = DUMBGTA_CONFIG + ".tmp"
    with open(tmp_cfg, "w", encoding="utf-8") as f:
        json.dump(app_cfg, f, ensure_ascii=False, indent=2)
    os.replace(tmp_cfg, DUMBGTA_CONFIG)

    log(
        f"  DumbGta updated: cutscene_subs={len(sub_updates):,}, cutscene_groups={len(grp_updates):,}, "
        f"dubbing_uploads={dub_cnt_after} (untouched), integrity={p_integ}"
    )
    log(f"ALL DONE in {time.time()-t0:.1f}s!")


if __name__ == "__main__":
    main()

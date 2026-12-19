# GTA VI Speaker Identity Database — Report

- **Generated in**: `44.3s`
- **Output Directory**: `D:\GTAXI\speaker_identity_db\`
- **SQLite Integrity**: `ok`
- **Non-destructive guarantee**: Zero existing files outside `D:\GTAXI\speaker_identity_db\` were modified.

## 1. Key Findings

1. **Every on-screen speaker name is already a GXT2 text entry** inside `american_all_text.tsv` / `localization.tsv` (not just `final:898`, also mission tables such as `final:1061` where `Antonia = 0x37B36DBC`, `CO Wilson = 0x97811E4A`, `CO Johnson = 0xCDC50AD1`, `Stefanie Gates = 0x525A4345`). Editing those `key_hash` rows directly in `localization.tsv` renames the speaker on screen without needing `speakers.json`.
2. **Why `Antonia` was mislabeled `Prison_Guard__Script_Voice_0x01C121F7`**: The old pipeline kept `vh1` (base ambient archetype hash, e.g. `0x01C121F7`, `0x87BFF09A` shared by 323 characters) and discarded **`vh2`** (exact script actor voice hash) and **`u3`** (16-bit global actor ID) inside `PSIN 0x254DA006` (`CParticipant` schema `0xAAFD3816`, 20 bytes `<5I`).
   - For Antonia's prologue line (`INT_PROLO_IG46_OPENING_1`, `0xFBABC121`): `vh1 = 0x01C121F7`, **`vh2 = 0x3DF53282` (`joaat("PROLO_CELLMATE4")`)**, **`u3 = 0x7EDF`**.
   - The final runtime binding `PROLO_CELLMATE4 -> 0x37B36DBC (Antonia)` executes inside the compiled mission script `int_prolo.ysc` (encrypted in `story000_script.rpf @ 0x18000..0x3127000`), which sets `[ped_speech_comp + 0x184]` read by `SubtitleTagEngine (0x142845530)`.

## 2. Output Files

| File | Rows | Description |
|---|---:|---|
| `actors_master.tsv` | 2,974 | One row per unique `vh2` script actor (un-collapsed from 424 shared `vh1` archetypes) |
| `dialogue_speakers_resolved.tsv` | 579,495 | All `579,495` text records with resolved speaker, `script_role_name`, `vh2`, `vh1`, `u3`, GXT display hash, confidence, and listener |
| `gxt_speaker_display_names.tsv` | 4,256 | All speaker display-name GXT2 hashes across `final:898`, mission `final:*` tables (`>=650`), and `story000:593` |
| `speaker_identity_db.sqlite` | 3 tables | Indexed SQLite database (`actors_master`, `dialogue_speakers_resolved`, `gxt_speaker_display_names`) |

## 3. Actor Resolution Breakdown (`actors_master.tsv`)

| Method | Unique `vh2` Actors |
|---|---:|
| `UNRESOLVED_SCRIPT_ACTOR` | 2,199 |
| `VERIFIED_VH2_SCRIPT_ROLE` | 470 |
| `VERIFIED_CHARDIR` | 191 |
| `INFERRED_DIALOGUE_ADDRESS` | 56 |
| `VERIFIED_VH2_JOAAT_TEXT` | 25 |
| `DERIVED_MISSION_GXT_KEYNAME` | 17 |
| `INFERRED_SELF_INTRO` | 16 |

Total actors with cracked `script_role_name`: **500** / **2,974**
Total cracked `<MISSION_ID>_NAME_*` GXT labels: **40** across **25** missions

## 4. Dialogue Row Breakdown (`dialogue_speakers_resolved.tsv`)

| Method | Rows |
|---|---:|
| `AMBIENT_VOICE` | 244,124 |
| `VERIFIED_CHARDIR` | 92,424 |
| `NON_DIALOGUE_OR_UNKNOWN` | 85,923 |
| `EXISTING_NAMED` | 57,215 |
| `EXISTING_UNRESOLVED` | 39,483 |
| `UNRESOLVED_SCRIPT_ACTOR` | 38,833 |
| `INFERRED_DIALOGUE_ADDRESS` | 9,056 |
| `VERIFIED_VH2_SCRIPT_ROLE` | 8,577 |
| `INFERRED_SELF_INTRO` | 2,565 |
| `VERIFIED_VH2_JOAAT_TEXT` | 1,061 |
| `DERIVED_MISSION_GXT_KEYNAME` | 234 |

## 5. Next Step for Encrypted `.ysc` Bindings (Optional)

To auto-capture runtime-assigned names like `PROLO_CELLMATE4 -> 0x37B36DBC (Antonia)` that live only inside encrypted `.ysc` bytecode, a lightweight read-only logger hook on `SubtitleTagEngine` (`0x142845530`) in `gta6_vi_dub_hook.dll` can log `(voiceHash, keyHash, displayNameGxtHash)` during gameplay.

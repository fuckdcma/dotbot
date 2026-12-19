from pathlib import Path
import re
import shutil
import tempfile


def merge_tsv(
    input_dir: str = ".",
    output_path: str = "american_bot_ready_patch_merged.tsv",
    source_stem: str = "american_bot_ready_patch",
    has_header: bool = False,
    encoding: str = "utf-8",
) -> None:
    folder = Path(input_dir)
    output = Path(output_path)
    pattern = re.compile(rf"{re.escape(source_stem)}_patch_(\d+)\.tsv")
    patches = []

    for path in folder.glob("*.tsv"):
        match = pattern.fullmatch(path.name)
        if path.is_file() and match:
            patches.append((int(match.group(1)), path))

    # Sắp xếp theo số patch, không phải theo tên chữ.
    patches.sort(key=lambda item: item[0])

    if not patches:
        raise FileNotFoundError(f"Không tìm thấy patch TSV trong {folder.resolve()}")

    for expected, (index, path) in enumerate(patches, start=1):
        if index != expected:
            raise ValueError(f"Thiếu hoặc trùng patch: cần patch {expected:03d}, gặp {path.name}")
        if path.resolve() == output.resolve():
            raise ValueError("File đầu ra không được trùng file patch.")

    output.parent.mkdir(parents=True, exist_ok=True)
    temp_path = None
    header = None

    try:
        # Chỉ thay file đầu ra sau khi toàn bộ patch được gộp thành công.
        with tempfile.NamedTemporaryFile(
            mode="w", encoding=encoding, newline="",
            dir=output.parent, prefix=output.name + ".", suffix=".tmp",
            delete=False,
        ) as merged:
            temp_path = Path(merged.name)

            for index, path in patches:
                with path.open("r", encoding=encoding, newline="") as infile:
                    if has_header:
                        current_header = infile.readline()
                        if not current_header:
                            raise ValueError(f"Patch rỗng: {path.name}")
                        if header is None:
                            header = current_header
                            merged.write(header)
                        elif current_header != header:
                            raise ValueError(f"Header không khớp: {path.name}")

                    shutil.copyfileobj(infile, merged)

                print(f"Đã gộp {index}/{len(patches)}: {path.name}")

        temp_path.replace(output)
    finally:
        if temp_path is not None:
            temp_path.unlink(missing_ok=True)

    print(f"Hoàn tất! Đã gộp {len(patches)} patch.")
    print(f"File đầu ra: {output.resolve()}")


if __name__ == "__main__":
    merge_tsv(
        input_dir=".",
        output_path="american_bot_ready_merged.tsv",
        source_stem="american_bot_ready",
        has_header=False,
        encoding="utf-8",
    )

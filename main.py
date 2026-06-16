from storage.disk_manager import calculate_disk_blocks
from storage.io_helper import safe_create_dir
from analytics.time_validator import parse_and_inspect_date


def get_file_type(filename):
    if filename.endswith(".mp3"):
        return "audio"

    if filename.endswith(".mp4"):
        return "video"

    return "unknown"


def show_valid_file(media_file, blocks, folder_name):
    print("[TỆP TIN: " + media_file["filename"] + "]")
    print(" + Dung lượng thực tế:", f"{media_file['size_bytes']:,}", "Bytes")
    print(" + Số khối phân vùng (4KB Block):", blocks, "Blocks")
    print(
        " + Trạng thái phân loại: 🟢 HỢP LỆ "
        "(Lưu trữ vào thư mục '" + folder_name + "')"
    )
    print()


def show_invalid_file(media_file):
    print("[TỆP TIN: " + media_file["filename"] + "]")
    parse_and_inspect_date(media_file["upload_at"])
    print()


def main():
    raw_files = [
        {
            "filename": "pod_ep1.mp3",
            "size_bytes": 4500,
            "duration_sec": 180,
            "upload_at": "2026-06-10"
        },
        {
            "filename": "movie_trailer.mp4",
            "size_bytes": 105000,
            "duration_sec": 145,
            "upload_at": "2026-06-31"
        },
        {
            "filename": "clip_short.mp4",
            "size_bytes": 8200,
            "duration_sec": 15,
            "upload_at": "2026-05-15"
        }
    ]

    success_count = 0

    print("======== HỆ THỐNG QUẢN LÝ LƯU TRỮ RIKKEI MEDIA ======")

    safe_create_dir("media_vault")
    print("[SYSTEM] Kiểm tra hạ tầng lưu trữ... Hoàn tất.")
    print("-" * 75)

    for media_file in raw_files:
        upload_date = parse_and_inspect_date(media_file["upload_at"])

        if upload_date is None:
            show_invalid_file(media_file)
            continue

        folder_name = get_file_type(media_file["filename"])
        save_path = "media_vault/" + folder_name

        safe_create_dir(save_path)

        blocks = calculate_disk_blocks(media_file["size_bytes"])

        show_valid_file(media_file, blocks, folder_name)

        success_count = success_count + 1

    print("=" * 56)
    print(
        "TIẾN ĐỘ QUÉT: Hoàn thành xử lý "
        + str(success_count)
        + "/"
        + str(len(raw_files))
        + " tệp tin thành công. Hệ thống ổn định."
    )


if __name__ == "__main__":
    main()
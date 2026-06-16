import datetime


def parse_and_inspect_date(date_str):
    try:
        upload_date = datetime.datetime.strptime(date_str, "%Y-%m-%d")
        return upload_date

    except ValueError:
        print(
            " + Trạng thái phân loại: 🔴 THẤT BẠI "
            "(Lỗi: Định dạng ngày upload '"
            + date_str
            + "' không tồn tại)"
        )
        return None
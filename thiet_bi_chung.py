"""Phát hiện nhiều tài khoản khách hàng Xanh SM dùng chung một thiết bị (dấu hiệu lạm dụng khuyến mãi)."""


def shared_devices(logins, limit):
    """Dict thiết bị -> list tài khoản khác nhau (thứ tự gặp lần đầu), chỉ gồm thiết bị có ít nhất limit tài khoản."""
    if limit < 2:
        raise ValueError("Ngưỡng phải từ 2 trở lên")

    accounts_of = {}
    seen = set()

    for account, device in logins:
        account = account.strip().upper()
        device = device.strip().upper()
        pair = (account, device)

        if pair not in seen:
            seen.add(pair)

            if device not in accounts_of:
                accounts_of[device] = []

            accounts_of[device].append(account)

    result = {}

    for device in accounts_of:
        if len(accounts_of[device]) >= limit:
            result[device] = accounts_of[device]

    return result

def suspicious_accounts(logins, limit):
    """List tài khoản (không trùng, thứ tự gặp lần đầu trong kết quả shared_devices) cần khóa khuyến mãi."""
    devices = shared_devices(logins, limit)

    result = []
    seen_accounts = set()

    for device in devices:
        for account in devices[device]:
            if account not in seen_accounts:
                seen_accounts.add(account)
                result.append(account)

    return result

def alert_lines(logins, limit):
    """Các dòng cảnh báo gửi nhóm chống gian lận."""
    devices = shared_devices(logins, limit)

    if len(devices) == 0:
        return ["Không có thiết bị đáng ngờ"]

    result = []

    for device in devices:
        accounts = devices[device]

        line = (f"Thiết bị {device}: {len(accounts)} tài khoản " f"({', '.join(accounts)})")

        result.append(line)

    return result

if __name__ == "__main__":
    logins = [("KH001", "dev-a1"), ("KH002", "DEV-B7"), ("KH003", "DEV-A1"), ("KH001", "DEV-A1"),
              ("KH004", "DEV-A1 "), ("KH005", "DEV-C3"), ("KH002", "DEV-C3"), ("kh006", "DEV-B7"), ("KH005", "DEV-B7")]
    for line in alert_lines(logins, 3):
        print(line)
    print("Khóa khuyến mãi (ngưỡng 2):", suspicious_accounts(logins, 2))
    try:
        shared_devices(logins, 1)
    except ValueError as error:
        print("Ngưỡng 1:", error)
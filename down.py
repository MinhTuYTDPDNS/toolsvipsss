import requests
import subprocess
import sys
import os

# ==============================================================================
# QUAN TRỌNG: Hãy thay thế các URL placeholder bên dưới bằng link thật của bạn
# Link phải là link tải trực tiếp (raw link).
# Ví dụ trên GitHub, bạn phải bấm vào file rồi chọn nút "Raw".
# ==============================================================================
URL_REQUIREMENTS = "https://your-link.com/path/to/your/requirements.txt"
URL_SXS_DATA = "https://your-link.com/path/to/your/sxs.txt"


def download_file(url, filename):
    """Tải một file từ URL và lưu vào thư mục hiện tại."""
    print(f"[*] Đang tải {filename} từ URL...")
    try:
        response = requests.get(url, timeout=30)
        # Kiểm tra xem yêu cầu có thành công không (status code 200)
        response.raise_for_status()
        
        with open(filename, 'wb') as f:
            f.write(response.content)
        print(f"[+] Tải thành công '{filename}'")
        return True
    except requests.exceptions.RequestException as e:
        print(f"[!] LỖI: Không thể tải {filename}. Lỗi: {e}")
        return False

def install_requirements(filename="requirements.txt"):
    """Cài đặt các gói từ file requirements.txt."""
    print(f"\n[*] Đang cài đặt các thư viện từ {filename}...")
    try:
        # Dùng sys.executable để đảm bảo dùng đúng pip của phiên bản Python đang chạy
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", filename])
        print("[+] Cài đặt thư viện thành công!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"[!] LỖI: Quá trình cài đặt thất bại. Lỗi: {e}")
        return False

if __name__ == "__main__":
    print("--- Bắt đầu quá trình thiết lập tự động ---")

    # Bước 1: Tải và cài đặt requirements.txt
    if download_file(URL_REQUIREMENTS, "requirements.txt"):
        if install_requirements():
            # Xóa file requirements.txt sau khi cài xong để gọn gàng
            try:
                os.remove("requirements.txt")
                print("[*] Đã dọn dẹp file requirements.txt")
            except OSError as e:
                print(f"[!] Lỗi khi dọn dẹp file: {e}")
        else:
            print("[!] Dừng lại do không cài được thư viện.")
            sys.exit(1) # Thoát script nếu cài đặt lỗi
    else:
        print("[!] Dừng lại do không tải được requirements.txt.")
        sys.exit(1) # Thoát script nếu tải lỗi

    # Bước 2: Tải file dữ liệu sxs.txt
    print("\n[*] Chuyển sang tải file dữ liệu...")
    download_file(URL_SXS_DATA, "sxs.txt")

    print("\n--- Hoàn tất! ---")
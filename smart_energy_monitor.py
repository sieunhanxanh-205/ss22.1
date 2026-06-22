import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)
logger = logging.getLogger(__name__)


def show_devices(devices: list) -> None:
    """Hàm xử lý hiển thị: Duyệt danh sách thiết bị và in bảng căn lề bằng f-string."""
    if not devices:
        print("\n" + "="*50)
        print(" THÔNG BÁO: HỆ THỐNG GIÁM SÁT TRỐNG (KHÔNG CÓ DỮ LIỆU) ")
        print("="*50)
        return

    print("\n" + "=" * 75)
    print(f"{'Mã TB':<8}{'Vị Trí Xưởng':<22}{'Chỉ Số Cũ':<12}{'Chỉ Số Mới':<12}{'Trạng Thái':<12}")
    print("-" * 75)
    for dev in devices:
        print(f"{dev['id']:<8}{dev['location']:<22}{dev['old_index']:<12}{dev['new_index']:<12}{dev['status']:<12}")
    print("=" * 75)


def update_indices(devices: list) -> None:
    """Hàm xử lý cập nhật chỉ số: Thu thập, validate dữ liệu đầu vào và ghi đè chỉ số."""
    print("\n--- CẬP NHẬT CHỈ SỐ ĐIỆN TIÊU HAO ---")
    device_id = input("Nhập mã thiết bị cần cập nhật: ").strip()

    target_device = None
    for dev in devices:
        if dev['id'] == device_id:
            target_device = dev
            break

    if not target_device:
        print(f"[ERR-E01]: Không tìm thấy mã thiết bị '{device_id}' trong hệ thống. Hủy thao tác!")
        return

    while True:
        try:
            old_idx = int(input(f"Nhập chỉ số cũ hiện tại (Gốc: {target_device['old_index']}): "))
            new_idx = int(input("Nhập chỉ số mới thu thập: "))

            if old_idx < 0 or new_idx < 0:
                print("Lỗi: Các chỉ số điện phải lớn hơn hoặc bằng 0. Vui lòng nhập lại!")
                continue

            if new_idx < old_idx:
                print(f"[ERR-E02]: Chỉ số mới ({new_idx}) không được nhỏ hơn chỉ số cũ ({old_idx}). Vui lòng nhập lại!")
                continue

            target_device['old_index'] = old_idx
            target_device['new_index'] = new_idx
            print(f"🎉 Cập nhật thành công số liệu cho thiết bị {device_id}!")
            break
        except ValueError:
            print("Lỗi hệ thống: Chỉ số nhập vào phải là ký tự số nguyên hợp lệ. Vui lòng thử lại!")


def activate_overload_warning(devices: list) -> None:
    """Hàm xử lý kích hoạt cảnh báo: Kiểm tra lượng điện tiêu thụ và kích hoạt Overload."""
    print("\n--- KÍCH HOẠT TRẠNG THÁI CẢNH BÁO QUÁ TẢI ---")
    device_id = input("Nhập mã thiết bị cần duyệt cảnh báo: ").strip()

    target_device = None
    for dev in devices:
        if dev['id'] == device_id:
            target_device = dev
            break

    if not target_device:
        print(f"[ERR-E01]: Không tìm thấy mã thiết bị '{device_id}' trong hệ thống.")
        return

    if target_device['status'] == 'Overload':
        print(f"[ERR-E04]: Thiết bị '{device_id}' đã ở trạng thái Overload từ trước!")
        return

    consumption = target_device['new_index'] - target_device['old_index']
    if consumption > 5000:
        target_device['status'] = 'Overload'
        logger.warning(f"CẢNH BÁO: Thiết bị {device_id} tại {target_device['location']} tiêu thụ vượt ngưỡng ({consumption} kWh) -> Chuyển trạng thái Overload!")
    else:
        print(f"Thiết bị {device_id} tiêu thụ {consumption} kWh (Dưới ngưỡng 5000 kWh). Giữ nguyên trạng thái Normal.")


def calculate_energy_financials(devices: list) -> tuple:
    """
    Hàm xử lý tính toán tài chính: Chỉ tính toán logic dữ liệu.
    @return Tuple: (total_consumption, discount_percentage, final_cost)
    """
    total_consumption = 0
    base_price = 3000  

    for dev in devices:
        consumption = dev['new_index'] - dev['old_index']
        if consumption > 0:
            total_consumption += consumption
    if total_consumption >= 50000:
        discount_percentage = 3
    else:
        discount_percentage = 0

    raw_cost = total_consumption * base_price
    final_cost = raw_cost * (1 - discount_percentage / 100)

    return total_consumption, discount_percentage, final_cost


def main():
    devices = [
        {'id': 'M01', 'location': 'Mechanical Shop A', 'old_index': 1200, 'new_index': 4500, 'status': 'Normal'},
        {'id': 'M02', 'location': 'Assembly Line B', 'old_index': 2300, 'new_index': 8500, 'status': 'Overload'}
    ]

    while True:
        print("\n" + "="*15 + " SMART ENERGY MONITOR MENU " + "="*15)
        print("1. Xem danh sách thiết bị giám sát hiện có")
        print("2. Cập nhật chỉ số điện tiêu thụ (Check-in số liệu)")
        print("3. Kích hoạt trạng thái cảnh báo quá tải")
        print("4. Tính tổng lượng điện & Chi phí năng lượng nhà máy")
        print("5. Thoát chương trình")
        print("=" * 57)

        try:
            choice = int(input("Nhập lựa chọn của bạn (1-5): "))
            
            if choice == 1:
                show_devices(devices)
            elif choice == 2:
                update_indices(devices)
            elif choice == choice == 3:
                activate_overload_warning(devices)
            elif choice == 4:
                total_con, discount, final_price = calculate_energy_financials(devices)
                print("\n" + "*"*45)
                print(f" TỔNG KẾT NĂNG LƯỢNG & TÀI CHÍNH TOÀN NHÀ MÁY ")
                print("*"*45)
                print(f" - Tổng điện năng tiêu thụ : {total_con:,} kWh")
                print(f" - Mức chiết khấu áp dụng : {discount}%")
                print(f" - Tổng chi phí tiền điện   : {final_price:,.1f} VND")
                print("*"*45)
            elif choice == 5:
                print("\nCảm ơn bạn đã sử dụng Hệ thống Giám sát Năng lượng Thông minh. Tạm biệt!")
                break
            else:
                print("Lựa chọn không hợp lệ! Vui lòng nhập số trong khoảng từ 1 đến 5.")
        except ValueError:
            print("Lỗi hệ thống: Dữ liệu nhập vào Menu phải là số nguyên!")


if __name__ == "__main__":
    main()
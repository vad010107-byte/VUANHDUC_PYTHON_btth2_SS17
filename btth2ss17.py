import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]


def parse_product(product):

    try:
        parts = product.split("-")

        if len(parts) != 4:
            print(f"Bỏ qua sản phẩm {parts[0]} do sai cấu trúc dữ liệu")
            return None

        product_id = parts[0]
        name = parts[1]
        price = parts[2]
        rating = parts[3]

        if not price.isdigit():
            print(f"Bỏ qua sản phẩm {product_id} do giá tiền không hợp lệ")
            return None

        return {
            "id": product_id,
            "name": name,
            "price": int(price),
            "rating": float(rating)
        }

    except (IndexError, ValueError):
        print("Dữ liệu sản phẩm không hợp lệ")
        return None


def display_labels(products):

    print("\n--- DANH SÁCH TEM NHÃN ---")

    template = (
        "Mã: {id:<10} | "
        "Tên: {name:<22} | "
        "Giá: {price} VND | "
        "Rating: {rating}*"
    )

    for product in products:

        data = parse_product(product)

        if data:

            data["price"] = f"{data['price']:,}"

            print(template.format_map(data))


def sort_products(products):

    def sort_key(product):

        data = parse_product(product)

        if data:
            return (-data["rating"], data["price"])

        return (0, 0)

    products.sort(key=sort_key)

    print("\n--- SẮP XẾP SẢN PHẨM ---")
    print("Đã sắp xếp thành công! Cập nhật danh sách:")

    for index, product in enumerate(products, start=1):
        print(f"{index}. {product}")


def calculate_total(products):

    price_list = []

    for product in products:

        data = parse_product(product)

        if data:
            price_list.append(data["price"])

    total = functools.reduce(lambda acc, value: acc + value, price_list, 0)

    return total


def main():

    while True:

        print("\n============= E-COMMERCE ANALYTICS =============")
        print("1. Hiển thị tem nhãn sản phẩm")
        print("2. Sắp xếp sản phẩm thông minh")
        print("3. Tính tổng giá trị kho hàng")
        print("4. Đóng hệ thống")
        print("================================================")

        choice = input("Chọn chức năng (1-4): ")

        if choice == "1":

            display_labels(product_list)

        elif choice == "2":

            sort_products(product_list)

        elif choice == "3":

            print("\n--- TỔNG GIÁ TRỊ KHO ---")

            total = calculate_total(product_list)

            print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

        elif choice == "4":

            print("Đóng hệ thống thành công!")
            break

        else:

            print("Lựa chọn không hợp lệ!")


main()
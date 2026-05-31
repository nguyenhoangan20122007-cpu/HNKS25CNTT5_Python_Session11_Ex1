'''
- Tuple product_info ban đầu có 4 phần tử
- Phần tử "SP001" đang nằm ở index 0
-- product_code = product_info[1] đang sai do sai vị trí index
- Phần tử "Áo polo nam" đang nằm ở index 1
- product_name = product_info[2] đang sai do sai vị trí index
- product_length = product_info.length() sai do k tồn tại phương thức tên lenth()
- Muốn đếm số phần tử trong tuple, cần dùng hàm len()   
- product_info[3] = 279000 sai do k thể sửa trực tiếp 1 tuple dc
- Muốn cập nhật giá bán từ 299000 thành 279000, cần tạo 1 tuple mới
'''
# Thông tin sản phẩm ban đầu
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# Lấy mã sản phẩm
product_code = product_info[0]

# Lấy tên sản phẩm
product_name = product_info[1]

# Đếm số lượng thông tin sản phẩm
product_length = len(product_info)

# kích cỡ: 
product_size = product_info[2]

product_info = (product_code, product_name, product_size, 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)
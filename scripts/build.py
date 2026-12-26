"""Sinh website tĩnh Magiwan (magiwan.com) vào thư mục public/.

Mã dựng trang nằm trong scripts/steps/, chạy lần lượt theo số thứ tự trong CÙNG một không gian tên:
biến, hàm khai báo ở bước trước dùng được ở bước sau. Thêm bước mới: tạo file NN_ten.py trong scripts/steps/.
Sau khi dựng, chạy scripts/check.py để kiểm tra link, SEO, dung lượng.
"""
import glob, os, time
_ns = {'__name__': '__build__', '__file__': os.path.abspath(__file__)}
for _step in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'steps', '[0-9]*.py'))):
    _t0 = time.time()
    exec(compile(open(_step, encoding='utf-8').read(), _step, 'exec'), _ns)
    print(f'-- {os.path.basename(_step)} {time.time() - _t0:.1f}s', flush=True)

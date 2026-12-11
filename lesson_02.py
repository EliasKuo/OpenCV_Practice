
from pathlib import Path
import cv2

image_path = Path(__file__).parent / "images" / "test3.jpg"

image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")
else:
    # 轉換成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 二值化
    ret, binary = cv2.threshold(
        gray,
        127,
        255,
        cv2.THRESH_BINARY
    )

    # 顯示圖片
    cv2.imshow("Gray", gray)
    cv2.imshow("Binary", binary)

    print("使用的門檻值：", ret)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

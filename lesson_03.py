
from pathlib import Path
import cv2

image_path = Path(__file__).parent / "images" / "test3.jpg"

image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")

else:
    # 轉換成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 固定門檻值
    ret1, binary1 = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # Otsu 自動二值化
    ret2, binary2 = cv2.threshold(
        gray, 0, 255,
        cv2.THRESH_BINARY + cv2.THRESH_OTSU
    )

    # 顯示結果
    cv2.imshow("Gray", gray)
    cv2.imshow("Fixed Threshold", binary1)
    cv2.imshow("Otsu Threshold", binary2)

    print("固定門檻值：", ret1)
    print("Otsu 自動門檻值：", ret2)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

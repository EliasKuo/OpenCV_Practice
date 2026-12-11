
from pathlib import Path
import cv2
import numpy as np

image_path = Path(__file__).parent / "images" / "test3.jpg"

image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")

else:
    # 轉換成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 二值化
    ret, binary = cv2.threshold(
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # 建立 3x3 的核心矩陣
    kernel = np.ones((3, 3), np.uint8)

    # 侵蝕
    erosion = cv2.erode(binary, kernel, iterations=1)

    # 膨脹
    dilation = cv2.dilate(binary, kernel, iterations=1)

    # 開運算
    opening = cv2.morphologyEx(
        binary, cv2.MORPH_OPEN, kernel
    )

    # 閉運算
    closing = cv2.morphologyEx(
        binary, cv2.MORPH_CLOSE, kernel
    )

    # 顯示結果
    cv2.imshow("Original Binary", binary)
    cv2.imshow("Erosion", erosion)
    cv2.imshow("Dilation", dilation)
    cv2.imshow("Opening", opening)
    cv2.imshow("Closing", closing)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

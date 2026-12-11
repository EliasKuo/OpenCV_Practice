
from pathlib import Path
import cv2
import numpy as np

# 1. 讀取兩張圖片
folder = Path(__file__).parent / "images"

reference = cv2.imread(str(folder / "reference.jpg"))
test = cv2.imread(str(folder / "test.jpg"))

if reference is None or test is None:
    print("圖片讀取失敗")

elif reference.shape != test.shape:
    print("兩張圖片尺寸不同，無法直接比較")

else:
    # 2. 轉換灰階
    reference_gray = cv2.cvtColor(
        reference, cv2.COLOR_BGR2GRAY
    )

    test_gray = cv2.cvtColor(
        test, cv2.COLOR_BGR2GRAY
    )

    # 3. 比較兩張圖片
    diff = cv2.absdiff(
        reference_gray, test_gray
    )

    # 4. 二值化，找出差異區域
    _, binary = cv2.threshold(
        diff, 30, 255, cv2.THRESH_BINARY
    )

    # 5. 顯示結果
    cv2.imshow("Reference", reference)
    cv2.imshow("Test", test)
    cv2.imshow("Difference", diff)
    cv2.imshow("Binary Difference", binary)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

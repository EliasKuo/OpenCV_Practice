from pathlib import Path
import cv2
import numpy as np

image_path = Path(__file__).parent / "images" / "test3.jpg"
image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")
else:
    # BGR 轉換成 HSV
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

    # 設定紅色範圍（紅色在 HSV 中需要分成兩段）
    lower_red1 = np.array([0, 100, 100])
    upper_red1 = np.array([10, 255, 255])

    lower_red2 = np.array([160, 100, 100])
    upper_red2 = np.array([179, 255, 255])

    # 建立紅色遮罩
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

    mask = cv2.bitwise_or(mask1, mask2)

    # 顯示辨識結果
    result = cv2.bitwise_and(image, image, mask=mask)

    cv2.imshow("Original", image)
    cv2.imshow("Red Mask", mask)
    cv2.imshow("Red Detection", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
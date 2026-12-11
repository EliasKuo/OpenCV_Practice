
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
        gray, 127, 255, cv2.THRESH_BINARY
    )

    # 尋找輪廓
    contours, hierarchy = cv2.findContours(
        binary,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # 複製圖片，避免修改原始圖片
    result = image.copy()

    # 畫出所有輪廓
    cv2.drawContours(
        result,
        contours,
        -1,
        (0, 255, 0),
        2
    )
    # # 計算物體面積
    # for contour in contours:
    #     area = cv2.contourArea(contour)
    #     print("物體面積：", area)

    # 顯示輪廓數量
    print("找到的輪廓數量：", len(contours))

    # 顯示結果
    cv2.imshow("Binary", binary)
    cv2.imshow("Contours", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()


from pathlib import Path
import cv2

image_path = Path(__file__).parent / "images" / "test3.jpg"

image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")

else:
    # 灰階轉換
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

    result = image.copy()

    # 逐一處理每個輪廓
    for contour in contours:

        # 取得外接矩形
        x, y, w, h = cv2.boundingRect(contour)

        # 畫出矩形
        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # 印出位置與尺寸
        print("位置：", x, y)
        print("寬度：", w)
        print("高度：", h)
        print("----------------")

    cv2.imshow("Bounding Rect", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

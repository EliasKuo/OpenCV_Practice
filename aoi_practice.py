
from pathlib import Path
import cv2

# 1. 讀取圖片
image_path = Path(__file__).parent / "images" / "test3.jpg"
image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")

else:
    # 2. 轉換灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 3. 降低雜訊
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # 4. Canny 邊緣偵測
    edges = cv2.Canny(blurred, 50, 150)

    # 5. 尋找輪廓
    contours, hierarchy = cv2.findContours(
        edges,
        cv2.RETR_EXTERNAL,
        cv2.CHAIN_APPROX_SIMPLE
    )

    # 6. 複製原圖，準備繪製結果
    result = image.copy()

    # 7. 逐一檢查輪廓
    for contour in contours:

        # 計算輪廓面積
        area = cv2.contourArea(contour)

        # 排除太小的輪廓
        if area < 50:
            continue

        # 取得外接矩形
        x, y, w, h = cv2.boundingRect(contour)

        # 判斷產品尺寸是否符合規格
        if 200 <= w <= 300 and 100 <= h <= 200:
            status = "OK"
            color = (0, 255, 0)
        else:
            status = "NG"
            color = (0, 0, 255)

        # 繪製矩形
        cv2.rectangle(
            result,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # 顯示尺寸
        print("面積：", area)
        print("位置：", x, y)
        print("寬度：", w)
        print("高度：", h)
        print("----------------")

    # 8. 顯示結果
    cv2.imshow("Original", image)
    cv2.imshow("Edges", edges)
    cv2.imshow("AOI Result", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

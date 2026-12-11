import os
import cv2
import matplotlib.pyplot as plt
import numpy as np

# =====================================
# 1. 讀取圖片
# =====================================

# img = cv2.imread("images/OK.png")
img = cv2.imread("images/NG_deform.png")

if img is None:
    print("圖片讀取失敗！請檢查圖片路徑。")
    exit()

print("圖片讀取成功！")


# =====================================
# 2. 圖片基本資訊
# =====================================

height, width, channels = img.shape

print("\n===== 圖片資訊 =====")
print("圖片寬度：", width)
print("圖片高度：", height)
print("圖片通道：", channels)


# =====================================
# 3. BGR 轉換成 HSV
# =====================================

hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)


# =====================================
# 4. HSV 紅色範圍設定
# =====================================

lower_red1 = (0, 100, 50)
upper_red1 = (10, 255, 255)

lower_red2 = (170, 100, 50)
upper_red2 = (180, 255, 255)


# =====================================
# 5. 建立紅色遮罩
# =====================================

mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
mask2 = cv2.inRange(hsv, lower_red2, upper_red2)

mask = cv2.bitwise_or(mask1, mask2)


# =====================================
# 6. 尋找物體輪廓
# =====================================

contours, hierarchy = cv2.findContours(
    mask,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

print("\n===== 輪廓檢測 =====")
print("找到的輪廓數量：", len(contours))


# =====================================
# 7. 找出最大輪廓並計算參數
# =====================================

# 專門用來繪圖的圖片
result_img = img.copy()

if len(contours) > 0:

    largest_contour = max(contours, key=cv2.contourArea)

    # ---------------------------------
    # 計算輪廓面積
    # ---------------------------------

    area = cv2.contourArea(largest_contour)

    # ---------------------------------
    # 計算 Solidity 實心度
    # ---------------------------------

    hull = cv2.convexHull(largest_contour)
    hull_area = cv2.contourArea(hull)

    if hull_area > 0:
        solidity = area / hull_area
    else:
        solidity = 0

    print("凸包面積：", round(hull_area, 2))
    print("Solidity：", round(solidity, 4))

    # ---------------------------------
    # 計算輪廓周長
    # ---------------------------------

    perimeter = cv2.arcLength(largest_contour, True)

    # ---------------------------------
    # 計算 Circularity 圓形度
    # ---------------------------------

    if perimeter > 0:
        circularity = (4 * np.pi * area) / (perimeter ** 2)
    else:
        circularity = 0

    # ---------------------------------
    # 計算外接矩形
    # ---------------------------------

    x, y, w, h = cv2.boundingRect(largest_contour)

    # 計算長寬比
    aspect_ratio = w / h if h > 0 else 0

    # ---------------------------------
    # 計算 Moments 影像矩
    # ---------------------------------

    M = cv2.moments(largest_contour)

    if M["m00"] != 0:
        cx = int(M["m10"] / M["m00"])
        cy = int(M["m01"] / M["m00"])
    else:
        cx, cy = 0, 0

    # ---------------------------------
    # 計算位置偏移
    # ---------------------------------

    # 暫時假設正常產品中心是 (512, 512)
    offset_x = cx - 512
    offset_y = cy - 512

    # ---------------------------------
    # 設定各項檢測條件
    # ---------------------------------

    circularity_result = "OK" if circularity >= 0.75 else "NG"
    solidity_result = "OK" if solidity >= 0.98 else "NG"

    if abs(offset_x) <= 10 and abs(offset_y) <= 10:
        position_result = "OK"
    else:
        position_result = "NG"

    # ---------------------------------
    # 綜合 OK / NG 判斷
    # ---------------------------------

    if (circularity_result == "OK"
            and solidity_result == "OK"
            and position_result == "OK"):

        status = "OK"
    else:
        status = "NG"

    # ---------------------------------
    # 輸出位置偏移
    # ---------------------------------

    print("\n===== 位置偏移 =====")
    print("X 軸偏移：", offset_x)
    print("Y 軸偏移：", offset_y)

    # ---------------------------------
    # 輸出綜合檢測
    # ---------------------------------

    print("\n===== 綜合檢測 =====")
    print("圓形度：", circularity_result)
    print("實心度：", solidity_result)
    print("位置：", position_result)

    print("\n最終檢測結果：", status)

    # ---------------------------------
    # 輸出檢測數據
    # ---------------------------------

    print("\n===== 產品檢測數據 =====")

    print("產品面積：", area)
    print("輪廓周長：", perimeter)
    print("圓形度：", round(circularity, 4))
    print("實心度：", round(solidity, 4))
    print("長寬比：", round(aspect_ratio, 4))

    print("X 座標：", x)
    print("Y 座標：", y)
    print("產品寬度：", w)
    print("產品高度：", h)

    print("\n===== Moments 中心點 =====")
    print("輪廓中心 X：", cx)
    print("輪廓中心 Y：", cy)

    # ---------------------------------
    # 畫出綠色外接矩形
    # ---------------------------------

    cv2.rectangle(
        result_img,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        3
    )

    # ---------------------------------
    # 畫出中心點
    # ---------------------------------

    cv2.circle(
        result_img,
        (cx, cy),
        7,
        (255, 0, 0),
        -1
    )

    # ---------------------------------
    # 顯示檢測結果
    # ---------------------------------

    status_color = (0, 255, 0) if status == "OK" else (0, 0, 255)

    cv2.putText(
        result_img,
        f"{status} Circularity: {circularity:.3f}",
        (x, max(y - 15, 25)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        status_color,
        2
    )

    # 顯示中心點座標
    cv2.putText(
        result_img,
        f"Center: ({cx}, {cy})",
        (x, min(y + h + 30, height - 10)),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (255, 0, 0),
        2
    )

else:
    print("沒有找到紅色物體！")


# =====================================
# 8. 顯示檢測結果
# =====================================

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result_rgb = cv2.cvtColor(result_img, cv2.COLOR_BGR2RGB)

plt.figure(figsize=(15, 5))

plt.subplot(1, 3, 1)
plt.imshow(img_rgb)
plt.title("Original Image")
plt.axis("off")

plt.subplot(1, 3, 2)
plt.imshow(mask, cmap="gray")
plt.title("Red Mask")
plt.axis("off")

plt.subplot(1, 3, 3)
plt.imshow(result_rgb)
plt.title("Product Detection")
plt.axis("off")

plt.tight_layout()
plt.show()

image_folder = "images"

files = [
    file for file in os.listdir(image_folder)
    if file.lower().endswith(".png")
]

print("\n===== 資料夾檔案 =====")

for file in files:
    image_path = os.path.join(image_folder, file)

    img = cv2.imread(image_path)

    print(f"目前讀取：{file}")
    print(f"圖片尺寸：{img.shape}")
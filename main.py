
import cv2
import matplotlib.pyplot as plt


# =====================================
# 1. 讀取圖片
# =====================================

img = cv2.imread("OpenCV_Practice/images/OK.png")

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
# 7. 找出最大輪廓並計算位置
# =====================================

result = img.copy()

if len(contours) > 0:

    largest_contour = max(contours, key=cv2.contourArea)

    # 計算輪廓面積
    area = cv2.contourArea(largest_contour)

    # 計算外接矩形
    x, y, w, h = cv2.boundingRect(largest_contour)

    print("產品面積：", area)
    print("X 座標：", x)
    print("Y 座標：", y)
    print("產品寬度：", w)
    print("產品高度：", h)

    # 畫出綠色矩形
    cv2.rectangle(
        result,
        (x, y),
        (x + w, y + h),
        (0, 255, 0),
        3
    )

else:
    print("沒有找到紅色物體！")


# =====================================
# 8. 顯示檢測結果
# =====================================

img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
result_rgb = cv2.cvtColor(result, cv2.COLOR_BGR2RGB)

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

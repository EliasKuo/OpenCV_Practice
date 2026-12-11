import cv2

# 讀取圖片
image = cv2.imread("images/test.jpg")

# 確認圖片是否成功讀取
if image is None:
    print("圖片讀取失敗")
else:
    # 顯示原始圖片
    cv2.imshow("Original", image)

    # 轉換成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 顯示灰階圖片
    cv2.imshow("Gray", gray)

    # 等待按鍵
    cv2.waitKey(0)

    # 關閉視窗
    cv2.destroyAllWindows()
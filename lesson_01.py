
from pathlib import Path
import cv2

# 取得圖片路徑
image_path = Path(__file__).parent / "images" / "test3.jpg"

# 讀取圖片
image = cv2.imread(str(image_path))

# 確認圖片是否成功讀取
if image is None:
    print("圖片讀取失敗，請檢查圖片路徑")
else:
    # 顯示原始圖片
    cv2.imshow("Original", image)

    # 將彩色圖片轉換成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 顯示灰階圖片
    cv2.imshow("Gray", gray)

    # 顯示圖片尺寸
    print("原始圖片尺寸：", image.shape)
    print("灰階圖片尺寸：", gray.shape)

    # 等待按鍵後關閉視窗
    cv2.waitKey(0)
    cv2.destroyAllWindows()

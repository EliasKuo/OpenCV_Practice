from pathlib import Path
import cv2

image_path = Path(__file__).parent / "images" / "test3.jpg"
image = cv2.imread(str(image_path))

if image is None:
    print("圖片讀取失敗")
else:
    # 轉成灰階
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    # 降低雜訊
    blurred = cv2.GaussianBlur(gray, (5, 5), 0)

    # Canny 邊緣檢測
    edges = cv2.Canny(blurred, 50, 150)

    # cv2.imshow("Original", image)
    # cv2.imshow("Gray", gray)
    # cv2.imshow("Edges", edges)

    blur1 = cv2.GaussianBlur(gray, (3, 3), 0)
    blur2 = cv2.GaussianBlur(gray, (5, 5), 0)
    blur3 = cv2.GaussianBlur(gray, (9, 9), 0)

    edges1 = cv2.Canny(blur2, 30, 80)
    edges2 = cv2.Canny(blur2, 50, 150)
    edges3 = cv2.Canny(blur2, 100, 200)

    cv2.imshow("Blur 3x3", blur1)
    cv2.imshow("Blur 5x5", blur2)
    cv2.imshow("Blur 9x9", blur3)

    cv2.imshow("Canny 30-80", edges1)
    cv2.imshow("Canny 50-150", edges2)
    cv2.imshow("Canny 100-200", edges3)


    cv2.waitKey(0)
    cv2.destroyAllWindows()
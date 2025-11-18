import cv2
import numpy as np

object_points = np.array([
    [17.45877,-4.22194,0.4],
    [17.85,-9.45271,0.4],
    [24.33395,-3.95052,0.73188],
    [18.91038,-10.8,0.8],
    [9.535,-6.06409,0.0],
    [9.535,-8.93591,0.0],
    [14.17481,-10.0,0.47836]
], dtype=np.float32)

image_points = np.array([
    [466,320],
    [686,316],
    [503,278],
    [754,293],
    [463,416],
    [651,420],
    [265,345]
], dtype=np.float32)

# image = cv2.imread("img1.png")
# fortress_points = []
# def mouse_callback(event, x, y, flags, param):
#     if event == cv2.EVENT_LBUTTONDOWN:
#         fortress_points.append([x, y])
#         cv2.circle(image, (x, y), 5, (0, 0, 255), -1)
#         cv2.imshow("Points", image)
#
# cv2.namedWindow("Points", cv2.WINDOW_NORMAL)
# cv2.setMouseCallback("Points", mouse_callback)
# cv2.imshow("Points", image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()
# image_points = np.array(image_points, dtype=np.float32)
# print(fortress_points)

camera_matrix = np.array([
    [4479.131275040303, 0, 1973.930688628363],
    [0, 4462.034355490826, 1641.077482676097],
    [0, 0, 1]
], dtype=np.float32)

dist_coeffs = np.zeros((4, 1))

_, rvec, tvec = cv2.solvePnP(object_points, image_points, camera_matrix, dist_coeffs)

print("旋转向量:\n", rvec)
print("平移向量:\n", tvec)

r_matrix, _ = cv2.Rodrigues(rvec)
print("旋转矩阵:\n", r_matrix)
rt_matrix = np.hstack((r_matrix, tvec))
matrix_44 = np.vstack((rt_matrix, [0, 0, 0, 1]))
print("4x4变换矩阵:\n", matrix_44)

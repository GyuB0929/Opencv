import cv2 as cv
import sys

img = cv.imread('soccer.jpg') #영상 읽기

if img is None:
    sys.exit('파일을 찾을 수 없습니다.')

cv.imshow('Image display', img) #윈도우에 영상 표시

cv.waitKey(0) #입력키를 기다리는 함수
cv.destroyAllWindows() #열린창을 모두 닫기기
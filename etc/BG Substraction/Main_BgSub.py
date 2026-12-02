"""Experiment: compare the MOG and MOG2 background subtractors on two still images.

BG.jpg is the empty scene and FG.jpg the same scene with a person. Each
subtractor learns the background from BG and then gives the foreground mask of
FG. Run it from this folder: `python Main_BgSub.py`, any key closes the windows.
"""

import cv2 as cv

# backSub_KNN = cv.createBackgroundSubtractorKNN(dist2Threshold = 4.0, detectShadows = False)
backSub_MOG2 = cv.createBackgroundSubtractorMOG2(history = 200, detectShadows = False, varThreshold=300)
backSub_MOG = cv.bgsegm.createBackgroundSubtractorMOG(history=200, nmixtures=3, backgroundRatio=.95, noiseSigma=10)

bg = cv.imread ('BG.jpg')
fg = cv.imread ('FG.jpg')

fgMask_MOG = backSub_MOG.apply(bg)
fgMask_MOG = backSub_MOG.apply(fg)

fgMask_MOG2 = backSub_MOG2.apply(bg)
fgMask_MOG2 = backSub_MOG2.apply(fg)

# fgMask_KNN = backSub_KNN.apply(bg)
# fgMask_KNN = backSub_KNN.apply(fg)

cv.imshow('FG Mask MOG', fgMask_MOG)
cv.imshow('FG Mask MOG2', fgMask_MOG2)
# cv.imshow('FG Mask KNN', fgMask_KNN)

cv.waitKey(0)
cv.destroyAllWindows()

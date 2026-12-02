"""Application-wide settings: UI look, frame sizes and camera sources."""

# UI
STANDARD_FONT = ("Calibri", 18)
FRAME_SCALE = .3
FRAME_WIDTH, FRAME_HEIGHT = (640, 480)   # every camera frame is resized to this before processing
FRAME_SIZE = (FRAME_WIDTH, FRAME_HEIGHT)
BLACK = '#2B2B2B'
VIOLET_DARK = '#474554'
VIOLET_LIGHT = '#ACA9BB'
GREEN_DARK = '#26473D'
GREEN_LIGHT = '#55786C'
BG_SUB_FRAME_SIZE = (200, 200)           # size of the foreground-mask preview
DESIGN_SCREEN_SIZE = (1920, 1080)        # screen the layout was designed for; on a smaller screen the whole UI is scaled down (UI/app.py)

# Camera sources: channel 1 = PC webcam, channel 2 = phone with DroidCam
# (the app was first used with a 4-channel CCTV recorder, see utils/cam_functions.py)
PC_CAMERA_INDEX = 0                               # OpenCV index of the PC webcam
PHONE_URL = "http://10.69.185.54:4747/video"      # IP and port shown in the DroidCam app
CHANNEL_NAMES = {1: 'PC camera', 2: 'Phone camera'}  # shown next to the channel number

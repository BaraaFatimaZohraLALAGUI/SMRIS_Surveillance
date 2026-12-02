"""Camera input and video recording helpers."""

import cv2
import os
from utils.constants import PC_CAMERA_INDEX, PHONE_URL

# Get input capture info
def get_vcap_info(vcap):
    """Return (width, height, fps) of an opened `cv2.VideoCapture`."""
    vcap_width     = int(vcap.get(cv2.CAP_PROP_FRAME_WIDTH))   # float `width`
    vcap_height    = int(vcap.get(cv2.CAP_PROP_FRAME_HEIGHT))  # float `height`
    vcap_fps       = int(vcap.get(cv2.CAP_PROP_FPS))
    return vcap_width, vcap_height, vcap_fps


def setup_output_stream(frame_size, timestamp, recording_path):
    """Create an MP4 writer for a new recording.

    Args:
        frame_size: (width, height) of the frames that will be written.
        timestamp: string used in the file name (`rec_<timestamp>.mp4`).
        recording_path: folder of the recordings, created if needed.

    Returns:
        (writer, path of the video file)
    """
    w, h = frame_size
    try:
        if not os.path.exists(recording_path):
            os.makedirs(recording_path)
    except OSError:
        print('Could not create directory')

    output_vid_path = os.path.join(recording_path, f'rec_{timestamp}.mp4')
    out_cap = cv2.VideoWriter(output_vid_path, cv2.VideoWriter_fourcc(*'mp4v'), 30, (w, h))

    return out_cap, output_vid_path

def get_vcap (ip, channel):
    """Open the video source of `channel` (1-4).

    Channel 1 is the PC webcam and channel 2 the phone (DroidCam), see
    utils/constants.py. Channels 3-4 have no source, so the live view shows
    'Empty frame'. `ip` was the address of the CCTV recorder; it is only used
    by the CCTV version below.
    """
    if channel == 1:
        return cv2.VideoCapture(PC_CAMERA_INDEX, cv2.CAP_DSHOW)  # DirectShow opens Windows webcams much faster
    if channel == 2:
        # 3 s timeouts: if the phone is unreachable, the UI freezes 3 s instead of 30 s (the FFmpeg default)
        return cv2.VideoCapture(PHONE_URL, cv2.CAP_FFMPEG, [cv2.CAP_PROP_OPEN_TIMEOUT_MSEC, 3000, cv2.CAP_PROP_READ_TIMEOUT_MSEC, 3000])
    return cv2.VideoCapture()  # not opened: no camera for this channel


# CCTV (original setup, replaced by the local cameras): channels 1-4 of the recorder over RTSP
# def get_vcap (ip, channel):
#     RTSP_PORT = "554"
#     USER = "admin"
#     PASS = "<password>"
#     RTSP_LINK = "rtsp://"+USER+":"+PASS+"@"+ip+":"+RTSP_PORT+"/cam/realmonitor?channel="+str (channel)+"&subtype=0"
#     os.environ["OPENCV_FFMPEG_CAPTURE_OPTIONS"] = "rtsp_transport;udp"
#
#     return cv2.VideoCapture(RTSP_LINK, cv2.CAP_FFMPEG)

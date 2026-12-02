# SMRIS AI Surveillance

A desktop application for AI-assisted video surveillance. It shows a live
camera, detects people with YOLO, **records video only while a person is
visible**, and indexes the recordings in MongoDB so they can be reviewed later.

It was first built for a 4-channel CCTV system (RTSP). It now runs on a PC
webcam and a phone camera (DroidCam). The CCTV code is kept, commented out, in
[utils/cam_functions.py](utils/cam_functions.py).

## Features

**Live Feed tab**
- Live view of one camera, with four buttons to switch between channels 1-4
- Background subtraction preview (foreground mask), with a choice of
  **MoG** (`cv2.bgsegm`) or **MoG2** and live tuning of their parameters
  (history, number of Gaussians, background ratio, MoG2 threshold, shadow detection)
- Person detection with a choice of YOLO model (YOLOv9-tiny, YOLOv10 n/s/m/b/l/x),
  an adjustable confidence threshold and a box color picker
- Event-based recording: when detection is on, a new MP4 file is started on
  the first frame with a person and closed on the first frame without one.
  The file is then added to the database
- Choice of the folder where the recordings are saved

**Playback tab**
- Table of the 20 latest recordings (path, number of frames, timestamp)
- Play a recording inside the app, or delete it (from the table, the database and the disk)

## How it works

```mermaid
flowchart LR
    CAM[camera<br/>RTSP / webcam / DroidCam] --> R[resize 640x480]
    R --> BG[background subtraction<br/>MoG / MoG2] --> PREV[mask preview]
    R --> DET{detection<br/>enabled?}
    DET -- yes --> Y[YOLO<br/>persons only]
    Y -- person --> W[write frame to<br/>rec_timestamp.mp4]
    Y -- no person --> C[close file +<br/>insert record in MongoDB]
    R --> VIEW[live view]
```

The live loop is `TabView.open_camera` ([UI/tab_view.py](UI/tab_view.py)): it
processes one frame and schedules itself again 30 ms later with Tk's `after`,
so the UI stays responsive without threads.

## Project structure

```
main.py                 entry point
UI/
  app.py                main window (logo + tabs)
  tab_view.py           the Live Feed and Playback tabs: all widgets and the live loop
  SpinBox.py            integer spinbox widget for CustomTkinter
  gfx/                  logo and channel button icons
utils/
  constants.py          UI constants, frame size, camera settings
  cam_functions.py      opening the cameras (CCTV code commented out), creating the video writer
  yolo_api.py           YOLO model loading and person detection
  utils.py              BGR <-> hex color conversion
db/
  db_config.py          MongoDB connection
  db_manager.py         insert / query / delete recording records
etc/BG Substraction/    experiment comparing MoG and MoG2 on two still images
captures_out/           example recordings
models/                 YOLO weights (not in git; downloaded automatically on first use)
```

## Installation

Python 3.10 to 3.12.

```bash
conda create -n smris python=3.11
conda activate smris
pip install -r requirements.txt
```

`cv2.bgsegm` only exists in **opencv-contrib-python**. If you get
`AttributeError: module 'cv2' has no attribute 'bgsegm'`, run
`pip uninstall -y opencv-python opencv-contrib-python` and then
`pip install opencv-contrib-python`.

**MongoDB** stores the index of the recordings. The easiest way to run it is with Docker:

```bash
docker run -d --name smris-mongo -p 27017:27017 mongo:7
```

You can also use a local MongoDB install, or another server with
`MONGO_URI=mongodb://host:27017`. The application still starts without
MongoDB: the Playback table is then empty, and recordings are saved to disk
but not indexed.

The YOLO weights are downloaded automatically into `models/` the first time a
model is selected, which requires an internet connection.

## Choosing the cameras

The cameras are set in [utils/constants.py](utils/constants.py):

| Channel button | Source | Setting |
|---|---|---|
| top-left (1) | PC webcam | `PC_CAMERA_INDEX = 0` |
| top-right (2) | phone running [DroidCam](https://www.dev47apps.com/) | `PHONE_URL = "http://10.69.185.54:4747/video"` |
| bottom row (3, 4) | none ("Empty frame") | |

Open DroidCam on the phone (same Wi-Fi as the PC) and put the IP and port it
shows in `PHONE_URL`. If the phone cannot be reached, the app gives up after
3 seconds and shows "Empty frame".

To go back to the CCTV, use the commented-out `get_vcap` in
`utils/cam_functions.py` instead of the local one, with the recorder's
credentials, and the original button layout commented in `UI/tab_view.py`.

## Running

```powershell
conda activate smris
python main.py
```

The app opens on channel 1 (PC camera). The **top row** of channel buttons
switches between the PC camera (left) and the phone (right). Turn on
**Enable detection** to start event-based recording; recordings go to
`captures_out2/` unless another folder is chosen.

The layout was designed for a 1920x1080 screen. On a smaller screen (or with
Windows display scaling above 100 %), the whole UI is scaled down to fit, and
the live view follows the size of its panel (`fit_to_screen` in `UI/app.py`,
`DESIGN_SCREEN_SIZE` in `utils/constants.py`).

## Known limitations

- The "Recording off / Continuous recording / Only on detection" selector is
  not connected yet: recording always follows the detections.
- The date pickers in the Playback tab open a calendar, but the selected dates
  do not filter the table yet.
- Timestamps are stored as strings (`dd-mm-YYYY_HH-MM-SS_UTC`). As a result,
  the date-range queries in `db_manager.py` (which compare datetimes) do not
  match them, and sorting by timestamp is alphabetical, not chronological.
- YOLO runs in the UI loop, so larger models lower the frame rate of the live view.
- Recordings are written at a fixed 30 fps, whatever the real camera rate is.

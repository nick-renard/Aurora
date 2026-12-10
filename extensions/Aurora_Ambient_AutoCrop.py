from lib.AuroraExtension import AuroraExtension
import time
import datetime
import numpy as np
import pandas as pd
import cv2


class Aurora_Ambient_AutoCrop(AuroraExtension):
    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Andrew MacPherson (@AndrewMohawk)"
        self.Description = "This extension takes the HDMI input and calculates a border (including cropping for black borders) to work out ambient lighting for behind the display."
        self.Name = "Aurora Ambient Lighting ( AutoCrop )"
        self.count = 0
        self.current_frame = False
        self.cropped_frame = False
        self.percent = 3
        self.edgeDarkness = (
            5  # this defines the darkness that makes the edges for autocrop
        )

    def takeScreenShot(self, filepath, autocrop=False):
        return super().takeScreenShot(filepath, self.edgeDarkness)

    def autocrop(self, image, threshold=0):
        """Crops edges <= threshold. Detection runs on a small downscaled copy
        (C-speed, a few hundred px) instead of the full frame -- doing the
        max/reduce passes on the full 720p/1080p frame every frame is what
        tanks the FPS and makes the lights lag behind the picture.
        Returns cropped image (1x1 if nothing is above threshold).
        """
        h, w = image.shape[:2]
        if h < 2 or w < 2:
            return image[:1, :1]

        target_w = 160
        target_h = max(1, int(round(h * target_w / float(w))))
        small = cv2.resize(
            image, (target_w, target_h), interpolation=cv2.INTER_NEAREST
        )
        flat = np.max(small, axis=2)  # per-pixel brightness on the tiny image
        col_mask = np.max(flat, axis=0) > threshold  # per source-column
        row_mask = np.max(flat, axis=1) > threshold  # per source-row
        xs = np.where(col_mask)[0]
        ys = np.where(row_mask)[0]
        if xs.size == 0 or ys.size == 0:
            return image[:1, :1]

        x0 = int(xs[0] * w / target_w)
        x1 = int((xs[-1] + 1) * w / target_w)
        y0 = int(ys[0] * h / target_h)
        y1 = int((ys[-1] + 1) * h / target_h)
        if x1 <= x0 or y1 <= y0:
            return image[:1, :1]
        return image[y0:y1, x0:x1]

    def visualise(self):
        # Capture the video frame
        # stopwatchStartTime = datetime.datetime.now()
        # totalStartTime = stopwatchStartTime
        ret, self.current_frame = self.getFrame()
        self.vid_h, self.vid_w, self.channels = self.current_frame.shape
        # self.log(f"GetFrame: {datetime.datetime.now()-stopwatchStartTime}")

        # stopwatchStartTime = datetime.datetime.now()
        self.autocropped_frame = self.autocrop(self.current_frame, self.edgeDarkness)
        # self.log(f"AutoCropTime: {datetime.datetime.now()-stopwatchStartTime}")

        self.visualiseFrame(self.autocropped_frame)

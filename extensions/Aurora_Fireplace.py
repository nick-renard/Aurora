from lib.AuroraExtension import AuroraExtension
import random
import time


class Aurora_Fireplace(AuroraExtension):
    """A cozy fireplace: dancing red / orange / yellow flames."""

    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Nick Renard (@nick-renard)"
        self.Description = (
            "A cozy fireplace effect: dancing red, orange and yellow flames with "
            "random flicker."
        )
        self.Name = "Aurora Fireplace ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.heat = [random.uniform(0.25, 0.65) for _ in range(max(1, self.pixelsCount))]
        self.frame_delay = 0.02

    def takeScreenShot(self, filepath):
        return True

    @staticmethod
    def _fire_colour(heat):
        if heat < 0.33:
            r, g, b = int(255 * (heat / 0.33)), 20, 0
        elif heat < 0.66:
            r = 255
            g = int(255 * ((heat - 0.33) / 0.33))
            b = 0
        else:
            r = 255
            g = 255
            b = int(255 * ((heat - 0.66) / 0.34) * 0.6)
        clamp = lambda v: 0 if v < 0 else (255 if v > 255 else v)
        return (clamp(r), clamp(g), clamp(b))

    def visualise(self):
        n = self.pixelsCount
        if len(self.heat) != n:
            self.heat = [random.uniform(0.25, 0.65) for _ in range(n)]
        for i in range(n):
            hv = self.heat[i] + random.uniform(-0.07, 0.07)
            if random.random() < 0.02:              # occasional flare
                hv += random.uniform(0.2, 0.45)
            hv = 0.0 if hv < 0.0 else (1.0 if hv > 1.0 else hv)
            self.heat[i] = hv
            self.pixels[i] = self._fire_colour(hv)
        self.getFrame(False)
        self.pixels.show()
        time.sleep(self.frame_delay)

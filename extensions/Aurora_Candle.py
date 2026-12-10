from lib.AuroraExtension import AuroraExtension
import random


class Aurora_Candle(AuroraExtension):
    """A warm candle-light flicker across the strip."""

    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Nick Renard (@nick-renard)"
        self.Description = (
            "A warm candle-light effect: each LED shimmers like a flickering "
            "candle flame."
        )
        self.Name = "Aurora Candle Flicker ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.levels = [0.8 for _ in range(max(1, self.pixelsCount))]

    def takeScreenShot(self, filepath):
        return True

    def visualise(self):
        n = self.pixelsCount
        if len(self.levels) != n:
            self.levels = [0.8] * n
        for i in range(n):
            self.levels[i] += random.uniform(-0.06, 0.06)
            if self.levels[i] > 1.0:
                self.levels[i] = 1.0
            elif self.levels[i] < 0.35:
                self.levels[i] = 0.35
            lvl = self.levels[i]
            self.pixels[i] = (int(255 * lvl), int(120 * lvl), int(30 * lvl))
        self.getFrame(False)
        self.pixels.show()

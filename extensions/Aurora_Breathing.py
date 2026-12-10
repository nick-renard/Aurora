from lib.AuroraExtension import AuroraExtension
import math


class Aurora_Breathing(AuroraExtension):
    """A gentle whole-strip breathing glow."""

    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Nick Renard (@nick-renard)"
        self.Description = (
            "A gentle breathing glow: the whole strip slowly fades a warm colour "
            "up and down."
        )
        self.Name = "Aurora Breathing ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.phase = 0.0
        self.step = 0.03                 # radians per frame
        self.base = (255, 140, 40)       # warm amber (R, G, B)

    def takeScreenShot(self, filepath):
        return True

    def visualise(self):
        level = (math.sin(self.phase) + 1.0) / 2.0  # 0..1
        level = 0.08 + level * 0.92                 # keep a faint floor
        r, g, b = self.base
        colour = (int(r * level), int(g * level), int(b * level))
        for i in range(self.pixelsCount):
            self.pixels[i] = colour
        self.getFrame(False)
        self.pixels.show()
        self.phase = (self.phase + self.step) % (2.0 * math.pi)

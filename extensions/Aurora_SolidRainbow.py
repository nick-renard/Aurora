from lib.AuroraExtension import AuroraExtension
import colorsys
import time


class Aurora_SolidRainbow(AuroraExtension):
    """Whole-strip colour fade.

    Unlike Aurora_Rainbow (which spreads the spectrum *around* the strip so each
    LED shows a slightly different hue), this shows ONE colour on the entire
    strip and smoothly fades that colour through the full spectrum over time.
    """

    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Nick Renard (@nick-renard)"
        self.Description = (
            "Whole-strip colour fade: every LED shows the same colour, slowly "
            "fading through the spectrum together."
        )
        self.Name = "Aurora Solid Rainbow Fade ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.hue = 0.0
        # ~30s for a full spectrum cycle; raise speed for faster, lower for slower.
        self.speed = 0.35          # degrees per frame
        self.frame_delay = 0.02    # seconds
        # Lower brightness draws less current, which keeps the far end of a long
        # 5V strip closer in colour to the start (reduces voltage-drop sag).
        self.pixels.brightness = 0.75

    def takeScreenShot(self, filepath):
        return True

    def visualise(self):
        r, g, b = colorsys.hsv_to_rgb((self.hue % 360.0) / 360.0, 1.0, 1.0)
        colour = (int(r * 255), int(g * 255), int(b * 255))
        for i in range(self.pixelsCount):
            self.pixels[i] = colour
        self.getFrame(False)
        self.pixels.show()
        self.hue = (self.hue + self.speed) % 360.0
        time.sleep(self.frame_delay)

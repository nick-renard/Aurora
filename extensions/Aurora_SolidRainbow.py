from lib.AuroraExtension import AuroraExtension
import colorsys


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
            "Whole-strip colour fade: every LED shows the same colour, fading "
            "smoothly through the spectrum together."
        )
        self.Name = "Aurora Solid Rainbow Fade ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.hue = 0.0      # 0..360 degrees
        self.speed = 0.6    # degrees per frame

    def takeScreenShot(self, filepath):
        # LED-only effect, no screenshot needed
        return True

    def visualise(self):
        r, g, b = colorsys.hsv_to_rgb((self.hue % 360.0) / 360.0, 1.0, 1.0)
        colour = (int(r * 255), int(g * 255), int(b * 255))
        for i in range(self.pixelsCount):
            self.pixels[i] = colour
        self.getFrame(False)  # keep the FPS counter alive
        self.pixels.show()
        self.hue = (self.hue + self.speed) % 360.0

from lib.AuroraExtension import AuroraExtension
import colorsys


class Aurora_ColorWipe(AuroraExtension):
    """A coloured comet that sweeps continuously around the strip."""

    def __init__(self, NeoPixels, HDMI):
        super().__init__(NeoPixels, HDMI)
        self.Author = "Nick Renard (@nick-renard)"
        self.Description = (
            "A bright coloured comet with a fading tail that sweeps continuously "
            "around the LED strip."
        )
        self.Name = "Aurora Color Wipe ( LED Only )"
        self.current_frame = False
        self.noHDMI = True
        self.pos = 0
        self.hue = 0.0
        self.decay = 0.80  # how quickly the tail fades

    def takeScreenShot(self, filepath):
        return True

    def visualise(self):
        n = self.pixelsCount
        # fade the whole strip toward black to create the tail
        for i in range(n):
            r, g, b = self.pixels[i]
            self.pixels[i] = (
                int(r * self.decay),
                int(g * self.decay),
                int(b * self.decay),
            )
        # draw the bright head
        hr, hg, hb = colorsys.hsv_to_rgb((self.hue % 360.0) / 360.0, 1.0, 1.0)
        head = (int(hr * 255), int(hg * 255), int(hb * 255))
        self.pixels[self.pos % n] = head

        self.getFrame(False)
        self.pixels.show()

        self.pos = (self.pos + 1) % n
        self.hue = (self.hue + 3.0) % 360.0

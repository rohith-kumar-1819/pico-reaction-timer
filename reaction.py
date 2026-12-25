class ReactionTimer:
    """Advance once per poll. All inputs are elapsed milliseconds or booleans."""

    def __init__(self, delay_ms):
        self.delay = delay_ms
        self.elapsed = 0
        self.cue = None
        self.result = None

    def poll(self, dt, pressed):
        if self.result is not None:
            return
        self.elapsed += dt
        if self.cue is None:
            if pressed:
                self.result = "False start"
            elif self.elapsed >= self.delay:
                self.cue = self.elapsed
        elif pressed:
            self.result = str(self.elapsed - self.cue) + " ms"
        elif self.elapsed - self.cue >= 5000:
            self.result = "Timeout"

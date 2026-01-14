class StackFrame:
    def __init__(self, func, params, old_fp):
        self.func = func
        self.params = params
        self.old_fp = old_fp
        self.slots = []   # ordered from bottom to top

        # locals (grow downward)
        self.locals = {"temp": None}

        # saved registers
        self.registers = {"R1": None, "R2": None}

        # Build memory layout (bottom → top)
        for name, val in self.locals.items():
            self.slots.append(("local", name, val))

        for r in self.registers:
            self.slots.append(("saved_reg", r, None))

        self.slots.append(("saved_fp", old_fp, None))
        self.slots.append(("return_addr", "RET", None))

        for k, v in params.items():
            self.slots.append(("param", k, v))


class VirtualStack:
    def __init__(self):
        self.frames = []
        self.sp = 1000
        self.fp = None
        self.memory = []   # global stack memory

    def push_frame(self, func, params):
        frame = StackFrame(func, params, self.fp)
        self.fp = self.sp

        # push all slots
        for slot in frame.slots:
            self.memory.append(slot)
            self.sp -= 4

        self.frames.append(frame)
        return frame

    def pop_one_slot(self):
        if not self.memory:
            return None

        slot = self.memory.pop()
        self.sp += 4
        return slot

    def pop_frame_completely(self):
        popped = []
        frame = self.frames.pop()

        for _ in range(len(frame.slots)):
            popped.append(self.pop_one_slot())

        self.fp = frame.old_fp
        return popped, frame.func

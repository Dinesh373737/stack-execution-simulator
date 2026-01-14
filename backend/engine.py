from tracer import run_and_trace
from stack_model import VirtualStack

def simulate(code):
    trace = run_and_trace(code)
    vs = VirtualStack()
    timeline = []

    for e in trace:
        if e["event"] == "call":
            vs.push_frame(e["function"], e["locals"])
            timeline.append({"type":"push","func":e["function"]})

        elif e["event"] == "return":
          popped, func = vs.pop_frame_completely()

    # Only show internals for non-main functions
          if func != "main":
            for slot in popped:
               timeline.append({
                 "type":"pop",
                 "func":func,
                 "slot":slot
                })


    return timeline

"""Optional bench diagnostic: copy as code.py ONLY with motor unplugged."""
import time
from io_adapter import BoardIO

def main(io=None,clock=time,max_steps=None):
    io=io or BoardIO();steps=0
    io.stop()
    try:
        while max_steps is None or steps<max_steps:
            io.stop()
            print('M4.1 diagnostic RUN=0',io.sample())
            steps+=1
            clock.sleep(.25)
    finally:
        io.stop()

if __name__=='__main__':main()

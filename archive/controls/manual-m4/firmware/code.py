"""Copy this and the two adjacent .py files to CIRCUITPY. No network or libraries."""
import time
from controller import Controller
from io_adapter import BoardIO

def main(io=None,clock=time,max_steps=None):
    import microcontroller, watchdog
    io=io or BoardIO()
    io.stop()
    wd=microcontroller.watchdog
    wd.timeout=1.0
    wd.mode=watchdog.WatchDogMode.RESET
    control=Controller();steps=0;last_status=None
    try:
        while max_steps is None or steps<max_steps:
            sample_start=clock.monotonic_ns()//1000000
            inputs=io.sample()
            now=clock.monotonic_ns()//1000000
            if now-sample_start>100:inputs['sensor_ok']=False
            output=control.step(now,inputs)
            io.apply(output)
            wd.feed()
            status=(output['state'],output['reason'])
            if status!=last_status:print('M4',status);last_status=status
            steps+=1
            clock.sleep(.02)
    finally:
        io.stop()
    return control

if __name__=='__main__':main()

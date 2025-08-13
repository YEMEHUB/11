밝기 = 0
가스 = 0
사람 = 0
온도 = 0
basic.show_string("Hello!")
basic.pause(2000)
OLED.clear()

def on_forever():
    pass
basic.forever(on_forever)

from ssd1306 import initialize, clear_oled
from ssd1306_bitmap import show_bitmap
from ssd1306_effects import blink

initialize()
clear_oled()
show_bitmap("microbit_logo")
blink()
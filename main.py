import eel
from time import strftime

eel.init('web')  # Make sure 'web' folder exists with HTML/JS/CSS

@eel.expose
def get_time():
    return strftime("%I:%M:%S %p")  # 12-hour format with AM/PM

# Start Eel in non-blocking mode so JS can connect
eel.start('index.html', size=(220, 80), block=False, port=0)

# Keep Python process alive
while True:
    eel.sleep(1)
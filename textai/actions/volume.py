import time
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

# Init sekali (penting untuk performa)
devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL, None
)
volume = cast(interface, POINTER(IAudioEndpointVolume))


def get_current_volume():
    """Return volume sekarang (0.0 - 1.0)"""
    return volume.GetMasterVolumeLevelScalar()


def set_volume(percent: int):
    """
    Set volume langsung (tanpa fade)
    """
    percent = max(0, min(100, percent))
    volume.SetMasterVolumeLevelScalar(percent / 100.0, None)


def fade_volume(target_percent: int, duration=0.3, steps=15):
    """
    Smooth transition tanpa jatuh ke 0
    - duration: total waktu fade (detik)
    - steps: jumlah langkah (semakin besar semakin halus)
    """
    target_percent = max(0, min(100, target_percent))
    target = target_percent / 100.0

    current = get_current_volume()
    delta = (target - current) / steps
    delay = duration / steps

    for i in range(steps):
        current += delta
        volume.SetMasterVolumeLevelScalar(current, None)
        time.sleep(delay)

    # pastikan tepat di target
    volume.SetMasterVolumeLevelScalar(target, None)

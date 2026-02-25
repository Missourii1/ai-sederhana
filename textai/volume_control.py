from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

devices = AudioUtilities.GetSpeakers()
interface = devices.Activate(
    IAudioEndpointVolume._iid_, CLSCTX_ALL, None
)
volume = cast(interface, POINTER(IAudioEndpointVolume))


def set_volume(percent):
    percent = max(0, min(100, percent))
    volume.SetMasterVolumeLevelScalar(percent / 100, None)
    print(f"🔊 Volume diset ke {percent}%")


def mute():
    volume.SetMute(1, None)
    print("🔇 Volume dimute")


def unmute():
    volume.SetMute(0, None)
    print("🔊 Volume diaktifkan")

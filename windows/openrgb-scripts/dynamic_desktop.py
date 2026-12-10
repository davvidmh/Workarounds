"""
Dynamic Desktop Lighting Animator for OpenRGB
Synchronizes PC lighting dynamically with desktop screen colors or fluid animated waves
to complement live animated desktop wallpapers.
"""

import math
import sys
import time
from openrgb import OpenRGBClient
from openrgb.utils import RGBColor

# Optional screen capture for ambient desktop color sync
try:
    from PIL import ImageGrab
    HAS_PIL = True
except ImportError:
    HAS_PIL = False


def get_client(max_retries=5, delay=2):
    """Connect to OpenRGB SDK server with retries."""
    for attempt in range(max_retries):
        try:
            client = OpenRGBClient()
            return client
        except Exception:
            if attempt < max_retries - 1:
                time.sleep(delay)
    return None


def lerp_color(c1, c2, factor):
    """Linear interpolation between two RGB tuples."""
    r = int(c1[0] + (c2[0] - c1[0]) * factor)
    g = int(c1[1] + (c2[1] - c1[1]) * factor)
    b = int(c1[2] + (c2[2] - c1[2]) * factor)
    return (max(0, min(255, r)), max(0, min(255, g)), max(0, min(255, b)))


def sample_desktop_color():
    """Capture average dominant color from desktop screen perimeter."""
    if not HAS_PIL:
        return None
    try:
        # Capture a low-resolution thumbnail for minimal CPU impact
        img = ImageGrab.grab()
        img = img.resize((32, 18))
        pixels = list(img.getdata())
        avg_r = sum(p[0] for p in pixels) // len(pixels)
        avg_g = sum(p[1] for p in pixels) // len(pixels)
        avg_b = sum(p[2] for p in pixels) // len(pixels)
        return (avg_r, avg_g, avg_b)
    except Exception:
        return None


def run_ambient_sync(interval=0.1, smooth=0.3):
    """Continuously sync ambient desktop colors with smooth transitions."""
    client = get_client()
    if not client:
        print("[!] Could not connect to OpenRGB SDK server. Ensure OpenRGB is running with SDK enabled.")
        return

    print("[*] Dynamic Desktop: Ambient screen color sync active.")
    print("[*] Press Ctrl+C to terminate.")

    current_color = (255, 255, 255)
    try:
        while True:
            target = sample_desktop_color()
            if target:
                current_color = lerp_color(current_color, target, smooth)
                color_obj = RGBColor(current_color[0], current_color[1], current_color[2])
                for dev in client.devices:
                    try:
                        dev.set_color(color_obj, fast=True)
                    except Exception:
                        pass
            time.sleep(interval)
    except KeyboardInterrupt:
        print("\n[*] Ambient sync stopped.")


def run_animated_aurora(speed=0.04):
    """Fluid dynamic wave effect that cycles harmonic hues to match animated wallpapers."""
    client = get_client()
    if not client:
        print("[!] Could not connect to OpenRGB SDK server.")
        return

    print("[*] Dynamic Desktop: Animated aurora wave active.")
    print("[*] Press Ctrl+C to terminate.")

    t = 0.0
    try:
        while True:
            t += speed
            # Harmonic sine wave color calculation
            r = int(127 + 127 * math.sin(t))
            g = int(127 + 127 * math.sin(t + 2.094))  # 120 degree phase shift
            b = int(127 + 127 * math.sin(t + 4.188))  # 240 degree phase shift
            
            c = RGBColor(r, g, b)
            for dev in client.devices:
                try:
                    dev.set_color(c, fast=True)
                except Exception:
                    pass
            time.sleep(0.03)
    except KeyboardInterrupt:
        print("\n[*] Animated wave stopped.")


if __name__ == "__main__":
    mode = sys.argv[1].lower() if len(sys.argv) > 1 else "aurora"
    if mode == "screen" or mode == "ambient":
        if HAS_PIL:
            run_ambient_sync()
        else:
            print("[!] Pillow (PIL) not detected. Falling back to animated aurora.")
            run_animated_aurora()
    else:
        run_animated_aurora()

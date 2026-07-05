import os
import site

try:
    # Find where your virtual environment packages are stored
    site_packages_path = site.getsitepackages()[0]
    pyaudio_mock_dir = os.path.join(site_packages_path, "pyaudio")

    # Create a fake 'pyaudio' directory inside your environment
    os.makedirs(pyaudio_mock_dir, exist_ok=True)

    # Write an internal redirect script
    init_content = """\
from pyaudiowpatch import *
import pyaudiowpatch as _pap
__version__ = getattr(_pap, "__version__", "0.2.14")
"""

    with open(os.path.join(pyaudio_mock_dir, "__init__.py"), "w") as f:
        f.write(init_content)

    print("--- SUCCESS ---")
    print("Successfully linked PyAudioWPatch to the PyAudio registry name!")
    print("---------------")
except Exception as e:
    print(f"Error applying patch: {e}")
## Test Fixtures

**Records:**
  - **Fixture:** a-long-run-of-one-letter \
    **Holds:** a one-section spec whose one line of prose is the letter a written sixty-four times and then the letter b \
    **Snippet:**

      ```markdown
      # Letters

      ## Letters

      aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab
      ```

  - **Fixture:** worker-reporting-its-environment \
    **Holds:** a Python worker that writes its process ID, executable, environment prefix and Windows console handle to a file \
    **Snippet:**

      ```python
      import json
      import os
      import sys
      from pathlib import Path

      console = None
      if os.name == "nt":
          import ctypes
          get_console = ctypes.windll.kernel32.GetConsoleWindow
          get_console.restype = ctypes.c_void_p
          console = get_console()
      Path(sys.argv[1]).write_text(json.dumps([os.getpid(), sys.executable, sys.prefix, console]))
      ```

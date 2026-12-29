"""Identify a process by its ID and start time across worker and test runs."""

from pathlib import Path
import os
import subprocess


# -- the processes, known by their id and when they started

_KERNEL = []
QUERY, TERMINATE, SYNCHRONIZE, STILL_ACTIVE = 0x1000, 0x0001, 0x00100000, 259


def kernel():
    """Windows: -> the system's kernel functions a process is known and ended by."""
    if not _KERNEL:
        import ctypes
        from ctypes import wintypes
        k = ctypes.WinDLL("kernel32", use_last_error=True)
        k.OpenProcess.argtypes, k.OpenProcess.restype = (wintypes.DWORD, wintypes.BOOL, wintypes.DWORD), wintypes.HANDLE
        k.GetExitCodeProcess.argtypes, k.GetExitCodeProcess.restype = (wintypes.HANDLE, ctypes.POINTER(wintypes.DWORD)), wintypes.BOOL
        k.GetProcessTimes.argtypes, k.GetProcessTimes.restype = (wintypes.HANDLE,) + (ctypes.POINTER(wintypes.FILETIME),) * 4, wintypes.BOOL
        k.TerminateProcess.argtypes, k.TerminateProcess.restype = (wintypes.HANDLE, wintypes.UINT), wintypes.BOOL
        k.WaitForSingleObject.argtypes, k.WaitForSingleObject.restype = (wintypes.HANDLE, wintypes.DWORD), wintypes.DWORD
        k.CloseHandle.argtypes, k.CloseHandle.restype = (wintypes.HANDLE,), wintypes.BOOL
        _KERNEL.append(k)
    return _KERNEL[0]


def started_of(handle):
    """Windows: -> when the process a handle opens started, while it runs, or None."""
    import ctypes
    from ctypes import wintypes
    k, code = kernel(), wintypes.DWORD()
    if not k.GetExitCodeProcess(handle, ctypes.byref(code)) or code.value != STILL_ACTIVE:
        return None
    return creation_of(handle)


def creation_of(handle):
    """Windows: -> when the process a handle opens started, whether or not it still runs, or None."""
    import ctypes
    from ctypes import wintypes
    times = [wintypes.FILETIME() for _ in range(4)]
    if not kernel().GetProcessTimes(handle, *(ctypes.byref(t) for t in times)):
        return None
    return str(times[0].dwHighDateTime << 32 | times[0].dwLowDateTime)


def process_started(pid):
    """-> when the process of an id started, as the system tells it, or None where no process of that id is alive. A
    process is known by its id and this together, so an id the system has given again names no process it once named."""
    try:
        pid = int(pid)
    except (TypeError, ValueError):
        return None
    if pid <= 0:
        return None
    if os.name == "nt":
        k = kernel()
        handle = k.OpenProcess(QUERY, False, pid)
        if not handle:
            return None
        try:
            return started_of(handle)
        finally:
            k.CloseHandle(handle)
    if Path("/proc/self/stat").is_file():
        try:
            text = (Path("/proc") / str(pid) / "stat").read_text()
        except OSError:
            return None
        fields = text[text.rindex(")") + 2:].split()
        return None if fields[0] in ("Z", "X") else fields[19]
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return None
    except PermissionError:
        pass
    said = subprocess.run(["ps", "-o", "stat=,lstart=", "-p", str(pid)], capture_output=True, text=True).stdout.split()
    return None if not said or said[0].startswith("Z") else " ".join(said[1:])

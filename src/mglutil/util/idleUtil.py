try:
    from idlelib import pyshell as PyShell
    #from idlelib.PyShell import PyShell, PyShellFileList, use_subprocess
    from idlelib.editor import fixwordbreaks
except ImportError:
    PyShell = None
    def fixwordbreaks(root):
        pass
import tkinter, sys, os


def shellInstallHint():
    """One line telling the user how to enable the IDLE-based Python shell."""
    pkg = "idle-python%d.%d" % sys.version_info[:2]
    return "Install %s (sudo apt install %s) to enable the Python shell." % (pkg, pkg)


def getShell(thread, rootTk = None, subprocess = False, debug=False,
             enable_shell=False, enable_edit=True):
    if PyShell is None:
        print("Warning: idlelib is not installed. Interactive Python shell is disabled.")
        print("  " + shellInstallHint())
        return None
    """
    This function creates and returns a shell PyShell instance
    required arguments:
    thread        --

    optional arguments:
    rootTk        --
    subprocess    -- boolean flag when set to True a the pyshell
                     runs a new interpreter in a sub process
                     when set to False it the user has access to the main
                     interpreter. (default = False)
    enable_shell  -- boolean flag when set to True a python shell is
                     created (by default True)
    enable_edit   -- boolean flag when set to True a edit shell is created
                     aware of the python syntax (by default False)
    debug         -- boolean flag when set to True starts the debugger when
                     the pyshell is created. (by default = False)
    """
    cmd = None
    script = None
    startup = False
    
#    try:
#        sys.ps1
#    except AttributeError:
#        sys.ps1 = '>>> '

    if hasattr(sys, 'ps1') is False:
        sys.ps1 = '>>> '

    global mainThread
    
    PyShell.use_subprocess = subprocess
    mainThread = thread
    for i in range(len(sys.path)):
        sys.path[i] = os.path.abspath(sys.path[i])

    pathx = []
    for dir in pathx:
        dir = os.path.abspath(dir)
        if not dir in sys.path:
            sys.path.insert(0, dir)

    global flist, root
    if rootTk is None: root = tkinter.Tk()
    else: root = rootTk
    fixwordbreaks(root)

    flist = PyShell.PyShellFileList(root)
    if enable_edit:
        flist.new()
        if enable_shell :
            flist.open_shell()
    elif enable_shell:
        flist.pyshell = PyShell.PyShell()
        #flist.pyshell.begin()
    shell = flist.pyshell
    if debug:
       shell.open_debugger()
    return shell



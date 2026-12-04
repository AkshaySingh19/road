@echo off
REM Type `demo` from this folder (or double-click) to run the project showcase.
REM Forwards any arguments to demo.py, e.g. `demo --quick`.
cd /d "%~dp0"
python demo.py %*

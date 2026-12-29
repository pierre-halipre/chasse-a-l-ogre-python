@REM Copyright 2026 Pierre Halipré
@REM 
@REM This file is part of Chasse à l’ogre.
@REM 
@REM Chasse à l’ogre is free software: you can redistribute it and/or modify it
@REM under the terms of the GNU General Public License as published by the Free
@REM Software Foundation, either version 3 of the License, or (at your option)
@REM any later version.
@REM 
@REM Chasse à l’ogre is distributed in the hope that it will be useful, but
@REM WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY
@REM or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License
@REM for more details.
@REM 
@REM You should have received a copy of the GNU General Public License along
@REM with Chasse à l’ogre. If not, see <https://www.gnu.org/licenses/>.

@echo off
setlocal
cd /d "%~dp0"

set "PATH_PYTHON=..\.venv\Scripts\python.exe"
set "PATH_SRC=..\src"
set "DISABLE_1=missing-class-docstring"
set "DISABLE_2=missing-function-docstring"
set "DISABLE_3=missing-module-docstring"

for %%F in ("%PATH_SRC%\*.py") do (
    if exist "%%~fF" (
        "%PATH_PYTHON%" -m pylint ^
            "%%~fF" ^
            --disable="%DISABLE_1%","%DISABLE_2%","%DISABLE_3%" ^
            --msg-template="{line}:{column}: {msg_id}: {msg}" ^
            --recursive=true ^
            --reports=false ^
            --score=false ^
            --unsafe-load-any-extension=true

        "%PATH_PYTHON%" -m pycodestyle ^
            "%%~fF" ^
            --format="%%(row)d:%%(col)d: %%(code)s: %%(text)s" ^
            --show-source
    )
)

pause

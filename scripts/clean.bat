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

set "PATH_VENV=..\.venv"
set "PATH_DIST=..\dist"
set "PATH_BUILD=..\build"
set "PATH_SPEC=..\chasse_a_l_ogre.spec"
set "PATH_PYCACHE=..\src\__pycache__"

if exist "%PATH_VENV%" (
    rmdir /s /q "%PATH_VENV%"
)

if exist "%PATH_DIST%" (
    rmdir /s /q "%PATH_DIST%"
)

if exist "%PATH_BUILD%" (
    rmdir /s /q "%PATH_BUILD%"
)

if exist "%PATH_SPEC%" (
    del /q "%PATH_SPEC%"
)

if exist "%PATH_PYCACHE%" (
    rmdir /s /q "%PATH_PYCACHE%"
)

pause

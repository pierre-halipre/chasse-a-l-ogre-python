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
set "PATH_DIST=..\dist"
set "PATH_BUILD=..\build"
set "PATH_BAT=%~f0"
set "PATH_SPEC=..\chasse_a_l_ogre.spec"
set "LINE="

for /f "tokens=1 delims=:" %%N in (
    'findstr /n /l /c:"FILE_SPEC" "%PATH_BAT%"'
) do set "LINE=%%N"

> "%PATH_SPEC%" (
    for /f "skip=%LINE% tokens=1* delims=:" %%A in (
        'findstr /n "^" "%PATH_BAT%"'
    ) do echo(%%B
)

"%PATH_PYTHON%" -m PyInstaller ^
    --distpath="%PATH_DIST%" ^
    --workpath="%PATH_BUILD%" ^
    --clean ^
    --noconfirm ^
    "%PATH_SPEC%"

pause

FILE_SPEC
# -*- mode: python ; coding: utf-8 -*-


a = Analysis(
    ['./src/main.py'],
    pathex=[],
    binaries=[],
    datas=[('./res', 'res')],
    hiddenimports=[],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
    optimize=0,
)

def get_name(path_file):
    return path_file[0].replace("\\", "/").rsplit("/", 1)[-1].casefold()

a.binaries = TOC(
    [
        binary for binary in a.binaries
        if not get_name(binary) in ["vcruntime140.dll", "vcruntime140_1.dll"]
    ]
)

a.datas = TOC(
    [
        data for data in a.datas
        if not get_name(data) in ["freesansbold.ttf", "pygame_icon.bmp"]
    ]
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='chasse_a_l_ogre',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=True,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=['./res/icon.ico'],
)

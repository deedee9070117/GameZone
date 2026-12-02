; GameZone for Windows installer: installs for the current user (no admin prompt), adds Start menu and desktop shortcuts, then starts the app.
Unicode true
SetCompressor /SOLID lzma
!define NAME "GameZone"
!define VER "1.0.0"
!define UKEY "Software\Microsoft\Windows\CurrentVersion\Uninstall\GameZone"
Name "${NAME}"
OutFile "dist\GameZone-Setup.exe"
InstallDir "$LOCALAPPDATA\Programs\GameZone"
RequestExecutionLevel user
Icon "build\icon.ico"
UninstallIcon "build\icon.ico"
BrandingText "joingamezone.com"
ShowInstDetails nevershow
AutoCloseWindow true
VIProductVersion "1.0.0.0"
VIAddVersionKey "ProductName" "GameZone"
VIAddVersionKey "FileDescription" "GameZone Setup"
VIAddVersionKey "CompanyName" "GameZone"
VIAddVersionKey "LegalCopyright" "GameZone"
VIAddVersionKey "FileVersion" "${VER}"
VIAddVersionKey "ProductVersion" "${VER}"
Page instfiles
UninstPage instfiles

Section "Install"
  nsExec::Exec 'taskkill /F /IM GameZone.exe'
  Sleep 500
  SetOutPath "$INSTDIR"
  File /r "dist\win-unpacked\*.*"
  WriteUninstaller "$INSTDIR\Uninstall GameZone.exe"
  CreateShortCut "$SMPROGRAMS\GameZone.lnk" "$INSTDIR\GameZone.exe"
  CreateShortCut "$DESKTOP\GameZone.lnk" "$INSTDIR\GameZone.exe"
  WriteRegStr HKCU "${UKEY}" "DisplayName" "GameZone"
  WriteRegStr HKCU "${UKEY}" "DisplayVersion" "${VER}"
  WriteRegStr HKCU "${UKEY}" "Publisher" "GameZone"
  WriteRegStr HKCU "${UKEY}" "URLInfoAbout" "https://joingamezone.com"
  WriteRegStr HKCU "${UKEY}" "DisplayIcon" "$INSTDIR\GameZone.exe"
  WriteRegStr HKCU "${UKEY}" "InstallLocation" "$INSTDIR"
  WriteRegStr HKCU "${UKEY}" "UninstallString" '"$INSTDIR\Uninstall GameZone.exe"'
  WriteRegDWORD HKCU "${UKEY}" "NoModify" 1
  WriteRegDWORD HKCU "${UKEY}" "NoRepair" 1
  Exec '"$INSTDIR\GameZone.exe"'
SectionEnd

Section "Uninstall"
  nsExec::Exec 'taskkill /F /IM GameZone.exe'
  Sleep 500
  Delete "$SMPROGRAMS\GameZone.lnk"
  Delete "$DESKTOP\GameZone.lnk"
  RMDir /r "$INSTDIR"
  DeleteRegKey HKCU "${UKEY}"
SectionEnd

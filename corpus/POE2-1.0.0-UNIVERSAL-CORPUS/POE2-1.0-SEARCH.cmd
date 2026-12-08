@echo off
chcp 65001 >nul
if "%~1"=="" (
  for %%I in ("%~dp01.0.0*.html") do start "" "%%~fI"
  exit /b
)
node "%~dp0scripts\search_release.cjs" %*

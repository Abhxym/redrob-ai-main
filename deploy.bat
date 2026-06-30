@echo off
REM Hugging Face Deployment Script for RedRob AI Recruiter (Windows)
REM Usage: deploy.bat YOUR_USERNAME SPACE_NAME

setlocal enabledelayedexpansion

echo ╔════════════════════════════════════════════════════╗
echo ║   RedRob AI Recruiter - HuggingFace Deployment   ║
echo ╚════════════════════════════════════════════════════╝
echo.

REM Check arguments
if "%~1"=="" (
    echo Error: Missing arguments
    echo Usage: deploy.bat YOUR_USERNAME SPACE_NAME
    echo Example: deploy.bat johndoe redrob-ai-recruiter
    exit /b 1
)

if "%~2"=="" (
    echo Error: Missing SPACE_NAME argument
    echo Usage: deploy.bat YOUR_USERNAME SPACE_NAME
    echo Example: deploy.bat johndoe redrob-ai-recruiter
    exit /b 1
)

set HF_USERNAME=%~1
set SPACE_NAME=%~2
set SPACE_URL=https://huggingface.co/spaces/%HF_USERNAME%/%SPACE_NAME%

echo Configuration:
echo   Username: %HF_USERNAME%
echo   Space Name: %SPACE_NAME%
echo   Space URL: %SPACE_URL%
echo.

REM Check if git is installed
where git >nul 2>nul
if %ERRORLEVEL% neq 0 (
    echo Error: git is not installed
    echo Please install git from: https://git-scm.com/download/win
    exit /b 1
)

REM Initialize git if needed
if not exist ".git" (
    echo Initializing git repository...
    git init
)

REM Backup original README
if exist "README.md" (
    if not exist "README_ORIGINAL.md" (
        echo Backing up original README...
        copy README.md README_ORIGINAL.md >nul
    )
)

REM Use HuggingFace README
if exist "README_HUGGINGFACE.md" (
    echo Switching to HuggingFace README...
    copy /Y README_HUGGINGFACE.md README.md >nul
)

REM Add all files
echo Staging files...
git add .

REM Check if there are changes
git diff --staged --quiet
if %ERRORLEVEL% equ 0 (
    echo No changes to commit
) else (
    echo Creating commit...
    git commit -m "Deploy to HuggingFace Spaces: %date% %time%"
)

REM Check if remote exists
git remote | findstr /C:"space" >nul 2>nul
if %ERRORLEVEL% equ 0 (
    echo Remote 'space' already exists, updating...
    git remote set-url space %SPACE_URL%
) else (
    echo Adding HuggingFace remote...
    git remote add space %SPACE_URL%
)

REM Get current branch
for /f "tokens=*" %%a in ('git rev-parse --abbrev-ref HEAD') do set CURRENT_BRANCH=%%a

REM Push to HuggingFace
echo Pushing to HuggingFace Spaces...
git push space %CURRENT_BRANCH%:main -f

if %ERRORLEVEL% neq 0 (
    echo.
    echo Error: Push failed. Please check:
    echo 1. You have created the Space at: https://huggingface.co/new-space
    echo 2. You are logged in to Hugging Face CLI or have credentials configured
    echo 3. You have push access to the Space
    echo.
    echo To login: huggingface-cli login
    exit /b 1
)

echo.
echo ╔════════════════════════════════════════════════════╗
echo ║            Deployment Successful! 🎉               ║
echo ╚════════════════════════════════════════════════════╝
echo.
echo Your Space is now building at:
echo %SPACE_URL%
echo.
echo Next Steps:
echo 1. Visit the Space URL above
echo 2. Monitor the build logs in the 'Logs' tab
echo 3. Wait 5-10 minutes for Docker build to complete
echo 4. Your app will be live at the same URL
echo.
echo Tip: First load may be slow while models download (~80MB)
echo.

endlocal

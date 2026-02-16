@echo off
echo Pushing Historical_RAG to GitHub...
echo.
echo NOTE: GitHub requires a Personal Access Token (PAT) instead of a password.
echo If you use your account password, it might fail.
echo.
git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo ----------------------------------------------------------------
    echo ERROR: Push failed.
    echo Likely causes:
    1. You entered your account password instead of a Token.
    2. You are not logged in as 'hraj26632'.
    3. You do not have permission to write to this repository.
    echo.
    echo Please try running this command manually and using a PAT for hraj26632.
    echo ----------------------------------------------------------------
    pause
    exit /b %errorlevel%
)
echo Payload delivered successfully.
pause

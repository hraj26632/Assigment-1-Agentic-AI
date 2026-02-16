@echo off
echo Pushing Historical_RAG to GitHub...
git push -u origin main
if %errorlevel% neq 0 (
    echo.
    echo Turn off your VPN if you have one.
    echo If you see a permission error, it means you are logged in as the wrong user.
    echo Please ensure you have access to the repository.
    pause
    exit /b %errorlevel%
)
echo Payload delivered successfully.
pause

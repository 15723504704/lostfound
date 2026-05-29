@echo off
chcp 65001 >nul
echo ========================================
echo    校园失物招领系统 - 启动脚本
echo ========================================
echo.

set PYTHON_PATH=d:\Homework\机器学习\.vscode\python.exe

REM 检查是否已安装依赖
%PYTHON_PATH% -c "import django" >nul 2>&1
if errorlevel 1 (
    echo [1/4] 正在安装依赖包...
    %PYTHON_PATH% -m pip install django pillow django-crispy-forms crispy-bootstrap5
    if errorlevel 1 (
        echo 依赖安装失败，请手动执行: pip install django pillow django-crispy-forms crispy-bootstrap5
        pause
        exit /b 1
    )
)

echo [2/4] 正在进行数据库迁移...
%PYTHON_PATH% manage.py makemigrations
if errorlevel 1 (
    echo makemigrations 失败
    pause
    exit /b 1
)

%PYTHON_PATH% manage.py migrate
if errorlevel 1 (
    echo migrate 失败
    pause
    exit /b 1
)

REM 检查是否需要初始化数据
echo [3/4] 检查并初始化数据...
%PYTHON_PATH% init_data.py

echo.
echo [4/4] 启动开发服务器...
echo.
echo ========================================
echo    系统已准备就绪！
echo    访问地址: http://127.0.0.1:8000/
echo    管理后台: http://127.0.0.1:8000/admin/
echo ========================================
echo.
%PYTHON_PATH% manage.py runserver 8000

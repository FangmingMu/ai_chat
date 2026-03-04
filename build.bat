@echo off
echo 正在清理旧的构建文件...
if exist dist del /q dist\*
if exist build rd /s /q build

echo 正在开始打包 (使用 PyInstaller)...
pyinstaller --noconsole --onefile --name chat_gui gui_main.py

echo 打包完成！
echo 您的可执行程序位于: dist\chat_gui.exe
pause

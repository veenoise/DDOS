import webbrowser
import subprocess
import time
webbrowser.open("https://www.pup.edu.ph")

ps_command = 'ping www.pup.edu.ph -t'

subprocess.Popen(
    f'start powershell -NoExit -Command "{ps_command}"',
    shell=True
)

time.sleep(120)

browsers = ["chrome.exe", "msedge.exe", "firefox.exe", "brave.exe"]
for browser in browsers:
    subprocess.run(f"taskkill /IM {browser} /F", shell=True)

subprocess.run("taskkill /IM WindowsTerminal.exe /F", shell=True)
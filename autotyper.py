import pyautogui
o="No"
while o=="No":
    o=pyautogui.confirm('Have you Clicked inside text box where you want to write ?', buttons=['Yes', 'No'])

for i in range(1, 50):
    pyautogui.write('plz', interval=0.2)  # Type with .2 second pause in between each key.
    pyautogui.press('enter')  # Simulate pressing the Enter key.
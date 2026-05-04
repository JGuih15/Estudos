from datetime import datetime
t = 0
for c in range(0, 7):
    ano = int(input('qual seu ano de nascimento?'))
    if datetime.now().year - ano < 18:
        t += 1
print(t)
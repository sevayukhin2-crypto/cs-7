ticks = int(input())

minutes = ticks // 1200
seconds = (ticks % 1200) // 20
rem_ticks = ticks % 20

print(minutes, seconds, rem_ticks)

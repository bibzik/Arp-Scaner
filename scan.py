#Задержка между проверками в секунду
ScanDelay = 60

import os
import time
from datetime import datetime

while(True):
	now = datetime.now()

	time_str = now.strftime("%d.%m.%Y  %H:%M")
	os.system(f'echo "{time_str} =====================================================" >> log.txt')
	os.system("arp-scan -x --local >> log.txt")
	time.sleep(ScanDelay)

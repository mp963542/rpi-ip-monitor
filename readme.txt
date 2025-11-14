MyIPMonitorBot 機器人
BOT_TOKEN = "8449585269:AAEkGiz6HQWEYJEp3NZ4VVmmLPzWDlq3hcY"
My Raspberry群組ID
CHAT_ID = "-4903470049"  # 記得要負號開頭

讓它一直跑在背景：
nohup python3 ip_monitor.py &
查看是否在運作：
ps aux | grep ip_monitor
停止：
kill <PID>

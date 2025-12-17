# BOT_TOKEN = "8048194192:AAHjvvRWVIFYTFVqQRBTxwEhSS5QqhahN9I"
# GROUP_ID = -1003584376605   # paste your real group id
# TIMEZONE = "Asia/Phnom_Penh"
# SEND_HOUR = 3
# SEND_MINUTE = 58

import os

BOT_TOKEN = os.environ.get("8048194192:AAHjvvRWVIFYTFVqQRBTxwEhSS5QqhahN9I")
GROUP_ID = int(os.environ.get("-1003584376605"))

TIMEZONE = "Asia/Phnom_Penh"
SEND_HOUR = int(os.environ.get("SEND_HOUR", 4))
SEND_MINUTE = int(os.environ.get("SEND_MINUTE",50))

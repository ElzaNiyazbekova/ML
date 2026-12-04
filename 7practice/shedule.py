import time
import schedule

from b_p import run_batch_prediction


def job():
    print("Running scheduled batch prediction...")
    run_batch_prediction()

schedule.every(5).minutes.do(job)
job()

while True:
    schedule.run_pending()
    time.sleep(1)
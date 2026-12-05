import os

# One sharp line: a specific job, what AI does to it by 2027, and the
# insider detail (certifying the transcript) only that worker would name.
LINE = 'By 2027 the court stenographer is just a human paid to certify the AI transcript spelled "per my last email" right on the first pass.'

assert 1 <= len(LINE) <= 140
assert "\n" not in LINE and LINE.strip() == LINE and LINE.strip()

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

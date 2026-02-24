date = '1h 45m,360s,25m,30m 120s,2h 60s'
date = date.replace(' ', ',').split(',')
minute = 0
for i in date:
    if 'h' in i:
       minute += int(i.replace('h','')) * 60
    if 'm' in i:
       minute += int(i.replace('m',''))
    if 's' in i:
       minute += int(i.replace('s','')) // 60
print('Общее количество минут -', minute)


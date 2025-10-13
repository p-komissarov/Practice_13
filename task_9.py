def seconds_since_year_start(input_date) -> int:

    parts = input_date.split()
    if len(parts) != 2:
         return
    
    date, time = parts

    date_parts = date.split("/")
    if len(date_parts) != 3:
        return
    
    time_parts = time.split(':')
    if len(time_parts) != 3:
        return
    
    hour, minute, second = time_parts
    month, day, year = date_parts

    if (len(month) != 2 or len(day) != 2 or len(year) != 4 or
        len(hour) != 2 or len(minute) != 2 or len(second) != 2):
        return
    
    try:
        month_num = int(month)
        day_num = int(day)
        year_num = int(year)
        hour_num = int(hour)
        minute_num = int(minute)
        second_num = int(second)
    except ValueError:
        return

    if month_num < 1 or month_num > 12:
        return

    days_in_month = [31, 29 if (year_num % 4 == 0 and (year_num % 100!= 0 or year_num % 400 == 0))
                    else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if day_num < 1 or day_num > days_in_month[month_num - 1]:
        return
    
    if hour_num < 0 or hour_num > 23 or minute_num < 0 or minute_num > 59 or second_num < 0 or second_num > 59:
        return

    days_since_year_start = (day_num - 1)

    for month in range(month_num - 1):
        days_since_year_start += days_in_month[month]

    seconds = (second_num +
                (minute_num * 60) + 
                (hour_num * 3600) +
                (days_since_year_start * 86400))

    return(seconds)

print(seconds_since_year_start("02/01/2025 00:00:00"))
               
               

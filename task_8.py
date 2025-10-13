def convert_date(input_date):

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

    days_in_month = [31, 29 if (year_num % 4 == 0 and (year_num % 100 != 0 or year_num % 400 == 0))
                    else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if day_num < 1 or day_num > days_in_month[month_num - 1]:
        return
    
    if hour_num < 0 or hour_num > 23 or minute_num < 0 or minute_num > 59 or second_num < 0 or second_num > 59:
        return
    
    if hour_num == 0:
        hour_12 = 12
        period = "AM"
    elif hour_num < 12:
        hour_12 = hour_num
        period = "AM"
    elif hour_num == 12:
        hour_12 = 12
        period = "PM"
    else:
        hour_12 = hour_num - 12
        period = "PM"

    print(f"{day}.{month}.{year[2:]} {hour_12}:{minute}:{second} {period}")

convert_date("12/04/1990 13:12:12")
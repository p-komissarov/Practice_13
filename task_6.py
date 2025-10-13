def message_lenght(message) -> str:
    
    if len(message) <= 160:
        return(message)
    else:
        return(message[:160])

message = input("Введите сообщение: ")
print(message_lenght(message))
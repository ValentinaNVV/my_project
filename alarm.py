import time
import winsound

def get_alarm_time():
    while True:
        alarm_time = input("Введите время будильника (ЧЧ:ММ): ")
        try:
            hours, minutes = alarm_time.split(":")
            hours = int(hours)
            minutes = int(minutes)
            if 0 <= hours <= 23 and 0 <= minutes <= 59:
                return alarm_time
            else:
                print("Ошибка: часы 0-23, минуты 0-59")
        except ValueError:
            print("Ошибка: введите время в формате ЧЧ:ММ")

def get_notification_type():
    print("\nВыберите тип уведомления:")
    print("1 - Звуковое")
    print("2 - Текстовое")
    while True:
        choice = input("Ваш выбор (1/2): ")
        if choice in ["1", "2"]:
            return choice
        print("Введите 1 или 2")

def trigger_alarm(notification_type, message=""):
    print("\n🔔ВРЕМЯ ВСТАВАТЬ!🔔")
    if message:
        print(f"Сообщение: {message}")
    if notification_type == "1":
        for _ in range(3):
            winsound.Beep(1000, 500)
            time.sleep(0.3)

def main():
    alarms = []
    
    print("=== БУДИЛЬНИК ===")
    
    while True:
        print("\n1 - Добавить будильник")
        print("2 - Показать будильники")
        print("3 - Запустить")
        print("4 - Выход")
        
        choice = input("\nВыбор: ")
        
        if choice == "1":
            alarm_time = get_alarm_time()
            notification = get_notification_type()
            message = input("Введите сообщение (или Enter для пропуска): ")
            alarms.append({
                "time": alarm_time,
                "notification": notification,
                "message": message
            })
            print(f"✅ Будильник на {alarm_time} добавлен!")
            
        elif choice == "2":
            if not alarms:
                print("Будильников нет")
            for i, a in enumerate(alarms, 1):
                t = "звук" if a["notification"] == "1" else "текст"
                print(f"{i}. {a['time']} ({t})")
                
        elif choice == "3":
            if not alarms:
                print("Сначала добавьте будильник!")
                continue
            print("Будильник запущен... (Ctrl+C для остановки)")
            try:
                while True:
                    current = time.strftime("%H:%M")
                    for alarm in alarms:
                        if current == alarm["time"]:
                            trigger_alarm(alarm["notification"], alarm["message"])
                    time.sleep(30)
            except KeyboardInterrupt:
                print("\nБудильник остановлен")
                
        elif choice == "4":
            print("До свидания!")
            break

if __name__ == "__main__":
    main()

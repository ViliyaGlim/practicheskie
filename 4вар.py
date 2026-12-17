
import json

# Создаем первый класс бронирования
class Booking1:
    def __init__(self, booking_uuid, status, nights):
        self.__booking_uuid = booking_uuid
        self.status = status
        self.nights = nights

    def __str__(self):
        return f"Бронирование: {self.__booking_uuid}"

    def __eq__(self, other):
        if isinstance(other, Booking1):
            return self.__booking_uuid == other.__booking_uuid
        return False


# создаем второй класс бронирования(с наследованием)
class Booking2(Booking1):
    def __init__(self, booking_uuid, status, nights,
                 room_type, guest_name, price_per_night):
        super().__init__(booking_uuid, status, nights)
        self.room_type = room_type
        self.guest_name = guest_name
        self.price_per_night = price_per_night

    def get_total_cost(self):
        return self.nights * self.price_per_night


# Читаем файл
def load_data(filename):
    with open(filename, "r", encoding="utf-8") as file:
        data = json.load(file)

    if isinstance(data, dict):
        data = data["bookings"]

    bookings = []

    for item in data:
        booking = Booking2(
            item["booking_uuid"],
            item["status"],
            item["nights"],
            item["room_type"],
            item["guest"],
            item["price_per_night"]
        )

        bookings.append(booking)

    return bookings


# Подсчёт по каждому типу номера
def get_room_data(bookings):
    room_count = {}
    room_nights = {}

    for booking in bookings:
        room_type = booking.room_type

        if room_type not in room_count:
            room_count[room_type] = 0
            room_nights[room_type] = 0

        room_count[room_type] += 1
        room_nights[room_type] += booking.nights

    result = {}

    for room_type in room_count:
        average_nights = (
            room_nights[room_type] / room_count[room_type]
        )

        result[room_type] = {
            "booking_count": room_count[room_type],
            "average_nights": round(average_nights, 2)
        }

    return result


# Гость с максимальной стоимостью
# завершённых бронирований
def get_guest_max(bookings):
    guest_costs = {}

    for booking in bookings:
        if booking.status == "departed":
            guest = booking.guest_name

            if guest not in guest_costs:
                guest_costs[guest] = 0

            guest_costs[guest] += booking.get_total_cost()

    if len(guest_costs) == 0:
        return None

    guest_max = max(guest_costs, key=guest_costs.get)

    return {
        "guest_name": guest_max,
        "total_cost": round(guest_costs[guest_max], 2)
    }


# Поиск самого длительного подтверждённого бронирования
def get_longest_booking(bookings):
    longest_booking = None

    for booking in bookings:
        if booking.status == "confirmed":

            if longest_booking is None:
                longest_booking = booking

            elif booking.nights > longest_booking.nights:
                longest_booking = booking

    if longest_booking is None:
        return None

    return {
        "booking_uuid": str(longest_booking),
        "guest_name": longest_booking.guest_name,
        "nights": longest_booking.nights
    }


# Сохранение результата
def save_result(filename, result):
    with open(filename, "w", encoding="utf-8") as file:
        json.dump(
            result,
            file,
            ensure_ascii=False,
            indent=4
        )


# Главная функция
def main():
    try:
        bookings = load_data("V_4_data.json")

        result = {
            "room_stats": get_room_data(bookings),
            "best_guest": get_guest_max(bookings),
            "longest_confirmed_booking": get_longest_booking(bookings)
        }

        save_result("result.json", result)

        print("Результат записан в result.json")

    except FileNotFoundError:
        print("Ошибка: файл не найден")

    except json.JSONDecodeError:
        print("Ошибка: некорректный формат JSON")

    except KeyError as error:
        print("Ошибка: отсутствует ключ", error)


main()

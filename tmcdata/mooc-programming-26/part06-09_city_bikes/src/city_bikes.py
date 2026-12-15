import math
def get_station_data(filename: str):
    stations = {}
    with open(filename) as station_file:
        for line in station_file:
            line = line.strip()
            if line  == '':
                continue

            data = line.split(";")
            if data[0] == 'Longitude':
                continue
            stations[data[3]] = (float(data[0]), float(data[1]))
    return stations

# calculating distance between 2 stations
def distance(stations: dict, station1: str, station2: str):

    x_km = (stations[station1][0]- stations[station2][0]) * 55.26
    y_km = (stations[station1][1]- stations[station2][1]) * 111.2

    distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km

def greatest_distance(stations: dict) -> tuple:
    greatest = 0
    station1 = ''
    station2 = ''

    for first in stations:
        for second in stations:
            if first >= second:
                continue
            current_distance = distance(stations, first, second)

            if current_distance > greatest:
                greatest = current_distance
                station1 = first
                station2 = second
    return station1, station2, greatest

# smallest distance

def smallest_distance(stations: dict) -> tuple:
    smallest = None
    station1 = ''
    station2 = ''

    for first in stations:
        for second in stations:
                if first >= second:
                    continue
                current_distance = distance(stations, first, second)

                if smallest is None or current_distance < smallest:
                    smallest = current_distance
                    station1 = first
                    station2 = second

    return station1, station2, smallest

if __name__ == "__main__":
    stations = get_station_data("stations1.csv")

    station1, station2, greatest = greatest_distance(stations)

    print(station1, station2, greatest)
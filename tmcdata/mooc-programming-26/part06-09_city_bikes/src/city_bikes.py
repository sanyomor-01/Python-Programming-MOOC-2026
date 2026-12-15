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
    coordinates1 = stations[station1]
    coordinates2 = stations[station2]

    longitude1 = coordinates1[0]
    latitude1 = coordinates1[1]
    longitude2 = coordinates2[0]
    latitude2 = coordinates2[1]

    x_km = (longitude1 - longitude2) * 55.26
    y_km = (latitude1 - latitude2) * 111.2
    distance_km = math.sqrt(x_km**2 + y_km**2)
    return distance_km

# if __name__ == "__main__":
#     stations = get_station_data('stations1.csv')

#     d = distance(stations, "Designmuseo", "Hietalahdentori")
#     print(d)

#     d = distance(stations, "Viiskulma", "Kaivopuisto")
#     print(d)
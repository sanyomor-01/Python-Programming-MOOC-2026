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

# if __name__ == "__main__":
#     stations = get_station_data('stations1.csv')
#     print(stations)
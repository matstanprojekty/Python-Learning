import sys

def main():
    coordinates_tuple = (40.812, -71.115)
    coordinates_list = [40.812, -71.115]
    print(f"{sys.getsizeof(coordinates_tuple)} bytes")
    print(f"{sys.getsizeof(coordinates_list)} bytes")
    print(f"{sys.version}")
    print(f"{sys.platform}")

main()
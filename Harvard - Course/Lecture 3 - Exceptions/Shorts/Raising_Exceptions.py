def main():
    miles = (float(input("What's the distance of your race in (km): ")))
    time = (int(input("What's the amount of time you have to finish the race: ")))
    mins, secs = get_pace(miles, time)
    print(f"You need to run each mile in {mins}:{secs:02d} minutes.")

def get_pace(miles, minutes):
    if not minutes > 0:
        raise ValueError("Invalid value for minutes")

    # Module for normal decimal time with a colon between two numbers
    total_seconds = round((minutes * 60) / miles)
    pace_minutes = total_seconds // 60
    pace_second = total_seconds % 60
    return pace_minutes, pace_second

main()
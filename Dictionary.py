trip = {
    "trip_id":"UB123",
    "pickup":"Chennai Central",
    "drop":"airport",
    "fare":500.50,
    "driver":"Prakash",
    "Status":"InProgress",
}

print(trip)
trip.pop("fare")
print(trip)
trip.update({"fare":500.50})
print(trip)
#trip.clear()
#print(trip)
trip.update({"fare":600.50})
print(trip)
del trip["fare"]
print(trip)

def insert_at_position(d, key, value, position):
    items = list(d.items())
    items.insert(position, (key, value))
    return dict(items)

trip = insert_at_position(trip, "fare", 700.50, 0)  # Insert at index 2
print(trip)
steps = 7500
sleep_hrs = 6
water_glasses = 5
cold_shower = False
pages_read = 15

# For steps

if steps > 10000:
    print("Excellent!")
elif steps < 10000 and steps > 7500:
    print("Good")
else:
    print("Needs Work!")

# For Water

if water_glasses >= 8:
    print("Good")
else:
    print("Low")

# For shower

if cold_shower:
    print("Completed")
else:
    print("Skipped")

# For Reading

if pages_read >= 10:
    print("Good")
else:
    print("Low")

print(f"Today your walk score was {steps}, you took {water_glasses} glasses of water, cold shower score was {cold_shower}, and you finally read {pages_read} pages")
    
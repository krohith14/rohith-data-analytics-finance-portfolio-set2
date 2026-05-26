# Review complete for Set 2
# Ready for full processor project

print("Finance and Energy Data Processor")

# Stock Data
stocks = ["Tata", "Reliance", "Infosys", "HDFC"]

print("\nStock Analysis")

for stock in stocks:
    print("Checking stock:", stock)

# Energy Readings
energyReadings = [450, 520, 480, 600, 550]

print("\nEnergy Analysis")

for reading in energyReadings:

    print("Energy Reading:", reading, "kWh")

    if reading > 500:
        print("Alert: High Energy Usage")

    else:
        print("Normal Energy Usage")

print("\nProcessing Complete")
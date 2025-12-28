import datetime
import time

def is_london_session():
    """
    Checks if the current time is within the London trading session (8:00 AM to 5:00 PM UTC).
    """
    # To ensure the simulation runs, this function will always return True.
    # In a real-world scenario, you would use the commented-out code below.
    # now = datetime.datetime.utcnow().time()
    # london_open = datetime.time(8, 0)
    # london_close = datetime.time(17, 0)
    # return london_open <= now <= london_close
    return True

def check_breakout(current_price, resistance_level, support_level):
    """
    Checks for a breakout above resistance or below support.
    """
    if current_price > resistance_level:
        return "breakout_above"
    elif current_price < support_level:
        return "breakout_below"
    else:
        return "no_breakout"

def main():
    """
    Main function to run the scalping strategy simulation.
    """
    print("Starting Raja Bank scalping strategy simulation...")

    # --- Simulation Parameters ---
    # In a real application, this data would come from a live feed.
    resistance = 1.1200
    support = 1.1100

    # Simulate a series of price ticks
    simulated_prices = [
        1.1150, 1.1180, 1.1199, 1.1205, # Simulates a breakout above resistance
        1.1195, 1.1160, 1.1110, 1.1095  # Simulates a breakout below support
    ]

    for price in simulated_prices:
        print(f"\\nCurrent Price: {price}")

        # 1. Check if it's the London session
        if is_london_session():
            print("INFO: London session is active.")

            # 2. Check for a breakout
            breakout_status = check_breakout(price, resistance, support)

            if breakout_status == "breakout_above":
                print("ACTION: Buy signal detected (breakout above resistance).")
            elif breakout_status == "breakout_below":
                print("ACTION: Sell signal detected (breakout below support).")
            else:
                print("INFO: No breakout detected. Holding position.")
        else:
            print("INFO: Outside of London session. No action taken.")

        # Pause for a moment to simulate real-time ticks
        time.sleep(1)

if __name__ == "__main__":
    main()

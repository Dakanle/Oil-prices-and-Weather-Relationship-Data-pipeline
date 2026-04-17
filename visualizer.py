
import matplotlib.pyplot as plt


class ProjectVisualizer:
    def __init__(self, merged_df):
        self.merged_df = merged_df
    def line_plots_over_time(self):
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 10), sharex=True)

        ax1.plot(self.merged_df["month_start"], self.merged_df["consumption_gal"])
        ax1.set_title("Monthly Heating Oil Consumption Over Time")
        ax1.set_ylabel("Consumption (GAL)")
        ax1.tick_params(axis="x", rotation=45)

        ax2.plot(self.merged_df["month_start"], self.merged_df["temperature_c"], color="orange")
        ax2.set_title("Monthly Average Temperature Over Time")
        ax2.set_xlabel("Month")
        ax2.set_ylabel("Temperature (°C)")
        ax2.tick_params(axis="x", rotation=45)

        plt.tight_layout()
        plt.show()
    
    def scatter_plots_temp(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        ax1.scatter(self.merged_df["temperature_c"], self.merged_df["consumption_gal"], edgecolor="black")
        ax1.set_title("Temperature vs Heating Oil Consumption")
        ax1.set_xlabel("Average Temperature (°C)")
        ax1.set_ylabel("Consumption (GAL)")

        ax2.scatter(self.merged_df["temperature_c"], self.merged_df["current_charges"], edgecolor="black", color="orange")
        ax2.set_title("Temperature vs Current Charges")
        ax2.set_xlabel("Average Temperature (°C)")
        ax2.set_ylabel("Current Charges ($)")

        plt.tight_layout()
        plt.show()

    def histograms(self):
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))

        ax1.hist(self.merged_df["consumption_gal"], bins=20, edgecolor="black")
        ax1.set_title("Distribution of Monthly Heating Oil Consumption")
        ax1.set_xlabel("Consumption (GAL)")
        ax1.set_ylabel("Frequency")

        ax2.hist(self.merged_df["current_charges"], bins=20, edgecolor="black", color="orange")
        ax2.set_title("Distribution of Monthly Current Charges")
        ax2.set_xlabel("Current Charges ($)")
        ax2.set_ylabel("Frequency")

        plt.tight_layout()
        plt.show()
    
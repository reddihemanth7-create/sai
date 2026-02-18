# wireless_sensor.py

class WirelessSensor:
    def __init__(self, sensor_name, sensor_type):
        self.sensor_type = sensor_type  # Correctly initialize sensor_type before using it.
        self.sensor_name = sensor_name
        self.data = None

    def read_data(self):
        # Method to read data from the sensor
        pass

    def process_data(self):
        # Method to process the sensor data
        pass

    def __repr__(self):
        return f"WirelessSensor(name={self.sensor_name}, type={self.sensor_type})"
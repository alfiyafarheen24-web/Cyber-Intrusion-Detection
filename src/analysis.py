def traffic_summary(data):
    """
    Basic traffic analysis
    """
    print("Total Records:", len(data))
    print("Columns:", list(data.columns))
def traffic_summary(data):
    print("Total Records:", len(data))
    print("Columns:", list(data.columns))
    print("\nProtocol distribution:")
    print(data['Protocol'].value_counts())

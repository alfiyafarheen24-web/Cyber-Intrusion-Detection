def detect_suspicious_activity(data):
    """
    Simple rule-based intrusion detection
    """
    if 'Packet Size' in data.columns:
        suspicious = data[data['Packet Size'] > 1500]
        return suspicious
    else:
        print("Packet Size column not found")
        return None

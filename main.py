print("Cyber Intrusion Detection System Started")
from src.data_loader import load_data
from src.analysis import traffic_summary
from src.detection import detect_suspicious_activity

def main():
    print("Starting Cyber Intrusion Detection System")

    data = load_data("cyberthreat.csv")

    if data is not None:
        traffic_summary(data)
        suspicious = detect_suspicious_activity(data)

        if suspicious is not None:
            print("Suspicious records detected:", len(suspicious))

if __name__ == "__main__":
    main()

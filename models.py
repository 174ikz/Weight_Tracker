from datetime import datetime
import matplotlib.pyplot as plt

class WeightTracker:
    def __init__(self, filename="data.txt"):
        self.filename = filename
        self.weights = []
        self.load_data()

    def add_weight(self, weight):
        date = datetime.now().strftime("%Y-%m-%d %H:%M")
        entry = f"{date},{weight}"
        self.weights.append((date, weight))

        with open(self.filename, "a") as f:
            f.write(entry + "\n")

    def load_data(self):
        try:
            with open(self.filename, "r") as f:
                for line in f:
                    date, weight = line.strip().split(",")
                    self.weights.append((date, float(weight)))
        except FileNotFoundError:
            pass

    def get_progress(self):
        if len(self.weights) < 2:
            return 0
        return self.weights[-1][1] - self.weights[0][1]

    def get_status(self):
        progress = self.get_progress()
        if progress > 0:
            return f"Качил си {progress:.2f} кг"
        elif progress < 0:
            return f"Свалил си {abs(progress):.2f} кг"
        else:
            return "Няма промяна"

    def calculate_bmi(self, height):
        if not self.weights:
            return None
        weight = self.weights[-1][1]
        bmi = weight / (height ** 2)
        return round(bmi, 2)

    def show_graph(self):
        if not self.weights:
            print("Няма данни")
            return

        weights = [w[1] for w in self.weights]

        plt.plot(weights, marker='o')
        plt.title("Промяна на теглото")
        plt.xlabel("Измервания")
        plt.ylabel("Кг")
        plt.grid()
        plt.show()
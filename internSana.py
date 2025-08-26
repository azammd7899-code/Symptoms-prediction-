import tkinter as tk
from tkinter import messagebox


class SymptomCheckerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Symptom Checker")

        # Symptom to Disease Mapping with Categories and Severity
        self.disease_symptom_mapping = {
            "Common Cold": {
                'symptoms': ['headache', 'fever', 'cough', 'sore throat', 'runny nose'],
                'category': 'Respiratory', 'commonness': 80
            },
            "Flu": {
                'symptoms': ['fever', 'chills', 'body aches', 'fatigue', 'headache'],
                'category': 'Respiratory', 'commonness': 75
            },
            "COVID-19": {
                'symptoms': ['fever', 'cough', 'fatigue', 'shortness of breath', 'loss of taste or smell'],
                'category': 'Respiratory', 'commonness': 85
            },
            "Migraine": {
                'symptoms': ['headache', 'nausea', 'sensitivity to light', 'visual disturbances'],
                'category': 'Headache', 'commonness': 60
            },
            "Gastroenteritis": {
                'symptoms': ['nausea', 'vomiting', 'diarrhea', 'stomach cramps'],
                'category': 'Digestive', 'commonness': 70
            },
            "Allergy": {
                'symptoms': ['sneezing', 'itchy eyes', 'runny nose', 'cough'],
                'category': 'Respiratory', 'commonness': 65
            }
        }

        # Create GUI Elements
        self.symptom_label = tk.Label(root, text="Enter your symptoms (comma-separated):")
        self.symptom_entry = tk.Entry(root, width=40)
        self.severity_label = tk.Label(root, text="Severity (1-5, 5 being severe):")
        self.severity_entry = tk.Entry(root, width=5)
        self.check_button = tk.Button(root, text="Check Symptoms", command=self.check_symptoms)
        self.clear_button = tk.Button(root, text="Clear", command=self.clear_input)

        # Arrange elements in the window
        self.symptom_label.pack(pady=10)
        self.symptom_entry.pack(pady=10)
        self.severity_label.pack(pady=5)
        self.severity_entry.pack(pady=5)
        self.check_button.pack(pady=10)
        self.clear_button.pack(pady=5)

    def check_symptoms(self):
        # Get symptoms and severity
        symptoms = self.symptom_entry.get().lower().split(',')
        symptoms = [symptom.strip() for symptom in symptoms]  # Clean extra spaces
        severity = self.severity_entry.get()

        if not severity.isdigit() or not (1 <= int(severity) <= 5):
            messagebox.showwarning("Invalid Input", "Please enter severity as a number between 1 and 5.")
            return

        severity = int(severity)
        disease_suggestions = self.detect_disease(symptoms, severity)

        if disease_suggestions:
            result_text = "\n".join(disease_suggestions)
            messagebox.showinfo("Result", f"Based on the symptoms and severity, you might have:\n{result_text}")
        else:
            messagebox.showinfo("Result", "No specific disease detected based on the entered symptoms.")

    def detect_disease(self, symptoms, severity):
        matched_diseases = []
        for disease, data in self.disease_symptom_mapping.items():
            disease_symptoms = data['symptoms']
            commonness = data['commonness']
            category = data['category']

            # Check for matching symptoms and apply severity check
            matched_symptoms = [symptom for symptom in symptoms if symptom in disease_symptoms]
            if matched_symptoms:
                weighted_commonness = commonness * severity / 5  # Adjust commonness based on severity
                matched_diseases.append({
                    'name': disease,
                    'commonness': weighted_commonness,
                    'category': category
                })

        # Sort diseases by commonness (higher commonness first)
        matched_diseases.sort(key=lambda x: x['commonness'], reverse=True)

        # Format the result
        if matched_diseases:
            result = []
            for disease in matched_diseases:
                result.append(f"{disease['name']} (Commonness: {disease['commonness']:.2f}%) - {disease['category']} Category")
            return result
        else:
            return []

    def clear_input(self):
        self.symptom_entry.delete(0, tk.END)
        self.severity_entry.delete(0, tk.END)


if __name__ == "__main__":
    root = tk.Tk()
    app = SymptomCheckerApp(root)
    root.mainloop()

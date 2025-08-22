# Problems in petroleum engineering

import math

# ---------- Base Class ----------
class PetroleumFormula:
    def __init__(self, name):
        self.name = name

    def solve(self):
        raise NotImplementedError("This method must be overridden in subclasses")


# ---------- Derived Classes ----------
class HydrostaticPressure(PetroleumFormula):
    def __init__(self):
        super().__init__("Hydrostatic Pressure")

    def solve(self):
        try:
            rho = float(input("Enter fluid density (kg/m^3): "))
            h = float(input("Enter depth (m): "))
            g = 9.81
            pressure = rho * g * h / 100000
            print(f"[{self.name}] = {pressure:.2f} bar")
        except ValueError:
            print("Invalid input. Please enter numbers only.")


class GasCompressibility(PetroleumFormula):
    def __init__(self):
        super().__init__("Gas Compressibility Factor (Z)")

    def solve(self):
        try:
            ppr = float(input("Enter pseudo-reduced pressure (Ppr): "))
            tpr = float(input("Enter pseudo-reduced temperature (Tpr): "))
            z = 1 + (ppr * (0.27 / (tpr * 10)))  # Simplified estimate
            print(f"[{self.name}] = {z:.3f}")
        except ValueError:
            print("Invalid input.")


class APIGravity(PetroleumFormula):
    def __init__(self):
        super().__init__("API to Specific Gravity")

    def solve(self):
        try:
            api = float(input("Enter API gravity: "))
            sg = 141.5 / (api + 131.5)
            print(f"[{self.name}] = {sg:.4f}")
        except ValueError:
            print("Invalid input.")


class OilInPlace(PetroleumFormula):
    def __init__(self):
        super().__init__("Original Oil in Place (OOIP)")

    def solve(self):
        try:
            area = float(input("Enter reservoir area (acres): "))
            h = float(input("Enter average thickness (ft): "))
            phi = float(input("Enter porosity (fraction): "))
            sw = float(input("Enter water saturation (fraction): "))
            Boi = float(input("Enter oil formation volume factor (bbl/STB): "))
            N = 7758 * area * h * phi * (1 - sw) / Boi
            print(f"[{self.name}] = {N:.2e} STB")
        except ValueError:
            print("Invalid input.")


class DarcysLaw(PetroleumFormula):
    def __init__(self):
        super().__init__("Darcy's Law Flow Rate")

    def solve(self):
        try:
            k = float(input("Enter permeability (mD): "))
            A = float(input("Enter cross-sectional area (ft^2): "))
            dp = float(input("Enter pressure drop Δp (psi): "))
            mu = float(input("Enter viscosity (cp): "))
            L = float(input("Enter reservoir length (ft): "))
            q = (0.001127 * k * A * dp) / (mu * L)  # STB/day
            print(f"[{self.name}] = {q:.2f} STB/day")
        except ValueError:
            print("Invalid input.")


class GasDensity(PetroleumFormula):
    def __init__(self):
        super().__init__("Gas Density (Real Gas Law)")

    def solve(self):
        try:
            p = float(input("Enter pressure (psia): "))
            T = float(input("Enter temperature (R): "))
            z = float(input("Enter gas Z factor: "))
            M = float(input("Enter gas molecular weight: "))
            R = 10.73
            rho = (p * M) / (z * R * T)  # lb/ft³
            print(f"[{self.name}] = {rho:.3f} lb/ft³")
        except ValueError:
            print("Invalid input.")


# ---------- Polymorphism Example ----------
def run_formula(formula: PetroleumFormula):
    """Polymorphic method: can take any formula object and solve it"""
    formula.solve()


# ---------- Main Program ----------
def main():
    formulas = [
        HydrostaticPressure(),
        GasCompressibility(),
        APIGravity(),
        OilInPlace(),
        DarcysLaw(),
        GasDensity()
    ]

    while True:
        print("\n--- Petroleum Engineering Formula Solver ---")
        for i, f in enumerate(formulas, 1):
            print(f"{i}. {f.name}")
        print("0. Exit")

        try:
            choice = int(input("Select a problem (0-6): "))
            if choice == 0:
                print("Exiting program. Goodbye!")
                break
            elif 1 <= choice <= len(formulas):
                run_formula(formulas[choice - 1])  # Polymorphism in action
            else:
                print("Invalid choice. Try again.")
        except ValueError:
            print("Please enter a valid number.")


if __name__ == "__main__":
    main()



import numpy as np
import matplotlib.pyplot as plt

while True:
    try:
        # Solicitud de datos
        Cuerda = float(input("Digite la longitud de la cuerda (m): "))
        Altura = float(input("Digite la altura del punto de suspensión (m): "))
        angulos_str = input("Digite los ángulos iniciales en grados (separados por comas): ")
        angulos = [float(a.strip()) for a in angulos_str.split(",")]

        g = 9.81  # Aceleración de la gravedad (m/s²)

        alcances_max = []  # Para guardar el alcance máximo de cada ángulo

        for Angulo in angulos:
            theta0 = np.deg2rad(Angulo)
            theta = np.linspace(0, theta0, 200)

            # Ecuación del alcance R(θ)
            R = (2 * Cuerda * (np.cos(theta) - np.cos(theta0)) * np.cos(theta) *
                (np.sin(theta) + np.sqrt(np.sin(theta)**2 +
                (Altura + Cuerda * (1 - np.cos(theta))) / (Cuerda * (np.cos(theta) - np.cos(theta0))))) +
                Cuerda * np.sin(theta))

            # Guardamos el valor máximo del alcance para ese ángulo
            R_max = np.nanmax(R)  # por si hay valores no válidos
            alcances_max.append(R_max)

            # Calcular θ_m
            a = (Altura + Cuerda*(1 - 2*np.cos(theta0))) / Cuerda
            b = 0
            c = -(Altura + Cuerda*(1 - np.cos(theta0))) / Cuerda

            coef = [1, a, b, c]
            raices = np.roots(coef)
            x_real = np.real(raices[np.isreal(raices)])[0]
            theta_m = np.arccos(x_real)

            print(f"Ángulo inicial {Angulo}° → θ_m = {np.degrees(theta_m):.2f}° | Alcance máximo ≈ {R_max:.2f} m")

        # 🔹 Gráfico de barras
        plt.figure(figsize=(8, 5))
        plt.bar([str(a) + "°" for a in angulos], alcances_max, color='skyblue', edgecolor='black')
        plt.xlabel('Ángulo inicial (°)')
        plt.ylabel('Alcance máximo (m)')
        plt.title('Alcance máximo del salto de Tarzán para distintos ángulos')
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()

    except ValueError:
        print("Entrada inválida. Por favor, digite números válidos.")


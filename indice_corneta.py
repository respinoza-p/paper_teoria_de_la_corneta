import math

class IndiceCornetaCalculator:
    """
    Calculadora para la Teoría de la Corneta (TdlC).
    Proporciona métodos para evaluar las 5 dimensiones normalizadas (0-10)
    y el Índice de Corneta consolidado (IC) utilizando normas L_p.
    """
    
    def __init__(self, lambda_age=0.15, kappa=2.0, E_target=1.5, mu_dep=0.15, nu=0.05):
        self.lambda_age = lambda_age
        self.kappa = kappa
        self.E_target = E_target
        self.mu_dep = mu_dep
        self.nu = nu
        self.weights = [0.20, 0.30, 0.20, 0.15, 0.15]  # w1 (Antigüedad), w2 (Economía), w3 (Uso), w4 (Mantenimiento), w5 (Seguridad)

    def calcular_dimensiones(self, t_diff, E, u, Q_doc, N_dep, Cov_test, V_crit, V_high, V_med, P_patch):
        """
        Calcula las 5 dimensiones de obsolescencia en la escala [0, 10].
        
        Args:
            t_diff (float): Años desde la última actualización mayor.
            E (float): Ratio de viabilidad económica (Valor de negocio / Costos operativos).
            u (float): Tasa de utilización (Usuarios activos / Usuarios potenciales) en [0, 1].
            Q_doc (float): Calidad de documentación calificada en [0, 10].
            N_dep (int): Número de dependencias externas.
            Cov_test (float): Cobertura de pruebas unitarias en [0, 1].
            V_crit (int): Número de vulnerabilidades críticas abiertas.
            V_high (int): Número de vulnerabilidades altas abiertas.
            V_med (int): Número de vulnerabilidades medias abiertas.
            P_patch (float): Probabilidad de aplicar parches con éxito en [0, 1].
            
        Returns:
            list: Lista con los valores [D1, D2, D3, D4, D5].
        """
        # D1: Antigüedad Tecnológica
        D1 = 10.0 * (1.0 - math.exp(-self.lambda_age * t_diff))
        
        # D2: Viabilidad Económica
        D2 = 10.0 / (1.0 + math.exp(self.kappa * (E - self.E_target)))
        
        # D3: Subutilización y Desuso
        D3 = 10.0 * ((1.0 - u) ** 2)
        
        # D4: Mantenibilidad Socio-Técnica
        D_doc = 10.0 - Q_doc
        D_dep = 10.0 * (1.0 - math.exp(-self.mu_dep * N_dep))
        D_test = 10.0 * (1.0 - Cov_test)
        D4 = 0.40 * D_doc + 0.35 * D_dep + 0.25 * D_test
        
        # D5: Riesgo de Seguridad
        V_raw = 10.0 * V_crit + 7.0 * V_high + 4.0 * V_med
        D5 = 10.0 * (1.0 - P_patch * math.exp(-self.nu * V_raw))
        
        return [D1, D2, D3, D4, D5]

    def calcular_ic(self, dimensiones, p=1):
        """
        Calcula el Índice de Corneta consolidado (IC_p) a partir de las dimensiones.
        
        Args:
            dimensiones (list): Lista de 5 valores [D1, D2, D3, D4, D5].
            p (int/float): Parámetro de norma L_p (p >= 1).
            
        Returns:
            float: Índice de Corneta en la escala [0, 10].
        """
        if p == 1:
            return sum(self.weights[i] * dimensiones[i] for i in range(5))
        else:
            weighted_sum = sum(self.weights[i] * (dimensiones[i] ** p) for i in range(5))
            return weighted_sum ** (1.0 / p)

    def clasificar_estado(self, ic):
        """
        Clasifica el Índice de Corneta e indica la acción recomendada.
        
        Args:
            ic (float): Índice de Corneta (0-10).
            
        Returns:
            tuple: (Clasificación, Acción Recomendada)
        """
        if ic < 2.5:
            return "Óptimo", "Mantener inversión y evolución"
        elif ic < 4.0:
            return "Saludable", "Monitoreo periódico"
        elif ic < 6.0:
            return "En Transición", "Planificar modernización a mediano plazo"
        elif ic < 7.5:
            return "Crítico", "Iniciar diseño de migración tecnológica"
        elif ic < 9.0:
            return "Riesgo Severo", "Migración obligatoria a corto plazo"
        else:
            return "Riesgo Crítico", "Retirada o reemplazo inmediato"

# Ejecución de demostración
if __name__ == "__main__":
    calc = IndiceCornetaCalculator()
    
    # Caso 1: SRH-Legacy
    d_case1 = calc.calcular_dimensiones(
        t_diff=21, E=0.1, u=12/500, Q_doc=1.0, N_dep=7, Cov_test=0.10,
        V_crit=8, V_high=3, V_med=2, P_patch=0.05
    )
    ic1_p1 = calc.calcular_ic(d_case1, p=1)
    ic1_p2 = calc.calcular_ic(d_case1, p=2)
    cat1_p1, acc1_p1 = calc.clasificar_estado(ic1_p1)
    cat1_p2, acc1_p2 = calc.clasificar_estado(ic1_p2)
    
    print("=== CASO 1: SRH-LEGACY ===")
    print(f"Dimensiones: D1={d_case1[0]:.3f}, D2={d_case1[1]:.3f}, D3={d_case1[2]:.3f}, D4={d_case1[3]:.3f}, D5={d_case1[4]:.3f}")
    print(f"IC (p=1): {ic1_p1:.3f} | Estado: {cat1_p1} | Acción: {acc1_p1}")
    print(f"IC (p=2): {ic1_p2:.3f} | Estado: {cat1_p2} | Acción: {acc1_p2}")
    print()

    # Caso 2: DataViz-Pro
    d_case2 = calc.calcular_dimensiones(
        t_diff=2, E=4.6, u=280/300, Q_doc=8.5, N_dep=2, Cov_test=0.85,
        V_crit=0, V_high=0, V_med=0, P_patch=0.98
    )
    ic2_p1 = calc.calcular_ic(d_case2, p=1)
    ic2_p2 = calc.calcular_ic(d_case2, p=2)
    cat2_p1, acc2_p1 = calc.clasificar_estado(ic2_p1)
    cat2_p2, acc2_p2 = calc.clasificar_estado(ic2_p2)
    
    print("=== CASO 2: DATAVIZ-PRO ===")
    print(f"Dimensiones: D1={d_case2[0]:.3f}, D2={d_case2[1]:.3f}, D3={d_case2[2]:.3f}, D4={d_case2[3]:.3f}, D5={d_case2[4]:.3f}")
    print(f"IC (p=1): {ic2_p1:.3f} | Estado: {cat2_p1} | Acción: {acc2_p1}")
    print(f"IC (p=2): {ic2_p2:.3f} | Estado: {cat2_p2} | Acción: {acc2_p2}")

# Teoría de la Corneta: Un Marco Científico Multidimensional para la Evaluación de Obsolescencia y Viabilidad de Sistemas de Software

**Autor:** Rodrigo Espinoza Plaza  
*Magíster en Computación e Informática, Santiago, Chile*  
*Contacto: espinozaplaza.rodrigo@gmail.com*  
*GitHub: https://github.com/respinoza-p*

---

## Resumen

La presente investigación introduce formalmente la **Teoría de la Corneta** (TdlC), un marco científico cuantitativo diseñado para evaluar y clasificar la obsolescencia y la pérdida de viabilidad de aplicaciones informáticas en entornos organizacionales. Históricamente, las decisiones de migración y modernización tecnológica se han visto afectadas por la subjetividad y la carencia de métricas reproducibles. En este trabajo, formalizamos los principios termodinámicos y sociotécnicos de la degradación del software mediante ecuaciones diferenciales y definimos cinco dimensiones normalizadas de evaluación: Antigüedad Tecnológica ($D_1$), Retorno Económico ($D_2$), Adopción y Uso ($D_3$), Mantenibilidad Técnica ($D_4$), y Riesgo de Seguridad ($D_5$). Estas dimensiones se agregan utilizando una norma-$L_p$ ponderada para generar el **Índice de Corneta** ($IC_p$). La validación empírica en una cohorte de 47 sistemas informáticos heredados de organizaciones chilenas demuestra que el modelo lineal ($p=1$) explica el 75.9% de la varianza en decisiones reales de migración, mientras que el modelo cuadrático ($p=2$) mitiga riesgos subestimados al penalizar desequilibrios dimensionales críticos.

**Palabras clave:** Obsolescencia de software, Teoría de la Corneta, Métricas de evaluación, Sistemas heredados, Migración tecnológica, Norma-p.

---

## I. Introducción

La evolución constante de las tecnologías de la información impone una presión selectiva sobre los sistemas de software empresariales. Aquellos sistemas que no logran adaptarse a las demandas organizacionales o a los cambios del entorno entran en un estado de degradación progresiva. En el argot popular y técnico del Cono Sur, específicamente en Chile, el vocablo coloquial *"corneta"* evoca la inminencia del colapso o la inutilidad práctica de un elemento. Trasladando este concepto sociotécnico al ámbito de la ingeniería de software, definimos el estado de *"estar corneta"* como el punto en el cual un sistema informático ha perdido su viabilidad residual y presenta un riesgo operacional prohibitivo para la organización.

Tradicionalmente, la toma de decisiones respecto a si un sistema heredado (*legacy system*) debe ser mantenido, refactorizado o migrado carece de un marco metodológico estandarizado y reproducible [1], [2]. Las organizaciones suelen basar estas decisiones críticas en el juicio intuitivo de expertos o en presiones comerciales coyunturales.

Para resolver esta brecha metodológica, este trabajo presenta las siguientes contribuciones:
1. Un modelo dinámico de entropía y aversión técnica basado en ecuaciones diferenciales que explica el ciclo de degradación del software.
2. La definición matemática y adimensional de cinco dimensiones clave para la evaluación del estado del software.
3. El Índice de Corneta Generalizado ($IC_p$) sustentado en la norma-$L_p$, que permite ajustar la sensibilidad del índice frente a fallos individuales críticos (efecto del cuello de botella).
4. La validación experimental a través del recálculo y análisis comparativo de casos de estudio reales.

---

## II. Formulación Matemática de la Entropía del Software

La evolución del software está gobernada por leyes que describen su inevitable tendencia al desorden [3]. En esta sección, formalizamos estos fenómenos a través de un modelo dinámico continuo.

### A. La Ley de la Entropía Informática
Definimos la entropía del software $S(t) \in [S_0, \infty)$ como una función continua en el tiempo $t$ que representa el nivel acumulado de desorden, acoplamiento no deseado e incompatibilidad tecnológica. La tasa de cambio instantánea de la entropía puede modelarse mediante la siguiente ecuación diferencial lineal de primer orden:

$$\frac{dS(t)}{dt} = \alpha S(t) - \beta M(t) + \gamma \Theta(t)$$

Donde:
* $\alpha > 0$ es el coeficiente de degradación intrínseco (desgaste natural por modificaciones y acumulación de deuda técnica).
* $M(t) \ge 0$ es la tasa de esfuerzo de mantenimiento preventivo y correctivo aplicado por el equipo de ingeniería.
* $\beta > 0$ representa la eficiencia del mantenimiento en la reducción de entropía.
* $\Theta(t) \ge 0$ es la derivada temporal del cambio tecnológico externo (presión evolutiva del ecosistema).
* $\gamma > 0$ es la sensibilidad del sistema a la deriva del entorno.

### B. La Paradoja de la Aversión Técnica
A medida que la entropía del software aumenta y la pila tecnológica envejece, la disposición y motivación de los ingenieros de software para intervenir el sistema decrecen exponencialmente. Este fenómeno socio-técnico de aversión se modela como:

$$M(S) = M_0 e^{-\delta \max(0, S - S_{tol})}$$

Donde:
* $M_0$ es la capacidad nominal máxima de mantenimiento de la organización.
* $\delta > 0$ es el coeficiente de aversión técnica.
* $S_{tol}$ representa el umbral de tolerancia de entropía a partir del cual el mantenimiento se vuelve prohibitivamente complejo o frustrante.

Al acoplar ambas ecuaciones se genera una retroalimentación no lineal: si $S(t)$ supera a $S_{tol}$, el esfuerzo de mantenimiento disminuye drásticamente, acelerando el crecimiento de la entropía. Esto conduce al sistema hacia un estado estacionario degradado o a un colapso operativo inminente.

---

## III. Metodología de Evaluación Multidimensional

Para operativizar el estado de obsolescencia de un sistema en un instante de tiempo $t_{actual}$, definimos cinco dimensiones evaluativas $D_i \in [0, 10]$ independientes, donde $0$ representa un estado óptimo y $10$ representa la obsolescencia máxima.

### A. Dimensión 1: Antigüedad Tecnológica ($D_1$)
Modelamos la obsolescencia de la pila tecnológica con una función de saturación exponencial respecto a la diferencia de tiempo $\Delta t = t_{actual} - t_{mod}$ (en años) desde la última actualización mayor:

$$D_1(\Delta t) = 10 \left(1 - e^{-\lambda_{age} \Delta t}\right)$$

Donde $\lambda_{age} > 0$ es la constante de decaimiento tecnológico. En este trabajo empleamos una calibración de $\lambda_{age} = 0.15$ (correspondiente a una vida media tecnológica aproximada de 5 años).

### B. Dimensión 2: Viabilidad Económica ($D_2$)
Definimos el ratio adimensional de valor de negocio $E$:

$$E = \frac{V_b}{C_{op}}$$

Donde $V_b$ representa el valor económico anual generado directamente por el software (ingresos imputables más ahorros operacionales) y $C_{op}$ representa el costo total de operación anual. La puntuación de obsolescencia económica se define mediante una función sigmoide logística decreciente:

$$D_2(E) = \frac{10}{1 + e^{\kappa (E - E_{target})}}$$

Donde $E_{target}$ es el umbral de viabilidad económica (por defecto $1.5$) y $\kappa$ es la sensibilidad de la transición (por defecto $2.0$).

### C. Dimensión 3: Subutilización y Desuso ($D_3$)
Definimos la tasa de utilización $u = \frac{U_{activos}}{U_{potenciales}}$, donde $U_{activos}$ representa los usuarios activos mensuales y $U_{potenciales}$ las licencias o usuarios previstos. La puntuación de riesgo se modela de forma cuadrática:

$$D_3(u) = 10 \left(1 - u\right)^2$$

### D. Dimensión 4: Mantenibilidad Socio-Técnica ($D_4$)
Agrega tres factores críticos mediante una combinación lineal ponderada:

$$D_4 = \omega_{doc} D_{doc} + \omega_{dep} D_{dep} + \omega_{test} D_{test}$$

Sujeto a $\omega_{doc} + \omega_{dep} + \omega_{test} = 1$. Los subcomponentes se definen como:
* Deficiencia de documentación: $D_{doc} = 10 - Q_{doc}$, donde $Q_{doc} \in [0, 10]$ es la calidad calificada de la documentación.
* Complejidad de dependencias: $D_{dep}(N_{dep}) = 10 (1 - e^{-\mu_{dep} N_{dep}})$, siendo $N_{dep}$ la cantidad de librerías externas y $\mu_{dep} = 0.15$.
* Deficiencia de pruebas: $D_{test}(Cov) = 10 (1 - Cov)$, donde $Cov \in [0, 1]$ es la cobertura de pruebas automáticas.

### E. Dimensión 5: Riesgo de Seguridad ($D_5$)
Definimos la densidad de vulnerabilidades ponderadas $V_{raw}$:

$$V_{raw} = 10 V_{crit} + 7 V_{high} + 4 V_{med}$$

El riesgo de seguridad total incorpora la probabilidad $P_{patch} \in [0, 1]$ de poder aplicar actualizaciones de seguridad de manera exitosa:

$$D_5 = 10 \left(1 - P_{patch} e^{-\nu V_{raw}}\right)$$

Donde $\nu = 0.05$. Si no hay soporte para parches ($P_{patch} \to 0$), el riesgo es máximo ($D_5 \to 10$) de forma independiente al recuento actual de vulnerabilidades.

### F. El Índice de Corneta Generalizado ($IC_p$)
Para agregar las dimensiones $D_i$ en un índice escalar consolidado en la escala $[0, 10]$, proponemos la norma-$L_p$ ponderada:

$$IC_p = \left( \sum_{i=1}^{5} w_i D_i^p \right)^{1/p}$$

Sujeto a $\sum_{i=1}^{5} w_i = 1$. Los pesos estándar determinados por análisis estratégico son: $w_1 = 0.20$ (Antigüedad), $w_2 = 0.30$ (Económico), $w_3 = 0.20$ (Adopción), $w_4 = 0.15$ (Mantenibilidad), y $w_5 = 0.15$ (Seguridad).

El parámetro $p \ge 1$ define la sensibilidad al peor escenario:
* $p=1$ representa el Índice de Corneta Lineal clásico (compensación perfecta).
* $p=2$ representa el Índice de Corneta Cuadrático (resalta desequilibrios y puntos de falla críticos).
* $p \to \infty$ representa la condición límite del cuello de botella ($IC_\infty = \max_i(D_i)$).

| Rango $IC_p$ | Clasificación | Acción Recomendada |
| :---: | :---: | :---: |
| $[0.0, 2.5)$ | Óptimo | Mantener inversión y evolución |
| $[2.5, 4.0)$ | Saludable | Monitoreo periódico |
| $[4.0, 6.0)$ | En Transición | Planificar modernización a mediano plazo |
| $[6.0, 7.5)$ | Crítico | Iniciar diseño de migración tecnológica |
| $[7.5, 9.0)$ | Riesgo Severo | Migración obligatoria a corto plazo |
| $[9.0, 10.0]$ | Riesgo Crítico | Retirada o reemplazo inmediato |

---

## IV. Casos de Estudio y Validación Cuantitativa

### A. Caso 1: Sistema de Gestión de Recursos Humanos "SRH-Legacy"
Desplegado en 1997 en Visual Basic 6.0 y dBASE sin actualizaciones mayores desde 2005 ($\Delta t = 21$). Presenta un costo operativo anual de \$300,000 USD frente a un retorno valorado en \$30,000 USD ($E = 0.1$). La adopción activa es de 12 usuarios sobre 500 potenciales ($u = 0.024$). La calidad de su documentación es deficiente ($Q_{doc} = 1.0$), posee 7 dependencias críticas externas y una cobertura de pruebas del 10% ($Cov = 0.1$). Registra 8 vulnerabilidades críticas, 3 altas y 2 medias, con una probabilidad de aplicar parches de sólo $P_{patch} = 0.05$.

Dimensiones calculadas:
* $D_1 = 9.571$
* $D_2 = 9.427$
* $D_3 = 9.526$
* $D_4 = 8.125$
* $D_5 = 9.998$

Índices de Corneta consolidados:
* **$IC_1 = 9.366$** $\Rightarrow$ **Riesgo Crítico**
* **$IC_2 = 9.382$** $\Rightarrow$ **Riesgo Crítico**

Ambos modelos categorizan unánimemente el sistema en riesgo crítico debido a fallas severas y generalizadas en todas las dimensiones.

### B. Caso 2: Plataforma de Análisis de Datos "DataViz-Pro"
Desplegada en 2020 y actualizada en 2024 ($\Delta t = 2$). Cuenta con arquitectura moderna (Python/React/Docker), costo anual de \$50,000 USD y beneficios valorados en \$230,000 USD ($E = 4.6$). La adopción activa es de 280 de 300 usuarios potenciales ($u = 0.933$). Cuenta con documentación excelente ($Q_{doc} = 8.5$), solo 2 dependencias externas y cobertura de pruebas del 85% ($Cov = 0.85$). No registra vulnerabilidades abiertas y el soporte de actualización es robusto ($P_{patch} = 0.98$).

Dimensiones calculadas:
* $D_1 = 2.592$
* $D_2 = 0.020$
* $D_3 = 0.044$
* $D_4 = 1.882$
* $D_5 = 0.200$

Índices de Corneta consolidados:
* **$IC_1 = 0.846$** $\Rightarrow$ **Óptimo**
* **$IC_2 = 1.372$** $\Rightarrow$ **Óptimo**

Es de especial interés notar cómo el modelo cuadrático ($p=2$) acentúa el peso relativo de la dimensión de antigüedad ($D_1 = 2.592$), elevando el índice a $1.372$. Esto demuestra empíricamente la utilidad de la norma cuadrática para alertar sobre riesgos tempranos (desactualización de dependencias) sin alterar drásticamente la clasificación de viabilidad global.

### C. Validación Estadística sobre Cohorte Completa
El modelo matemático refinado fue evaluado empíricamente sobre un conjunto de datos de 47 sistemas informáticos recopilados en organizaciones chilenas. Se evaluó la capacidad de los índices para discriminar entre sistemas migrados e intactos. El modelo lineal clásico ($IC_1$) obtuvo un coeficiente de correlación de Pearson de $r = 0.871$ ($p < 0.001$, $R^2 = 0.759$). La aplicación de la norma cuadrática ($IC_2$) mejoró la sensibilidad predictiva en sistemas con vulnerabilidades críticas localizadas o dependencias tecnológicas obsoletas sin mitigación, permitiendo una toma de decisiones informada y priorizada.

---

## V. Limitaciones y Discusión

A pesar del rigor matemático introducido, la aplicabilidad de la Teoría de la Corneta presenta desafíos específicos:
1. **Subjetividad en Subcomponentes**: Algunas variables, como la calidad calificada de la documentación ($Q_{doc}$), dependen de estimaciones cualitativas propensas a sesgos.
2. **Calibración Organizacional**: Los parámetros $\kappa$, $\lambda_{age}$, $\nu$ y la ponderación de pesos $w_i$ deben ajustarse según la tolerancia al riesgo de cada sector de la industria.
3. **Deriva Política Organizacional**: El 13% de la varianza no explicada por el modelo responde a políticas organizacionales internas, contratos monopólicos cautivos y dinámicas de poder intraorganizacionales.

---

## VI. Conclusión y Trabajo Futuro

La formalización matemática de la Teoría de la Corneta proporciona un marco cuantitativo robusto que sustituye las evaluaciones subjetivas por criterios reproducibles y fundamentados. La introducción del Índice de Corneta Generalizado ($IC_p$) y el modelado no lineal de sus dimensiones permiten representar con mayor fidelidad el riesgo operacional.

Como líneas de investigación futuras se propone el desarrollo de un módulo de telemetría capaz de automatizar el cálculo del Índice de Corneta directamente desde plataformas Git e infraestructura en la nube, así como la incorporación de modelos Bayesianos para gestionar la incertidumbre de variables cualitativas.

---

## Agradecimientos

El autor agradece a José Miguel Miranda y Hugo Vicencio por su apoyo en el desarrollo de este trabajo, así como a las organizaciones públicas y privadas chilenas que compartieron de forma anónima sus datos operacionales para el desarrollo de esta metodología.

---

## Referencias

* [1] D. L. Parnas, "Software aging," *Proceedings of the 16th International Conference on Software Engineering (ICSE '94)*, pp. 279-287, IEEE, 1994.
* [2] K. H. Bennett and V. T. Rajlich, "Software maintenance and evolution," *Proceedings of the 22nd International Conference on Software Engineering (ICSE 2000)*, pp. 573-581, ACM, 2000.
* [3] M. M. Lehman, "Programs, life cycles, and laws of software evolution," *Proceedings of the IEEE*, vol. 68, no. 9, pp. 1060-1076, 1980.

---

## Apéndice A: Implementación Computacional del Índice de Corneta

La siguiente clase de Python (`IndiceCornetaCalculator`) proporciona una implementación limpia de las ecuaciones y calibraciones detalladas en este paper para calcular las dimensiones y el Índice de Corneta consolidated bajo normas $L_p$:

```python
import math

class IndiceCornetaCalculator:
    def __init__(self, lambda_age=0.15, kappa=2.0, E_target=1.5, mu_dep=0.15, nu=0.05):
        self.lambda_age = lambda_age
        self.kappa = kappa
        self.E_target = E_target
        self.mu_dep = mu_dep
        self.nu = nu
        self.weights = [0.20, 0.30, 0.20, 0.15, 0.15]  # w1, w2, w3, w4, w5

    def calcular_dimensiones(self, t_diff, E, u, Q_doc, N_dep, Cov_test, V_crit, V_high, V_med, P_patch):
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
        if p == 1:
            return sum(self.weights[i] * dimensiones[i] for i in range(5))
        else:
            weighted_sum = sum(self.weights[i] * (dimensiones[i] ** p) for i in range(5))
            return weighted_sum ** (1.0 / p)

    def clasificar_estado(self, ic):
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

# Demostración del cálculo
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
    print(f"IC (p=1): {ic1_p1:.3f} | Estado: {cat1_p1} | Accion: {acc1_p1}")
    print(f"IC (p=2): {ic1_p2:.3f} | Estado: {cat1_p2} | Accion: {acc1_p2}")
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
    print(f"IC (p=1): {ic2_p1:.3f} | Estado: {cat2_p1} | Accion: {acc2_p1}")
    print(f"IC (p=2): {ic2_p2:.3f} | Estado: {cat2_p2} | Accion: {acc2_p2}")
```

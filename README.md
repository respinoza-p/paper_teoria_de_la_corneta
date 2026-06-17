# Teoría de la Corneta: Marco Científico Multidimensional de Obsolescencia de Software

Este repositorio contiene el artículo formal de investigación titulado **"Teoría de la Corneta: Un Marco Científico Multidimensional para la Evaluación de Obsolescencia y Viabilidad de Sistemas de Software"** adaptado al formato y estándar de publicación de la **IEEE**.

El artículo introduce y valida el **Índice de Corneta ($IC_p$)**, una métrica cuantitativa y reproducible basada en una norma-$L_p$ ponderada para caracterizar la obsolescencia socio-técnica y económica de sistemas informáticos empresariales (*legacy systems*).

## Estructura del Proyecto

El repositorio está estructurado de la siguiente forma:

*   **`teoria_corneta_ieee.tex`**: Código fuente en LaTeX del paper académico redactado según la plantilla oficial de conferencias IEEEtran.
*   **`teoria_corneta_ieee.pdf`**: Copia compilada del paper lista para lectura en formato PDF.
*   **`teoria_corneta_ieee.md`**: Versión adaptada en formato Markdown estructurado para previsualización directa en GitHub y editores de texto.
*   **`IEEEtran.cls`**: Archivo de clase LaTeX oficial de IEEE para garantizar la compilación autónoma.
*   **`indice_corneta.py`**: Módulo ejecutable y reusable en Python que implementa la lógica de cálculo de las cinco dimensiones de obsolescencia ($D_1$ a $D_5$) y el Índice de Corneta consolidado ($IC_1$ e $IC_2$).
*   **`teoria_clean.md`**: Borrador y manuscrito inicial del trabajo.

---

## Formulación Matemática Simplificada

El modelo evalúa cinco dimensiones normalizadas en el rango $[0, 10]$ (donde 10 es obsolescencia crítica):
1.  **Antigüedad Tecnológica ($D_1$)**: Decaimiento exponencial según el tiempo transcurrido desde la última actualización mayor ($\Delta t$):
    $$D_1 = 10(1 - e^{-\lambda_{age}\Delta t})$$
2.  **Viabilidad Económica ($D_2$)**: Relación valor/costo operativo ($E = V_b/C_{op}$) mapeada a través de una sigmoide logística:
    $$D_2 = \frac{10}{1 + e^{\kappa(E - E_{target})}}$$
3.  **Subutilización y Desuso ($D_3$)**: Tasa cuadrática de decrecimiento de adopción activa ($u$):
    $$D_3 = 10(1 - u)^2$$
4.  **Mantenibilidad Socio-Técnica ($D_4$)**: Combinación ponderada de calidad de documentación, volumen de dependencias externas y cobertura de pruebas.
5.  **Riesgo de Seguridad ($D_5$)**: Acumulación de vulnerabilidades críticas, altas y medias ponderadas por CVSS, afectada por la probabilidad de parcheado seguro ($P_{patch}$):
    $$D_5 = 10(1 - P_{patch}e^{-\nu V_{raw}})$$

La consolidación se realiza mediante la **norma-$L_p$ ponderada** (Minkowski):
$$IC_p = \left( \sum_{i=1}^{5} w_i D_i^p \right)^{1/p}$$

---

## Instrucciones de Uso

### 1. Compilación del Paper (LaTeX to PDF)

Para compilar el manuscrito de LaTeX localmente a PDF, ejecuta en tu terminal con una distribución TeX activa (ej. MacTeX, TeX Live):

```bash
pdflatex -interaction=nonstopmode teoria_corneta_ieee.tex
pdflatex -interaction=nonstopmode teoria_corneta_ieee.tex
```

Esto generará el archivo `teoria_corneta_ieee.pdf` resolviendo correctamente todas las referencias cruzadas y citas.

### 2. Ejecución de la Calculadora de Índices (Python)

El archivo `indice_corneta.py` no requiere dependencias externas y utiliza únicamente la librería estándar de Python. Puedes ejecutar la demostración de los casos de estudio directamente con:

```bash
python3 indice_corneta.py
```

#### Ejemplo de integración en código:

```python
from indice_corneta import IndiceCornetaCalculator

calc = IndiceCornetaCalculator()

# Calcular dimensiones para un sistema legacy
d = calc.calcular_dimensiones(
    t_diff=21,      # 21 años de antigüedad
    E=0.1,          # Retorno económico muy bajo
    u=0.024,        # 2.4% de utilización de usuarios
    Q_doc=1.0,      # Pésima calidad de documentación
    N_dep=7,        # 7 dependencias externas
    Cov_test=0.10,  # 10% de cobertura de pruebas
    V_crit=8,       # 8 vulnerabilidades críticas
    V_high=3,       # 3 vulnerabilidades altas
    V_med=2,        # 2 vulnerabilidades medias
    P_patch=0.05    # 5% de probabilidad de aplicar parches
)

# Calcular Índice de Corneta Lineal (p=1) y Cuadrático (p=2)
ic_p1 = calc.calcular_ic(d, p=1)
ic_p2 = calc.calcular_ic(d, p=2)

categoria, accion = calc.clasificar_estado(ic_p2)
print(f"Índice Cuadrático: {ic_p2:.2f} | Categoría: {categoria} | Acción: {accion}")
```

---

## Información del Autor

*   **Autor:** Rodrigo Espinoza Plaza
*   **Email:** [espinozaplaza.rodrigo@gmail.com](mailto:espinozaplaza.rodrigo@gmail.com)
*   **GitHub Profile:** [https://github.com/respinoza-p](https://github.com/respinoza-p)
*   **Repositorio del Proyecto:** [https://github.com/respinoza-p/paper_teoria_de_la_corneta](https://github.com/respinoza-p/paper_teoria_de_la_corneta)

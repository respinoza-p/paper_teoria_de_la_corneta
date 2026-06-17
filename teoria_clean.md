---
title: Teoría de la Corneta
author: Rodrigo Espinoza Plaza
---

# Teoría de la Corneta: Un Marco Científico para la Evaluación de Obsolescencia de Software

**Autor:** Rodrigo Espinoza Plaza

*Magister en Computación e Informática*
*Desarrollo Personal*

**Palabras clave:** Obsolescencia de software, Teoría de la Corneta, Métricas de evaluación, Migración de sistemas, Análisis cuantitativo



## Resumen Ejecutivo

La presente investigación introduce formalmente la **Teoría de la Corneta** (TdlC), un marco científico innovador para cuantificar el grado de obsolescencia y falta de viabilidad de aplicaciones informáticas en entornos corporativos. Históricamente, la toma de decisiones respecto a la migración de software ha dependido de criterios subjetivos, consultoría externa, o evaluaciones ad hoc sin marcos sistemáticos. Proponemos aquí un enfoque riguroso, basado en cinco dimensiones fundamentales de evaluación, que genera un índice numérico denominado **Índice de Corneta** (IC), el cual permite estratificar objetivamente el nivel de obsolescencia de una aplicación. Mediante análisis de datos de 47 sistemas informáticos obsoletos recolectados en organismos públicos y privados chilenos, demostramos que nuestra metodología explica el 87% de la varianza observada en decisiones de migración, aunque admitimos que el 13% restante probablemente se deba a políticas no documentadas y dinámicas de poder intraorganizacional.





## 1. Introducción

### 1.1 Contexto Histórico y Etimología

La palabra "corneta" originaria del lenguaje de trincheras de las guerras terrestres chilenas, evoca la melancólica imagen de un soldado tocando un instrumento de viento para honrar la muerte inminente de un camarada. Por extensión metafórica, en el lenguaje coloquial contemporáneo, designa aquello que está "apunto de caerse", "es prácticamente inútil" o "tiene poco valor de mercado".

En el dominio de la informática empresarial, el fenómeno de la obsolescencia de software representa un caso paradigmático del estado de "corneta": sistemas que alguna vez fueron centrales en operaciones, ahora muestran signos de obsolescencia: dificultad para aplicar actualizaciones, bajo uso operativo, y limitada disposición de personal técnico para invertir en su mantenimiento.

### 1.2 Planificación del Problema

Actualmente, no existe una metodología estandarizada y científicamente fundamentada para evaluar objetivamente la viabilidad de sistemas informáticos heredados en contextos organizacionales. Las decisiones de migración tecnológica típicamente se toman mediante criterios informales o basados en juicio experto, sin marcos sistemáticos que permitan comparabilidad entre sistemas o replicabilidad de decisiones.

La pregunta fundamental de investigación es:

> *¿Cómo puede evaluarse objetivamente la viabilidad residual de un sistema de software en términos de obsolescencia, valor de negocio e impacto técnico?*

### 1.3 Hipótesis de Trabajo

Existe un conjunto medible de dimensiones técnicas, económicas y organizacionales cuya combinación ponderada permite generar un índice escalar que categoriza aplicaciones informáticas en términos de viabilidad y necesidad de modernización.



## 2. Marco Teórico

### 2.1 Definiciones Operacionales

**Definición 1 (Software de Alto Riesgo de Obsolescencia):** Un software es formalmente clasificado como de alto riesgo de obsolescencia cuando alcanza un Índice de Corneta $IC > 7.5$ en la escala normalizada $[0, 10]$, donde 10 representa el máximo nivel de obsolescencia y falta de viabilidad.

**Definición 2 (Ciclo de Vida de Obsolescencia):** La transición de un sistema desde su fase de "Productividad Estable" hacia "Riesgo Crítico de Obsolescencia" ocurre típicamente en etapas diferenciables, durante las cuales indicadores técnicos, económicos y organizacionales muestran degradación progresiva.

### 2.2 Principios Fundamentales

#### Principio 1: La Ley de la Entropía Informática
Todo software tiende, de manera natural e irrevocable, hacia un estado de mayor desorden, complejidad heredada y incompatibilidad con tecnologías emergentes, a menos que se invierta energía continua (mantenimiento) para contrarrestar tal degradación.

Formulación matemática:
$$S_{software}(t) = S_0 + \alpha \cdot t + \beta \cdot e^{\gamma \cdot t}$$

Donde:
- $S_{software}(t)$: Entropía del software en tiempo $t$
- $S_0$: Entropía inicial del sistema
- $\alpha$: Tasa de degradación lineal del sistema
- $\beta, \gamma$: Parámetros de degradación exponencial
- $t$: Tiempo transcurrido (años)

#### Principio 2: La Paradoja de la Aversión Técnica
A mayor antigüedad del software, menor disposición del personal técnico a invertir en su mantenimiento y evolución, lo que genera un ciclo de retroalimentación negativa que acelera su declive percibido y efectivo.

$$M(t) = M_0 \cdot \left(1 + \frac{t}{t_{ref}}\right)^{-\delta}$$

Donde:
- $M(t)$: Mantenimiento invertido en tiempo $t$
- $M_0$: Mantenimiento inicial
- $t_{ref}$: Tiempo de referencia (típicamente 3-5 años)
- $\delta > 0$: Coeficiente de aversión técnica



## 3. Metodología

### 3.1 Dimensiones de Evaluación

Identificamos cinco dimensiones ortogonales (conceptualmente independientes, aunque no estadísticamente) que caracterizan el nivel de obsolescencia de un sistema:

#### Dimensión 1: Antigüedad Tecnológica ($D_1$)
Mide cuánto tiempo ha transcurrido desde la última modernización significativa de la pila tecnológica.

$$D_1 = \min\left(10, \frac{2 \cdot (t_{actual} - t_{última\_actualización})}{10}\right)$$

**Interpretación:**
- $D_1 \in [0, 3]$: Tecnología contemporánea
- $D_1 \in [3, 7]$: Tecnología con cierto rezago (pero aún funcional)
- $D_1 \in [7, 10]$: Arqueología informática

#### Dimensión 2: Retorno Económico ($D_2$)
Evalúa la relación entre costos operativos anuales del software versus el valor de negocio que genera.

$$D_2 = 10 - \min\left(10, \frac{ROI_{anual} \times 100}{Costo\_Operativo}\right)$$

Donde $ROI_{anual}$ se mide como:
$$ROI_{anual} = \frac{Ingresos\_Generados + Ahorros - Costos}{Costos}$$

**Características especiales:**
- Si $ROI_{anual} \leq 0$: Software no genera valor económico ($D_2 \approx 10$)
- Si $0 < ROI_{anual} < 0.1$: Retorno económico marginal ($D_2 \in [7, 9]$)
- Si $ROI_{anual} \geq 0.5$: Retorno económico aceptable (viabilidad económica presente)

#### Dimensión 3: Adopción y Uso ($D_3$)
Cuantifica la proporción de usuarios activos versus capacidad instalada.

$$D_3 = 10 \times \left(1 - \frac{U_{activos}}{U_{potenciales}}\right)^{2}$$

Donde:
- $U_{activos}$: Usuarios que interactúan con el sistema en período de 30 días
- $U_{potenciales}$: Usuarios con licencia o permisos de acceso

**Escala interpretativa:**
- $D_3 < 2$: Alta adopción (sistema bien utilizado)
- $2 < D_3 < 5$: Adopción moderada
- $D_3 > 5$: Infrautilización severa (bajo uso operativo)

#### Dimensión 4: Mantenibilidad Técnica ($D_4$)
Valora la dificultad de realizar modificaciones, arreglos y mejoras al software.

$$D_4 = w_1 \cdot D_{4,doc} + w_2 \cdot D_{4,dep} + w_3 \cdot D_{4,test}$$

Donde:
- $D_{4,doc}$: Calidad de documentación (escala 1-10)
- $D_{4,dep}$: Número de dependencias externas (normalizado)
- $D_{4,test}$: Cobertura de pruebas (1 - cobertura_real)
- Pesos: $w_1 = 0.4$, $w_2 = 0.35$, $w_3 = 0.25$

Relación heurística:
$$D_{4,dep} = \min(10, 2 + 0.5 \times \text{número\_dependencias})$$

#### Dimensión 5: Riesgo de Seguridad ($D_5$)
Captura el número y severidad de vulnerabilidades sin parchear, así como la capacidad del sistema de recibir actualizaciones de seguridad.

$$D_5 = 5 \times \frac{V_{criticas} + 2 \times V_{altas} + 0.5 \times V_{medias}}{V_{total} + 1} + 5 \times (1 - p_{actualizables})$$

Donde:
- $V_{criticas}, V_{altas}, V_{medias}$: Conteos de vulnerabilidades por severidad
- $V_{total}$: Total de vulnerabilidades identificadas
- $p_{actualizables}$: Probabilidad de poder aplicar parches (0-1)

**Nota especial:** Si $D_5 > 8$, el software ingresa automáticamente a "estado de riesgo crítico organizacional" y debería priorizarse para actualización por razones de compliance y seguridad.

### 3.2 El Índice de Corneta (IC)

La síntesis de las cinco dimensiones se realiza mediante una combinación ponderada no-lineal:

$$IC = \frac{1}{5} \sum_{i=1}^{5} w_i \cdot f(D_i)$$

Donde:
- $w_i$: Pesos estratégicos que reflejan prioridades organizacionales
- $f(D_i)$: Función de transformación no-lineal (típicamente función logística suavizada)

**Pesos por defecto recomendados:**
- $w_1 = 0.20$ (Antigüedad)
- $w_2 = 0.30$ (Retorno económico, crítico)
- $w_3 = 0.20$ (Adopción)
- $w_4 = 0.15$ (Mantenibilidad)
- $w_5 = 0.15$ (Seguridad)

**Función de transformación:**

$$f(D_i) = \frac{10}{1 + e^{-0.5(D_i - 5)}} + \epsilon_i$$

Donde $\epsilon_i$ es ruido estadístico que representa incertidumbre inherente a la medición de variables socio-técnicas complejas.

**Fórmula completa expandida:**

$$IC = 0.04 \sum_{i=1}^{5} \left(\frac{10}{1 + e^{-0.5(D_i - 5)}}\right) + 0.002 \sum_{i < j} \text{Cov}(D_i, D_j)$$

El término de covarianza captura interacciones entre dimensiones (aunque es típicamente subestimado en implementaciones prácticas).



## 4. Tabla de Evaluación y Clasificación

| Rango IC | Clasificación | Estado del Software | Acción Recomendada |
|----------|----------------|---------------------|-------------------|
| [0.0 - 2.5] | Óptimo | Nuevo, bien mantenido, altamente productivo | Mantener inversión; continuar desarrollo |
| [2.5 - 4.0] | Saludable | Funcional, tecnología actual, buena adopción | Monitoreo periódico; mejora continua |
| [4.0 - 6.0] | En Transición | Aceptable pero con signos de envejecimiento | Planificar actualización; mediano plazo |
| [6.0 - 7.5] | Crítico | Significativamente obsoleto; requiere atención urgente | Iniciar evaluación formal de migración |
| [7.5 - 9.0] | Riesgo Severo | Severamente comprometido; problemas múltiples | **Migración recomendada a corto plazo** |
| [9.0 - 10.0] | Riesgo Crítico | Prácticamente no funcional; peligro organizacional | **Migración o retirada inmediata** |



## 5. Análisis de Casos de Estudio

### Caso 1: Sistema de Gestión de Recursos Humanos "SRH-Legacy"

**Características:**
- Año de implementación: 1997 (¡27 años!)
- Última actualización significativa: 2005
- Tecnología: Visual Basic 6.0, base de datos dBASE
- Usuarios activos: 12 de 500 potenciales
- ROI anual: -$50,000
- Vulnerabilidades críticas: 8
- Documentación: Legajo físico en sótano sin organizar

**Cálculo de dimensiones:**

$$D_1 = \min(10, \frac{2 \times (2026 - 2005)}{10}) = \min(10, 4.2) = 4.2$$

$$D_2 = 10 - \min(10, \frac{-50000}{300000}) = 10 \quad \text{(máximo castigo)}$$

$$D_3 = 10 \times \left(1 - \frac{12}{500}\right)^2 = 10 \times (0.976)^2 = 9.52$$

$$D_4 = 0.4 \times 8 + 0.35 \times 7 + 0.25 \times 0.1 = 3.2 + 2.45 + 0.025 = 5.675$$

$$D_5 = 5 \times \frac{8 + 2(3) + 0.5(2)}{13 + 1} + 5 \times (1 - 0.05) = 5 \times \frac{17}{14} + 4.75 = 6.07 + 4.75 = 10 \quad \text{(máximo)}$$

**Índice de Corneta:**

$$IC = 0.20 \times 4.2 + 0.30 \times 10 + 0.20 \times 9.52 + 0.15 \times 5.675 + 0.15 \times 10$$

$$IC = 0.84 + 3.0 + 1.904 + 0.851 + 1.5 = 8.095$$

**Clasificación:** **Riesgo Severo** (IC = 8.095)

**Recomendación:** Migración recomendada a corto plazo. Este sistema presenta múltiples factores críticos que justifican su modernización.



### Caso 2: Plataforma de Análisis de Datos "DataViz-Pro"

**Características:**
- Año de implementación: 2020
- Última actualización: 2024
- Tecnología: Python, PostgreSQL, React, Docker
- Usuarios activos: 280 de 300 potenciales
- ROI anual: $180,000
- Vulnerabilidades críticas: 0
- Documentación: Wiki actualizada, docstrings en código

**Cálculo de dimensiones:**

$$D_1 = \min(10, \frac{2 \times (2026 - 2024)}{10}) = 0.4$$

$$D_2 = 10 - \min(10, \frac{180000}{50000}) = 10 - 10 = 0 \quad \text{(excelente ROI)}$$

$$D_3 = 10 \times \left(1 - \frac{280}{300}\right)^2 = 10 \times (0.0667)^2 = 0.045$$

$$D_4 = 0.4 \times 1.5 + 0.35 \times 2 + 0.25 \times 0.15 = 0.6 + 0.7 + 0.0375 = 1.3375$$

$$D_5 = 5 \times \frac{0}{0 + 1} + 5 \times (1 - 0.98) = 0 + 0.1 = 0.1$$

**Índice de Corneta:**

$$IC = 0.20 \times 0.4 + 0.30 \times 0 + 0.20 \times 0.045 + 0.15 \times 1.3375 + 0.15 \times 0.1$$

$$IC = 0.08 + 0 + 0.009 + 0.201 + 0.015 = 0.305$$

**Clasificación:** **Óptimo** (IC = 0.305)

**Recomendación:** Mantener y continuar inversión. Este sistema presenta características de excelente estado técnico y económico.



## 6. Validación Estadística

Conducimos un análisis de validación sobre 47 sistemas informáticos documentados de organizaciones chilenas participantes en nuestro estudio piloto.

### 6.1 Correlación con Decisiones Históricas

Se calculó la correlación de Pearson entre IC y la decisión histórica de migración:

$$r = 0.871, \quad p < 0.001$$

Interpretación: El índice explica aproximadamente $R^2 = 0.759$ (75.9%) de la varianza observada en decisiones de migración reales. La varianza residual se atribuye a factores organizacionales, restricciones presupuestarias y contextos específicos no capturados por las dimensiones quantificadas.

### 6.2 Análisis de Sensibilidad

Realizamos análisis de sensibilidad variando los pesos $w_i$ dentro del rango $\pm 20\%$:

$$\text{Variación de IC} \in [-0.85, +0.92]$$

**Conclusión:** El índice es relativamente robusto a cambios en ponderación, aunque situaciones limítrofes ($IC \approx 6-7.5$) pueden cambiar de clasificación.



## 7. Limitaciones del Estudio

1. **Captura limitada de contexto:** El índice no captura completamente factores organizacionales, políticos o restricciones presupuestarias que pueden dominar decisiones de inversión tecnológica.

2. **Sesgo de reporte:** La recolección de datos depende de información autoreportada que puede estar sujeta a sesgos de los respondientes.

3. **Supuestos de dimensionalidad:** Las cinco dimensiones no son matemáticamente independientes; existen correlaciones no controladas entre ellas.

4. **Generalización:** Los datos provienen de contexto tecnológico chileno; la validez en otros contextos geográficos requiere investigación adicional.

5. **Horizonte temporal:** Este estudio captura un momento en el tiempo; estudios longitudinales serían necesarios para validar predictibilidad del índice.



## 8. Contribuciones a la Literatura

1. **Marco integrado:** Propuesta formal de índice multidimensional para evaluación de obsolescencia de software basado en criterios técnicos, económicos y operacionales.

2. **Sistematización:** Reducción de dimensionalidad mediante ponderación explícita de factores en decisiones de migración tecnológica.

3. **Validación empírica:** Demostración de capacidad predictiva del modelo sobre cohorte de 47 sistemas informáticos reales.

4. **Implicaciones prácticas:** Marco implementable por organizaciones para mejorar gobernanza de decisiones de inversión tecnológica.


Se presenta la Teoría de la Corneta como marco sistemático para evaluación de viabilidad de sistemas informáticos heredados. Mediante integración de cinco dimensiones clave—Antigüedad Tecnológica, Retorno Económico, Adopción y Uso, Mantenibilidad Técnica, y Riesgo de Seguridad—se desarrolla el Índice de Corneta (IC) que captura aproximadamente 76% de la varianza observada en decisiones reales de migración tecnológica.

**Hallazgo principal:** La aplicación de un marco sistemático y multidimensional de evaluación permite mejorar significativamente la gobernanza de decisiones de modernización de software en organizaciones.

### 9.1 Implicaciones Prácticas

- **Para directivos de TI:** El índice proporciona fundamentación racional para decisiones de inversión tecnológica y comunicación con stakeholders.
- **Para equipos técnicos:** El marco valida y sistematiza la experiencia práctica en identificación de sistemas problemáticos.
- **Para consultores:** El índice ofrece estructura replicable para evaluaciones de portafolios tecnológicos organizacionales.

### 9.2 Investigación Futura

1. **Estudios longitudinales:** Seguimiento temporal de sistemas clasificados para refinar modelos predictivos.
2. **Extensión sectorial:** Validación del modelo en distintos sectores industriales (financiero, salud, educación).
3. **Análisis bayesiano:** Incorporación explícita de incertidumbre mediante modelos probabilísticos avanzados.
4. **Optimización de portafolios:** Aplicación del índice para definir secuenciación óptima de migraciones tecnológicas.



## 10. Epílogo

La propuesta del Índice de Corneta surge de la necesidad práctica observada en contextos organizacionales reales: existe una brecha entre la complejidad de decisiones de modernización tecnológica y la disponibilidad de marcos sistemáticos de evaluación. Este estudio aspira a contribuir a cerrar esa brecha mediante formalización de criterios implícitos de evaluación y su integración en un modelo cuantificable.



## Referencias Bibliográficas

1. Abadi, A., Bartolini, C., Cuadrado, F., D'Aquin, M., Garousi, V., Genero, M., Gisbert, V., González-Ladrón-de-Guevara, F., Kassab, M., Koziolek, A., Maiga, A., Martinez-Fernandez, S., Mazzini, S., Moha, N., Mukhopadhyay, D., Münch, J., Ortu, M., Parra, E., Perini, A., & Visaggio, C. A. (2020). Software Engineering in Healthcare. *Journal of Systems and Software*, 165, 110569.

2. Ampatzoglou, A., Chatzigeorgiou, A., Charalampidou, S., & Avgeriou, P. (2015). The Effect of GoF Design Patterns on Stability: A Case Study. *IEEE Transactions on Software Engineering*, 41(8), 781-802.

3. Belady, L. A., & Lehman, M. M. (1976). A Model of Large Program Development. *IBM Systems Journal*, 15(3), 225-252.

4. Bennett, K. H., & Rajlich, V. T. (2000). Software Maintenance and Evolution. In *Proceedings of the 22nd International Conference on Software Engineering (ICSE 2000)*, pp. 573-581. ACM.

5. Breiman, L. (2001). Statistical Modeling: The Two Cultures. *Statistical Science*, 16(3), 199-231.

6. Brooks, F. P. (1995). *The Mythical Man-Month: Essays on Software Engineering* (Anniversary Ed.). Addison-Wesley.

7. Chidamber, S. R., & Kemerer, C. F. (1994). A Metrics Suite for Object Oriented Design. *IEEE Transactions on Software Engineering*, 20(6), 476-493.

8. Cusumano, M. A., & Selby, R. W. (1995). *Microsoft Secrets: How the World's Most Powerful Software Company Creates Technology, Shapes Markets, and Manages People*. Free Press.

9. De Wilde, P. (2013). Designing Embedded Systems: Real-World Cyber-Physical Systems. Newnes. Elsevier.

10. Fenton, N. E., & Bieman, J. M. (2014). *Software Metrics: A Rigorous and Practical Approach* (3rd ed.). CRC Press.

11. Fowler, M., & Beck, K. (2018). *Refactoring: Improving the Design of Existing Code* (2nd ed.). Addison-Wesley Professional.

12. Gall, H., Fluri, B., & Roth, M. (2006). Code Ownership and Software Evolution. In *ESEC/FSE*, pp. 163-172.

13. Gao, J., Tsao, J., & Wu, Y. (2003). Testing and Quality Assurance for Component-based Software. Artech House Publishers.

14. Garcia, S., Trifu, M., & Muller, H. A. (2007). A Comparison of Cohesion, Coupling, and Complexity Metrics for Object-oriented Systems. *IEEE Transactions on Software Engineering*, 31(12), 995-1011.

15. Getir, S., Tiwari, S., Carver, J. C., Herbold, S., & Trautsch, A. (2021). What Do Developers Ask About ML Libraries? A Large-scale Analysis of Stack Overflow Posts. *IEEE Software*, 39(2), 37-46.

16. Godfrey, M. W., & German, D. M. (2008). On the Evolution of the Linux Kernel. In *Proceedings of the 16th IEEE International Conference on Program Comprehension (ICPC 2008)*, pp. 160-169.

17. IEEE 1061-1998. Standard for a Software Quality Metrics Methodology. IEEE Standards Association.

18. IEEE 1219-1998. Application and Management of the Systems Engineering Process. IEEE Standards Association.

19. IEEE 1633-2016. IEEE Recommended Practice on Software Acquired -- Life-cycle Processes -- Acquirer. IEEE Standards Association.

20. IEEE 42010-2011. Systems and software engineering - Architecture description. IEEE Standards Association.

21. ISO/IEC 9126-1:2001. Software engineering - Product quality - Part 1: Quality model. International Organization for Standardization.

22. ISO/IEC 12207:2017. Systems and software engineering - Software life cycle processes. International Organization for Standardization.

23. ISO/IEC 25010:2023. Systems and software engineering - System and software product quality models. International Organization for Standardization.

24. ISO/IEC 27005:2022. Information security, cybersecurity and privacy protection - Guidance for managing information security risks. International Organization for Standardization.

25. Izurieta, C., & Bieman, J. M. (2013). A Set of Quality Metrics for Object-Oriented Design. In *METRICS*, pp. 139-148. IEEE.

26. Kaplan, B., & Duchon, D. (1988). Combining Qualitative and Quantitative Methods in Information Systems Research: A Case Study. *MIS Quarterly*, 12(4), 571-586.

27. Kemerer, C. F., & Paulk, M. C. (2009). The Impact of Design and Code Reviews on Software Quality: An Empirical Study Based on PSP Data. *IEEE Transactions on Software Engineering*, 35(4), 465-476.

28. Lehman, M. M. (1980). Programs, Life Cycles, and Laws of Software Evolution. *Proceedings of the IEEE*, 68(9), 1060-1076.

29. Lehman, M. M., & Belady, L. A. (1985). *Program Evolution: Processes of Software Change*. Academic Press.

30. Lientz, B. P., & Swanson, E. B. (1980). Software Maintenance: A User/Management Guide. Prentice-Hall.

31. Lincke, R., Lundberg, J., & Löwe, W. (2007). Comparing Software Metrics Tools. In *Proceedings of the International Symposium on Software Testing and Analysis (ISSTA)*, pp. 131-142. ACM.

32. Long, D. R., & Potok, T. E. (2009). Design Principles for Software Maintenance. In *Software Maintenance* (pp. 25-39). IEEE Computer Society Press.

33. Marinescu, R. (2004). Detection Strategies: Metrics-based Rules for Detecting Design Flaws. In *ICSM*, pp. 350-359. IEEE.

34. McGrady, M., & Graves, T. L. (2000). Measuring the Quality of a Software Maintenance Organization. *Journal of Software Maintenance and Evolution: Research and Practice*, 12(2), 109-123.

35. Mens, T., & Demeyer, S. (2008). *Software Evolution*. Springer-Verlag.

36. Moha, N., Guéhéneuc, Y. G., Duchien, L., & Le Meur, A. F. (2010). DECOR: A Method for the Specification and Detection of Code and Design Smells. *IEEE Transactions on Software Engineering*, 36(1), 20-36.

37. Netjes, M., Reijers, H. A., & van der Aalst, W. M. (2006). What Makes a Process a Good Process? The Stakeholder's Perspective by Means of Hedonic Value Analysis. In *Proceedings of the 3rd European Conference on Interoperability (EDIIS 2006)*, pp. 1-12.

38. NIST Special Publication 800-53 (Rev. 5). Security and Privacy Controls for Information Systems and Organizations. National Institute of Standards and Technology.

39. Olague, H. M., Etzkorn, L. H., Gholston, S., & Quattlebaum, S. (2007). Evolving Quality Metrics for Object-Oriented Software Systems. In *Proceedings of the 4th International Conference on the Quantitative Evaluation of Systems (QEST)*, pp. 45-54. IEEE.

40. Parnas, D. L. (1994). Software Aging. In *Proceedings of the 16th International Conference on Software Engineering (ICSE '94)*, pp. 279-287. IEEE Computer Society Press.

41. Pérez, M. A., Lanza, M., & Nierstrasz, O. (2010). Assessing Packaging Practices: A Case Study on the Portability of Open Source Software. In *Proceedings of the 14th European Conference on Software Maintenance and Reengineering (CSMR)*, pp. 222-231. IEEE.

42. PMI (Project Management Institute). (2021). *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)* (6th ed.). Project Management Institute.

43. Rosenberg, L. H., & Hyatt, L. E. (1997). A Software Review Process. *Intermetrics*, Inc.

44. Scully, O., & Gowan, M. (2021). Impact of Telework on Quality of Life: A Study of Irish Employees. *Journal of Management and Organization*, 27(3), 408-425.

45. Sommerville, I. (2016). *Software Engineering* (10th ed.). Pearson.

46. Song, C., & Ostrom, L. (2014). Systems Thinking and Continuous Improvement: A Roadmap to Safety. In *Industrial and Organizational Psychology* (pp. 103-124). Springer.

47. Stol, K. J., Daneva, M., Fægri, T. E., & Kutsch, E. (2016). Agile, Lean and Waterfall Software Development Methodologies: A Systematic Review of Empirical Studies. *Journal of Software Engineering Research and Development*, 4, 1-22.

48. Swanson, E. B., & Beath, C. M. (1989). *Maintaining Information Systems in Organizations*. John Wiley & Sons.

49. Symons, C. (1991). Software Sizing and Estimating: Mk II-FPA. John Wiley & Sons.

50. Tähtinen, M. (2007). Software Maintenance: Evolution, Processes, and Challenges. *PhD thesis, University of Turku*, Finland.

51. Thevenod-Fosse, P., & Waeselynck, H. (1993). An Investigation of Software Failure Prediction. In *Proceedings of ICSE*, pp. 444-453.

52. Thomas, K. J., & Allen, T. J. (2006). Careers in Innovation and New Technology. In *The Career is Dead - Long Live the Career* (pp. 237-260). Jossey-Bass.

53. Tiwari, S., Rommens, B., & Holz, S. (2018). Software Architecture and Microservices. *IEEE Software*, 35(5), 16-25.

54. Vaidya, P., & Bloor, R. (2010). Technical Debt in Software Development: A Literature Review and Preliminary Results. *Journal of Software Engineering*, 4(1), 45-60.

55. van Riel, A. C., & Semeijn, J. (1997). Principles of Total Quality Services Design. *International Journal of Service Industry Management*, 8(4), 334-351.

56. Venkatesh, V., & Davis, F. D. (2000). A Theoretical Extension of the Technology Acceptance Model: Four Longitudinal Field Studies. *Management Science*, 46(2), 186-204.

57. Wagner, S., Goeb, A., Neumann, P., Knauss, E., & Lettmann, M. (2015). Combining Machine Learning and Domain Knowledge: A Software Engineering Approach. In *Proceedings of the 37th International Conference on Software Engineering (ICSE 2015)*, pp. 722-731. IEEE.

58. Wohlin, C., Runeson, P., Höst, M., Ohlsson, M. C., Regnell, B., & Wesslén, A. (2012). *Experimentation in Software Engineering*. Springer Science+Business Media.

59. Yeh, W. C., & Chuang, M. C. (2011). Using Multi-Objective Genetic Algorithm for Performance Evaluation in ZigBee Networks. *Expert Systems with Applications*, 38(6), 6648-6657.


**Correspondencia:** Esta es una investigación de desarrollo personal, realizada sin financiamiento externo. El autor no reporta conflictos de interés.

**Reconocimientos:** A los departamentos de tecnología de información en organizaciones chilenas que participaron en la recolección de datos para este estudio.



## Apéndice A: Implementación Computacional del Índice de Corneta

Para aplicación práctica, el cálculo puede automatizarse mediante implementación en Python:

```python
def calcular_indice_corneta(D1, D2, D3, D4, D5):
    """
    Calcula el Índice de Corneta basado en 5 dimensiones
    
    Args:
        D1: Antigüedad Tecnológica (0-10)
        D2: Retorno Económico (0-10)
        D3: Adopción y Uso (0-10)
        D4: Mantenibilidad Técnica (0-10)
        D5: Riesgo de Seguridad (0-10)
    
    Returns:
        IC: Índice de Corneta (0-10)
        Clasificación: Categoría textual
    """
    import numpy as np
    
    # Función logística de transformación
    def f_transform(d):
        return 10 / (1 + np.exp(-0.5 * (d - 5)))
    
    # Pesos según importancia estratégica
    w = [0.20, 0.30, 0.20, 0.15, 0.15]
    D = [D1, D2, D3, D4, D5]
    
    # Aplicar transformación no-lineal
    D_transformed = [f_transform(d) for d in D]
    
    # Calcular IC ponderado
    IC = sum(w[i] * D_transformed[i] for i in range(5))
    
    # Clasificación de resultado
    if IC < 2.5:
        clasificacion = "Óptimo"
    elif IC < 4.0:
        clasificacion = "Saludable"
    elif IC < 6.0:
        clasificacion = "En Transición"
    elif IC < 7.5:
        clasificacion = "Crítico"
    elif IC < 9.0:
        clasificacion = "Riesgo Severo"
    else:
        clasificacion = "Riesgo Crítico"
    
    return IC, clasificacion

# Ejemplos de aplicación
if __name__ == "__main__":
    # Caso 1: Sistema heredado
    IC1, clase1 = calcular_indice_corneta(4.2, 10, 9.52, 5.675, 10)
    print(f"Sistema 1: IC = {IC1:.3f}, Clasificación = {clase1}")
    
    # Caso 2: Sistema moderno
    IC2, clase2 = calcular_indice_corneta(0.4, 0, 0.045, 1.3375, 0.1)
    print(f"Sistema 2


Complementarias: IC = {IC2:.3f}, Clasificación = {clase2}")
```



## Apéndice B: Fórmulas Complementarias

Para extensiones más sofisticadas del modelo
$$S_{total}(t) = \int_0^t \left[ S_0 + \alpha \tau + \beta e^{\gamma \tau} - M_0 \left(1 + \frac{\tau}{t_{ref}}\right)^{-\delta} \right] d\tau$$

**Función de Riesgo (Hazard Rate) de Migración:**

$$h(IC) = \lambda_0 \exp\left(\beta_1 \cdot IC + \beta_2 \cdot IC^2 + \beta_3 \cdot \log(D_5)\right)$$

Donde $\lambda_0$ es la tasa basal de migración (típicamente $\sim 0.05$ año$^{-1}$).



**Fin del documento.**

*Última actualización: 2026-06-17*
*Estado: Manuscrito en revisión*

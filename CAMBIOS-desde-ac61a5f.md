# Registro de cambios de la tesis

**Rango:** `ac61a5f` → `d0eca99`
**Período:** 11-10-2026 al 12-12-2026
**Volumen:** 11 commits

---

## 0. Reporte de correcciones con páginas

Las páginas corresponden a la numeración impresa del PDF compilado el 12-12-2026 con el commit `d0eca99`. En los anexos, A = Resultados adicionales y B = Resultados detallados.

| N° | Observación | Estado | Commit(s) | Página(s) |
|---|---|---|---|---|
| 1 | Palabras en inglés en cursiva | Corregido | `0fa77ba`, `d0eca99` | Todo el documento, Caps. 1–8 (pp. 1–85). En `d0eca99` además *spikes* → "espigas" (Caps. 1–3). |
| 2 | Justificación valores Tabla 1.1 | Corregido | `d0eca99` | p. 3 (Sec. 1.3.1): la tabla se eliminó y se reemplazó por un párrafo cualitativo. |
| 3 | Palabras en presente Cap. 1 | Corregido | `f8e8836`, `ac61a5f` | pp. 2 y 5 (Secs. 1.3 y 1.4.3, "se centran"). |
| 4 | Párrafo introductorio de SNN en 2.1 | Corregido | `ac61a5f`, `d0eca99` | p. 8 (Sec. 2.1), pp. 9–10 (Sec. 2.2, con la nueva Figura 2.1 de topología densa/dispersa en p. 10). |
| 5 | Ecuaciones sin referencia en texto | Corregido | `ac61a5f` | p. 11 (Ecs. 2.1 y 2.2, Izhikevich), p. 17 (Ec. 2.3, hipervolumen). |
| 6 | Brecha de investigación | Pendiente | — | p. 36 (Sec. 3.6). Por hacer: agregar una tabla o un diagrama. |
| 7 | Metodología selección algoritmos | Corregido | `3245c75`, `d0eca99` | pp. 37–39 (Sec. 4.1): Tabla 4.1 en p. 37 y matriz de decisión (Tabla 4.2) en p. 39. |
| 8 | Justificación uso de pruebas paramétricas y no paramétricas | Corregido | `e7b06b5` | pp. 55–57 (Sec. 4.6.5). Verificación de supuestos en el Anexo B.6, pp. 126–127 (Tabla B.19). |
| 9 | Representación de individuos en ambos algoritmos | Corregido | `5e584d4`, `957fa7f` | p. 65 (Sec. 5.3.1). |
| 10 | Resumir capítulo de resultados | Corregido | `5b31637`, `f9ad521`, `6d15e1e` | Cap. 6, pp. 67–74 (tablas resumen 6.2 en p. 69 y 6.4 en p. 72). Detalle en el Anexo B, pp. 104–131. |
| 11 | Explicación de conjuntos train/test | Corregido | `d0eca99` | p. 40 (Tabla 4.3, columna "Entren. 80 %"), pp. 40–41 (nueva Sec. 4.2.1), p. 60 (Sec. 5.1.1, uso del 20 % reservado). |
| 12 | Redacción objetivo general | Corregido | `d0eca99` | p. 4 (Sec. 1.4.1): el verbo principal ahora es "Optimizar". También se ajustó el primer objetivo específico. |
| 13 | Rate argmax | Leído | `744aa03` | p. 15 (Sec. 2.4). **Pendiente cambiar la redacción**, según el comentario. |
| 14 | Familia de algoritmos en inglés | Corregido | `f8e8836`, `103c86a` | p. 30 (Sec. 3.4.2), p. 37 (Tabla 4.1), p. 101 (Tabla A.1). |
| 15 | Palabra tesis por memoria | Corregido | `f8e8836`, `9732212`, `103c86a` | pp. 24, 26, 27 y 36 (Cap. 3). ⚠️ Aún quedan "tesis" en el resumen (p. II), en la discusión (p. 80, Sec. 7.3.1) y en el Anexo D (p. 140). |
| 16 | Comparación de memoria en ANNarchy | Leído | `4a7da6a`, `957fa7f` | p. 44 (Sec. 4.3.2), p. 67 (Sec. 6.1), pp. 104–108 (Anexo B.1 y B.1.1). |

---

## 1. Resumen general

Los cambios de este período se agrupan en cinco líneas de trabajo:

1. **Metodología (Cap. 4):** se formalizó la selección de algoritmos con criterios jerárquicos y una matriz de decisión. Además, se justificaron con fundamento teórico y bibliográfico las pruebas estadísticas no paramétricas y se precisó qué hiperparámetros afectan a cada algoritmo.
2. **Implementación (Cap. 5):** se agregó una subsección nueva que distingue el vector de decisión común del genotipo propio de cada algoritmo (una capa en S-NSGA-II y dos en MOEA-CKF).
3. **Resultados (Cap. 6):** se reescribió como una síntesis breve, de unas 1050 a unas 230 líneas. Todo el detalle por *dataset* pasó a un anexo nuevo. Se corrigieron inconsistencias en el texto y se actualizaron los resultados de la búsqueda de hiperparámetros.
4. **Discusión y conclusiones (Caps. 7 y 8):** se reformularon varias afirmaciones para que fueran coherentes con los datos. El cambio principal es que los hiperparámetros de esparsidad solo intervienen en S-NSGA-II. También se moderaron conclusiones demasiado fuertes y se agregó un punto de trabajo futuro.
5. **Anexos y resumen:** se creó el anexo `04-resultados-detallados` y se movió a él el contenido de resultados que estaba en `01-prueba`. Se corrigieron los resúmenes en español e inglés.

---

## 2. Historial de commits

| Fecha | Commit | Mensaje | Archivos |
|---|---|---|---|
| 2026-10-11 | `3245c75` | fix: metodología selección de algoritmos | Cap. 4 |
| 2026-10-17 | `4a7da6a` | fix: correcciones hasta 4.5.2 | Cap. 4 |
| 2026-10-24 | `e7b06b5` | justificación pruebas paramétricas y no paramétricas | Cap. 4, Cap. 6, `referencias.bib` |
| 2026-10-24 | `5e584d4` | implementación representación cada algoritmo | Cap. 5 |
| 2026-11-07 | `957fa7f` | representación individuos por técnica | Cap. 4, Cap. 6, Anexo 01 |
| 2026-11-08 | `5b31637` | correcciones generales capítulo resultados | Cap. 6, Cap. 7 |
| 2026-11-24 | `f9ad521` | correcciones capítulo 6, 7 y 8 (resumen, hiperparámetros, discusión) | Caps. 4, 6, 7, 8, `ejemplo.tex` |
| 2026-12-02 | `6d15e1e` | resumen capítulo 6 | Caps. 3, 6, 7, Anexos 01 y 04, `ejemplo.tex` |
| 2026-12-03 | `8efa035` | disperso en vez de esparso y desventajas surrogados | Caps. 1–8, Anexos 01, 02 y 04, `ejemplo.tex`, presentación |
| 2026-12-07 | `103c86a` | cambios rannou (tesis → memoria, familias en español) | Caps. 3–8, Anexo 04, presentación |
| 2026-12-12 | `d0eca99` | correcciones (Tabla 1.1, objetivo general, train/test, figura SNN) | Caps. 1–5 y 8 |

### Cambios del commit `d0eca99`

- **Cap. 1:**
  - Se eliminó la Tabla 1.1 (comparación de enfoques) y se reemplazó por un párrafo cualitativo que remite al Cap. 3.
  - El objetivo general ahora empieza con "Optimizar Redes Neuronales de Espigas (SNN) en tareas de clasificación…".
  - *spikes* → "espigas".
- **Cap. 2:** se agregó la Figura 2.1 (`fig:topologia-snn`), que muestra una SNN densa y una dispersa, y se añadieron etiquetas a los capítulos.
- **Cap. 4:**
  - La Tabla 4.3 tiene una columna nueva con el tamaño del conjunto de entrenamiento (80 %).
  - Subsección nueva, "Partición de los datos y conjunto de entrenamiento" (`subsec:particion-datos`): se usa el protocolo determinista 80/20 de PlatEMO, no hay esquema *train/test* ni validación cruzada, y los errores reportados son de entrenamiento.
  - El párrafo sobre la restricción de viabilidad se reemplazó por una aclaración sobre el diseño inicial de un único algoritmo.
  - La figura de topología del Cap. 4 se eliminó y ahora se remite a la Figura 2.1.
- **Cap. 5:** se menciona que el conteo de espigas se hace sobre el 20 % reservado.
- **Cap. 8:** se actualizaron los criterios de selección en la conclusión del objetivo 1.

---

## 3. Cambios por archivo

### 3.1 `ejemplo.tex`: resumen y estructura

- **Resumen en español y *abstract* en inglés:** se corrigió la afirmación central. Antes decía que *"S-NSGA-II y MOEA-CKF alcanzan un HV estadísticamente equivalente, con ventajas de S-NSGA-II en datasets de menor dimensionalidad y de MOEA-CKF en el de mayor"*. Ese orden era el inverso del real. Ahora dice:
  - MOEA-CKF obtiene un HV significativamente mayor en los dos *datasets* de menor dimensionalidad (Statlog Australian y Climate).
  - S-NSGA-II obtiene un HV mayor en el de mayor dimensionalidad (Sonar).
  - En Statlog German no hay diferencia significativa.
- Las diferencias de tiempo de cómputo ahora se asocian al codificador que seleccionó cada algoritmo.
- "La SNN resultó más esparsa" pasó a decir "más esparsa **en la mayoría** de ellas".
- Se agregó `\include{anexos/04-resultados-detallados}`.

### 3.2 `caps/03-estado-arte.tex`

- Ajuste menor de redacción: "reglas de plasticidad sináptica tipo plasticidad dependiente del tiempo de disparo" pasó a "Plasticidad Dependiente del Tiempo de Disparo (STDP)".

### 3.3 `caps/04-metodologia.tex`: Metodología

**Selección de algoritmos (`3245c75`)**
- A la Tabla de preselección se le agregó la fuente: *"Adaptado de Shao2025_SMOEA"*.
- Los criterios de selección ahora se aplican de forma **jerárquica**:
  - **Criterios de eliminación**, que se aplican juntos y sin compensación entre ellos:
    - **C1:** el código está disponible.
    - **C2:** el estudio original resuelve el entrenamiento de redes neuronales.
    - **C3:** los *datasets* y el protocolo experimental están disponibles.
  - **Criterio de desempate por antigüedad:** se prefiere la publicación más reciente.
- Se explica por qué se descartó cada algoritmo:
  - MOEA-ESD no cumple C1.
  - LRMOEA y SCEA no cumplen C2.
  - CNEA no cumple C1.
  - SparseEA2 cumple los tres criterios, pero quedó fuera por el desempate (es de 2021, frente a 2024).
- Se agregó una **restricción de viabilidad computacional** (hasta 100 000 FE por corrida). Funciona como condición previa y no como criterio de mérito.
- La tabla de selección final se reemplazó por una **matriz de decisión** con las columnas C1/C2/C3/Resultado (✓/×).

**Benchmark de frameworks (`4a7da6a`, `957fa7f`)**
- Se justificó el uso de Mann-Whitney por dos razones:
  1. No se asume que los tiempos sigan una distribución normal.
  2. Puede haber dependencia entre iteraciones porque cada *framework* reutiliza la red y el proceso.
- El diagnóstico de independencia (correlación de Spearman) ahora se aplica a los tres *frameworks* y se aclara que es un aviso de validez, no una prueba formal.
- Se agregó como evidencia complementaria la comparación de la memoria pico con K = 15 y K = 30, que remite al Anexo.

**Búsqueda de hiperparámetros**
- Se reescribió y condensó la descripción del espacio de búsqueda.
- `architecture` ahora selecciona **solo el codificador** (Poisson o TTFS). El decodificador queda fijo en *Rate argmax* con dos neuronas de salida.
- `refractory_period` cambió de "Continuo" a **"Discreto"**.
- **Aclaración clave (`f9ad521`):** `sLower`, `sGap` (inicialización VSSPS), `disSM` y `proSM` solo afectan a S-NSGA-II. En MOEA-CKF esos valores se muestrearon, pero no influyen en la corrida.
- Se documentó la configuración del experimento final:
  - Capa oculta de 40 neuronas y población de 100 individuos.
  - 20 000 FE para ds1 y ds2; 40 000 FE para ds3 y ds4.
  - Este presupuesto es mayor que el de la búsqueda de hiperparámetros (9 900 a 28 300 FE).

**Diseño experimental y estadística (`e7b06b5`)**
- Se agregó la etiqueta `\label{subsec:formulacion_representacion}`.
- SNN frente a ANN: se explicó que las muestras no son pareadas porque los generadores aleatorios de MATLAB y C++ no son equivalentes.
- Tiempo de cómputo con remuestreo: ahora se reporta solo de forma descriptiva, como un multiplicador. La inferencia se hace únicamente sobre el conjunto de referencia. Con esto se eliminó la mención a un conjunto de "rendimiento temporal" que no existía.
- La subsección **"Pruebas estadísticas y corrección"** se reescribió en cuatro párrafos:
  - **Según el diseño:** Wilcoxon para muestras pareadas y Mann-Whitney U para muestras independientes. Las hipótesis se plantean sobre dominancia estocástica.
  - **Según los supuestos:** el HV tiene efecto techo, la complejidad está acotada en [0,1], el tamaño de frente es un conteo y los tiempos son asimétricos. Elegir la prueba según un test previo de normalidad altera las tasas de error (Rochon 2012). Bajo normalidad, la eficiencia relativa asintótica es de aprox. 0.955 (Hodges–Lehmann). Es la práctica recomendada en computación evolutiva.
  - **Verificación empírica:** Shapiro-Wilk, Levene/Brown-Forsythe y repetición de los análisis con t pareada y t de Welch.
  - **Tamaño del efecto:** se define formalmente Â₁₂ y cómo se calcula en diseños pareados e independientes.
  - **Familias de Holm-Bonferroni**, explícitas: (i) 5 pruebas por *dataset* para la comparación de algoritmos; (ii) 3 pruebas por *dataset* y algoritmo para la comparación de plataformas; (iii) 2 por *dataset* para el remuestreo; (iv) 1 por *dataset* para el tiempo.

### 3.4 `caps/05-implementacion.tex`: Implementación

- En la arquitectura, la codificación ahora se describe como un "vector de decisión *x*" común a ambos algoritmos, cuyo genotipo interno difiere entre ellos.
- El enlace al repositorio `snn-simulator` pasó a una nota al pie.
- Se eliminó la frase sobre pruebas de "mutaciones de topología (inserción/eliminación de neuronas)", porque no corresponde.
- **Subsección nueva, "Representación de individuos"** (`\label{subsec:representacion_individuos}`):
  - **S-NSGA-II:** genotipo de una capa. El individuo es el propio vector *x* y la esparsidad surge de sus ceros.
  - **MOEA-CKF:** genotipo de dos niveles, con una máscara binaria *m* y valores reales *d*. Se evalúa *x = m·d*, y *d* se conserva aunque *m = 0*, por lo que una conexión puede reactivarse.
  - El simulador y la función de evaluación son idénticos para ambos algoritmos.
- **Subsección nueva, "Integración con el simulador de SNN"**, que separa el texto que ya existía.

### 3.5 `caps/06-resultados.tex`: Resultados (reestructuración mayor)

**Cambio de estructura (`6d15e1e`).** El capítulo pasó de unas 1050 a unas 228 líneas. Ahora tiene una introducción que establece la jerarquía de los resultados y remite al Anexo, y cada sección es una síntesis:

| Sección | Antes | Ahora |
|---|---|---|
| Selección del *framework* | 3 párrafos, tabla Mann-Whitney, construcción y memoria | 1 figura y 1 párrafo de síntesis; las tablas y el diagnóstico de independencia van al Anexo |
| Búsqueda de hiperparámetros | Tabla y 4 subsecciones por *dataset* con figuras de convergencia y fANOVA | Tabla resumen con una **columna nueva, "Más importante (%)"** (fANOVA), y 1 párrafo; el detalle va al Anexo |
| MOEA-CKF frente a S-NSGA-II | Subsecciones de HV, frentes, convergencia y tiempo por *dataset* | **Tabla nueva `tab:veredictos`**, que resume el algoritmo favorecido por indicador y *dataset*; la tabla de HV; una figura nueva con los 4 frentes combinados; 2 párrafos |
| SNN frente a ANN | 8 tablas (por *dataset* y algoritmo) | **Tabla resumen nueva `tab:snn-ann-resumen`**, con medianas de HV, error y complejidad para las 8 combinaciones; las 8 tablas van al Anexo |
| Remuestreo | Párrafo y tabla | 1 párrafo; la tabla va al Anexo |
| Verificación de supuestos | (nueva en `e7b06b5`, dentro del cap.) | Se movió al Anexo y se cita desde el capítulo (54/56 decisiones coincidentes) |
| Conectividad | Tabla por combinación, tabla por algoritmo y 6 subfiguras | **Una sola tabla combinada** (por combinación y total por algoritmo) y una figura de 2 ejemplos; los 6 ejemplos y ds4 van al Anexo |

**Cambios de contenido (`5b31637`, `f9ad521`)**
- **Resultados de la búsqueda de hiperparámetros actualizados**, con nuevos HV medios y nuevos *trials* ganadores:

  | Dataset | Algoritmo | HV antes → ahora | Trial antes → ahora | Codificador antes → ahora |
  |---|---|---|---|---|
  | 1 | MOEA-CKF | 0.8704 → 0.8707 | 55 → 50 | Poisson |
  | 1 | S-NSGA-II | 0.8725 → 0.8742 | 10 → 17 | TTFS |
  | 2 | MOEA-CKF | 0.9279 → 0.9297 | 42 → 31 | TTFS |
  | 2 | S-NSGA-II | 0.9276 → 0.9291 | 58 → 44 | Poisson |
  | 3 | MOEA-CKF | 0.7540 → 0.7501 | 2 → 40 | **Poisson → TTFS** |
  | 3 | S-NSGA-II | 0.7704 → 0.7550 | 22 → 24 | **TTFS → Poisson** |
  | 4 | MOEA-CKF | 0.8051 → 0.8008 | 53 → 59 | TTFS |
  | 4 | S-NSGA-II | 0.8134 → 0.8268 | 28 → 11 | TTFS |

- A la tabla de hiperparámetros ganadores se agregaron las filas `Codificador`, `max_rate` y `refractory_period`, y se indicaron los parámetros fijos (dt = 1 ms, ventana de codificación de 75 ms, duración de 150 ms). Los valores de `disSM`, `proSM`, `sLower` y `sGap` para MOEA-CKF ahora aparecen como **n.a.**
- Las descripciones de convergencia de la búsqueda se reescribieron según el *trial* en que se alcanza el mejor valor. Antes solo se decía "converge de manera estable".
- **Se corrigió una contradicción en ds1:** el texto decía que S-NSGA-II obtenía un HV superior, pero la tabla mostraba que ganaba MOEA-CKF. Ahora el texto concuerda con la tabla (Â₁₂ = 0.710, DE 27 veces mayor en S-NSGA-II, no "seis veces").
- C-metric: "dominadas" pasó a **"cubiertas (dominadas o igualadas)"** en los cuatro *datasets*. En ds4 se corrigió el sentido de la comparación ("en el mismo sentido que el HV").
- ds3, frentes: S-NSGA-II retiene frentes más **pequeños** (antes decía "más grandes").
- Curvas de convergencia: se corrigieron los puntos de cruce (ds3 ≈ 1000 FE y no 10 000; en ds4, S-NSGA-II supera a MOEA-CKF desde ≈ 7000 FE).
- SNN frente a ANN: se corrigió la afirmación de que ds2 tenía "la brecha más grande" (la de ds4 es mayor). En ds4, la complejidad de S-NSGA-II no es significativa ni siquiera antes de la corrección (p = 0.0635).
- Remuestreo: el costo es de ×4.4 a ×5.0 en 7 de las 8 combinaciones (×2.8 en MOEA-CKF con ds4).
- Se eliminaron las referencias fijas a números de figura ("corresponde a la Figura 11").
- Se eliminó "exactamente" en la afirmación de que el codificador coincide con el algoritmo más rápido.

### 3.6 `caps/07-discusion.tex`: Discusión

- Se agregó `\label{chapter:discusion}`.
- **Hiperparámetros:**
  - `wScale` es el más influyente en **siete** de ocho estudios (antes decía seis); la única excepción es MOEA-CKF en ds4.
  - Se aclaró que la importancia aparente de `disSM`, `proSM`, `sLower` y `sGap` en MOEA-CKF no es interpretable.
  - Se advierte que el orden obtenido en la búsqueda (mejor de 60 *trials*, con una semilla) es optimista y **no se mantiene** en el experimento final. Las conclusiones se apoyan en la comparación estadística.
- **Frentes:**
  - En ds4, el error y el tamaño de frente dejan de ser significativos tras Holm (p = 0.086).
  - En ds3, el costo estructural de MOEA-CKF no se traduce en ventaja de HV.
- **Convergencia:** la diferencia es significativa en ds1 **y ds2** (antes decía "solo ds1"). En ds2 la diferencia es mínima y en sentido opuesto al HV.
- **Hiperparámetros de esparsidad:** se eliminó el argumento que comparaba `sLower` entre algoritmos, porque en MOEA-CKF ese parámetro no interviene. La mayor complejidad de MOEA-CKF ahora se atribuye a sus mecanismos propios (análisis previo y máscaras binarias), frente a VSSPS, S-SBX y S-PM en S-NSGA-II.
- **Tiempo de cómputo:** se advierte que el estudio no aísla el efecto del codificador del efecto de otros hiperparámetros. En ds4, "aísla" pasó a "apunta a".
- **SNN frente a ANN:** se precisaron las medianas de complejidad de la ANN (0.91 y 0.88 en ds2 y ds3; 0.027 y 0.15 en ds1 y ds4, con una cola de redes casi densas).
- **Remuestreo:** se agregó la advertencia de que el HV con remuestreo se calcula sobre errores estimados en subconjuntos y no se reevalúa sobre el conjunto completo, lo que puede producir un sesgo optimista o un sobreajuste.
- **Conectividad:**
  - El 22.6 % de salidas desconectadas de S-NSGA-II en ds1 no se explica por el desbalance de clases.
  - Se reescribió el párrafo sobre la banda de esparsidad (solo aplica a S-NSGA-II).
  - Las conexiones inútiles ya no se presentan como una tendencia monótona con la dimensionalidad: solo puede afirmarse que ds4 es el caso más alto.
  - La diferencia entre algoritmos en conexiones inútiles se presenta como **hipótesis no contrastada**, que atribuye la diferencia a la inicialización VSSPS (franjas contiguas) y no a los operadores de variación.

### 3.7 `caps/08-conclusiones.tex`: Conclusiones

- **Objetivo 4:** se reescribió la caracterización de la convergencia: es significativa en ds1 y ds2, y no en ds3 ni ds4, así que no es un predictor consistente. Se explicita que el cumplimiento es parcial porque **la generalización no se verificó con un conjunto de prueba**.
- **Objetivo 5:** se agregó que el patrón de HV favorece a MOEA-CKF en los *datasets* de menor dimensión y a S-NSGA-II en el de mayor, con la advertencia de que cuatro *datasets* no bastan para establecer una relación general. Se suavizó la conclusión sobre el tiempo: "coincidió con el codificador", aunque otros hiperparámetros no se aíslan.
- **Trabajo futuro:**
  - *Remuestreo:* se agregó la reevaluación de los frentes finales sobre el conjunto completo y sobre un conjunto de prueba.
  - **Ítem nuevo, "Espacio de búsqueda específico por algoritmo":** repetir la búsqueda de MOEA-CKF solo con sus hiperparámetros efectivos.

### 3.8 `caps/referencias.bib`

Se agregaron 10 referencias para justificar la metodología estadística:

| Clave | Uso |
|---|---|
| `Demsar2006`, `Derrac2011`, `Arcuri2014`, `Knowles2006` | Pruebas no paramétricas en computación evolutiva y aprendizaje automático |
| `Rochon2012` | Problemas de elegir la prueba a partir de un test previo de normalidad |
| `HodgesLehmann1956` | Eficiencia relativa asintótica de las pruebas de rangos |
| `Shapiro1965` | Prueba de normalidad Shapiro-Wilk |
| `BrownForsythe1974` | Prueba de Levene (variante Brown-Forsythe) |
| `Welch1947` | Prueba t de Welch |
| `Holm1979` | Corrección de Holm-Bonferroni |

### 3.9 Anexos

- **`anexos/01-prueba.tex`:**
  - En `957fa7f` se le agregó la columna *Tendencia* y una sección de diagnóstico de independencia (tablas de Spearman, crecimiento de NEST y memoria con K = 15 y K = 30).
  - En `6d15e1e` se retiraron de este anexo las secciones de resultados del *framework* y de conectividad de ds4, que pasaron al anexo 04.
- **`anexos/04-resultados-detallados.tex` (nuevo, 1081 líneas),** con `\label{chap:anexo-resultados}`. Contiene:
  1. Selección del *framework*: tablas de Mann-Whitney, tiempo de evaluación, construcción y memoria, y el **diagnóstico de independencia** con su alcance y limitaciones.
  2. Búsqueda de hiperparámetros por *dataset* (ds1–ds4): tabla de hiperparámetros ganadores, convergencia de los *trials* y fANOVA.
  3. Comparación MOEA-CKF frente a S-NSGA-II por *dataset*: HV, frentes de Pareto (tabla completa, frentes combinados y bandas de complejidad), convergencia y tiempo de cómputo.
  4. SNN frente a ANN por *dataset*: las 8 tablas.
  5. Remuestreo frente a evaluación completa: tabla y texto.
  6. **Verificación de supuestos y análisis de sensibilidad:** Shapiro-Wilk, Levene, y coincidencia de decisiones entre pruebas paramétricas y no paramétricas en 54 de 56 casos. Se analizan las dos discrepancias (complejidad en ds3 con MOEA-CKF y en ds4 con S-NSGA-II).
  7. Conectividad: ejemplos por combinación y ds4 (Sonar).

---

## 4. Cambios de interpretación más importantes

1. **Dirección del resultado principal en el resumen:** MOEA-CKF gana en ds1 y ds2, S-NSGA-II en ds4, y no hay diferencia en ds3. Antes el resumen decía que los HV eran "equivalentes" y presentaba las ventajas en el orden inverso.
2. **Los hiperparámetros de esparsidad no aplican a MOEA-CKF.** Esto invalida varios argumentos anteriores de la discusión (comparaciones de `sLower` entre algoritmos) y motivó un nuevo ítem de trabajo futuro.
3. **La búsqueda de hiperparámetros no predice el resultado final:** el orden de la búsqueda solo coincide en ds2 y ds4.
4. **Justificación estadística sólida:** las pruebas se eligen según el diseño, se verificaron empíricamente los supuestos y las conclusiones son robustas a la prueba elegida en 54 de 56 comparaciones.
5. **Representación de individuos explícita por algoritmo**, en la metodología y en la implementación.
6. **Cap. 6 como síntesis y detalle en el anexo**, para dejar en el capítulo solo los resultados centrales (pendiente que figuraba en `f9ad521`).

<div align="center">

# Investigating Rock Slope Hazard Risk in Virginia's Staunton District

Project Group 24—Computational Masters

Treshaun T., Jayden W., Nathan Y.

Department of Engineering, James Madison University

Computational Methods in Engineering (ENGR 315), SECTION 003

Dr. Mercy Adeyemi-Kayode

</div>

---

INTRODUCTION 

Rock slopes throughout the Staunton area can vary in size, composition, and geological characteristics. This results in different levels of rock fall risk. One method of improving safety would be to develop tools for identifying slopes that pose a greater risk. By analyzing rock slope inventory data collected by the Virginia Department of Transportation (VDOT), statistical methods can be used to investigate relationships between physical slope characteristics, location and assigned risk classifications.


The dataset is from the VDOT Staunton District's maintenance and inventory records. The data was collected initially to inventory rock slopes within the VDOT's Staunton District. It was collected through means of field measurements and on-site observations by VDOT staff. Table 1 is a snippet of the dataset. It contains location identifiers, observed characteristics, and qualitative identifiers of risk (Probability, impact, and total risk).

<div align="center">
Table 1 — Snippet of rock slope data

|   County  |  Latitude | Longitude  | Height (ft) | Length (ft) | Slope (°) | Clast Size (cy) | Clast Type | Probability | Impact | Risk |
|-----------|-----------|------------|-------------|-------------|-----------|-----------------|------------|-------------|--------|------|
| Alleghany | 37.867475 | -79.947153 |     70.2    |     415     |   61.5    |        12       | Spheroidal |     High    | Medium | High |
| Alleghany | 37.811385 | -79.798305 |     79.4    |     300     |   78.8    |        8        | Spheroidal |     High    | High   | High |
| Alleghany | 37.808559 | -79.797059 |     65.4    |     400     |   87.2    |        8        | Spheroidal |     High    | High   | High |
| Alleghany | 37.73331  | -80.22598  |     45.8    |     450     |   61.8    |        4        | Discoidal  |     High    | Medium | Medium |
</div>

CHOSEN QUESTIONS 

1. What clast types and sizes are most common in high-risk, medium-risk, and low-risk rock slopes?  

Trends may be identified between clast type, clast size, and qualitative risk classifications to determine whether certain rock characteristics are
more frequently associated with certain types of risk slope classifications. Variables of interest include clast type, clast size, and risk. 

2. How much is the size and angle of the rock slope related to risk? 

An ordinal regression can be used to create a model with the following elements: height, length, and angle of a rock slope in relation to risk. This is to determine if there is a relationship between the physical characteristics of a slope and its risk classification.

3. Is there a statistical association between county and rock slope risk classification? 

A chi-square test for independence can be performed using county and risk classifications to determine if the distribution of risk levels differs significantly among counties. This analysis may help determine if differences in county-level risk concentrations are statistically meaningful rather than random variation.  

---

IMPLEMENTATION DETAILS

Question 1: Clast Type Analysis 

Figure 1 is an example of how all the data on Risk and Clast types can be represented as a distribution of clast type to its risk factor. This will 
allow us to find the clast types that are common in high-risk areas. Spheroidal is the most common type in high-risk areas, followed by Discoidal.
There are no cylindrical type clasts in high-risk zones.  

<p align="center">
<img width="819" height="510" alt="image" src="https://github.com/user-attachments/assets/eb19572b-dcab-42a9-a988-b4e9f80870ea" /><br>
<b>Figure 1: Total Risk Per Clast Type</b>
</p>

Metrics: 
    Frequency of clast types 
    Frequency of clast sizes 
    Frequency of clast types among high-risk slopes 

Tools: 
    Pandas 
    NumPy 
    Matplotlib 

Methods: 

The dataset will be filtered to isolate high-risk, medium-risk, and low-risk rock slopes. Clast type and clast size frequencies will be calculated using Pandas and the mode() function where appropriate to identify the most common categories. Frequency distributions and contingency tables will be generated to determine which rock characteristics occur most frequently between the three different types of risk. 

Expected Visualizations: 

    Frequency of distribution bar charts 
    Crosstab tables 

 

Question 2: Association between Risk, Slope angle, Height, and Length 

The objective of this analysis is to determine if the physical characteristics of the rock slopes are statistically associated with their risk classifications. Because the dependent variable, risk, is made up of three ordered categories, Low, Medium, and High, an ordinal regression was chosen. This allows for the estimation of which independent variable, slope height, slope length, or slope angle, has a stronger relationship with risk.

The null hypothesis (H₀) states that slope height, slope length, and slope angle have no statistically significant association with rock slope risk classification. The alternative hypothesis (Hₐ) states that at least one of these physical characteristics has a statistically significant association with risk classification.

Metrics: 

    Slope angle (degrees)
    Slope Height (feet)
    Slope Length (feet)
    Overall risk classifications (Low, Medium, High)
    Regression Coefficients
    P-value

Tools: 

    Pandas 
    NumPy 
    Statsmodels

Methods: 
In order to use a ordinal regression, the dependent variable classification must be converted to ordered numerical categories. The representations will be Low : 0, Medium : 1, and High : 2.

As the slope height, length, and angle data has widely different scales, they are standardized using the z-score algorithm:

 $$z = \frac{x - \mu}{\sigma}$$

This allows for the regression coefficients to be more easily compared. The OrderedModel function can then be used to construct the ordinal regression model. The resulting summary will provide p-values and coefficients for each independent variable.

Expected Visualizations: 
    
    Ordinal Regression summary table
    Probability Plot
     


Question 3: County-Risk Association Analysis 

To determine if there is an association between county and rock-slope risk classification, a chi-squared test of independence was performed using Microsoft Excel. The null hypothesis (H₀) states that county and risk classification are independent while the alternative hypothesis (Hₐ) states risk classification is associated with county. Table 3 presents the observed counts of high, medium, and low risk rock slopes for each county. The table has 10 counties and 3 risk categories, resulting in 18 degrees of freedom, calculated from the formula, where r is the number of rows and c is the number of columns. Table 4 presents the expected frequencies for each county and risk category using the formula:  

$$
E = \frac{\text{County Total} \times \text{Risk Total}}{\text{Grand Total}}
$$

Table 3 summarizes the chi-squared test results. The calculated chi-square statistic is 34.46, with a corresponding p-value of 0.0110. At a significance level of 0.05, the p-value is sufficiently small to reject the null hypothesis. This suggests that there is a significant association between county and risk classification.  

However, a limitation of the analysis is that approximately 27% of cells have an expected frequency below 5. With the chi-squared test, it is expected that at least 80% of the cells have a value of 5 or greater. With approximately 30% of the cells being below a count of 5, the results should be interpreted with caution. 

A Monte Carlo simulation was also performed in excel. With 100,000 simulations, the Monte Carlo p-value was 0.010180. This was consistent with the chi-squared test, suggesting that there is an association between county and risk level. 

<div align="center">
Table 2 –Count of Risk per County (Observed Frequency) 

| County     | High | Medium | Low | Total |
| ---------- | ---- | ------ | --- | ----- |
| Alleghany  | 6    | 22     | 28  | 56    |
| Augusta    | 7    | 11     | 7   | 25    |
| Bath       | 4    | 12     | 21  | 37    |
| Frederick  | 1    | 9      | 10  | 20    |
| Highland   | 0    | 14     | 28  | 42    |
| Page       | 0    | 5      | 6   | 11    |
| Rockbridge | 19   | 23     | 29  | 71    |
| Rockingham | 6    | 8      | 10  | 24    |
| Shenandoah | 4    | 14     | 7   | 25    |
| Warren     | 1    | 3      | 3   | 7     |
| Total      | 48   | 121    | 149 | 318   |
</div>

<div align="center">
Table 3 –Expected frequency 

| County     | High        | Medium      | Low         |
| ---------- | ----------- | ----------- | ----------- |
| Alleghany  | 8.452830189 | 21.3081761  | 26.23899371 |
| Augusta    | 3.773584906 | 9.512578616 | 11.71383648 |
| Bath       | 5.58490566  | 14.07861635 | 17.33647799 |
| Frederick  | 3.018867925 | 7.610062893 | 9.371069182 |
| Highland   | 6.339622642 | 15.98113208 | 19.67924528 |
| Page       | 1.660377358 | 4.185534591 | 5.15408805  |
| Rockbridge | 10.71698113 | 27.01572327 | 33.2672956  |
| Rockingham | 3.622641509 | 9.132075472 | 11.24528302 |
| Shenandoah | 3.773584906 | 9.512578616 | 11.71383648 |
| Warren     | 1.056603774 | 2.663522013 | 3.279874214 |
</div>

<div align="center">
Table 4 –χ2 and p-value (Chi-Square Results) 

| CHI-SQ statistic | P-value    |
| ---------------- | ---------- |
| 34.45993219      | 0.01104507 |
</div>

Metrics: 

    Observed frequencies 
    Expected frequencies 
    Chi-square statistic 
    Degrees of freedom 
    P-value 

Tools: 

    Pandas 
    NumPy 
    SciPy 

Methods: 

A chi-square test of independence will be performed to determine whether county and rock slope risk classification are statistically associated. Observed frequencies will be calculated from the dataset and compared against expected frequencies. The chi-square statistic and p-value will be used to determine whether differences among counties are statistically significant. A Monte Carlo simulation will be performed alongside the chi-square test to confirm consistency as ~30% of the cells have values less than 5. 

Visualization: 

    Contingency tables 
    County-risk distribution charts 
    Chi-square summary table 



RESULTS

Question 1:

<div align ="center">
Table 5: Most Common Clast Types Based on Risk

| Risk Type | Clast Type |
|:---:|:---:|
| High Risk | Spheroidal |
| Medium Risk | Spheroidal |
| Low Risk | Spheroidal |
</div>

Table 5 shows the most common clast type based on the risk of a rock slope. It was identified among the three risks types that spheroidal clast types
are the most common. This reveals that this clast type is the most common clast type throughout the entire Staunton area.

<div align = "center">
Table 6: Number of Clast Types Based on Risk

| Clast Type | Discoidal | Spheroidal | Cylindrical |
|:---:|:---:|:---:|:---:|
| Risk ||||
| High | 21 | 28 | 0 |
| Medium | 50 | 73 | 2 |
| Low | 74 | 75 | 3 |
</div>

Table 6 showcases the number of clast types present within each Risk classification group. Apart from the Spheroidal clast type being the most common between the risk groups, it's also revealed that the Cylindrical clast type is the least common clast type throughout all of the risk groups making that clast type the least frequent clast type in the Staunton area. This table also reveals that low risk rock-slopes provide the most amount of clast types.

<div align = "center">
Table 7: Most Common Clast Sizes Based on Risk

| Risk Type | Clast Size (cy) |
|:---:|:---:|
| High Risk | 4.0 |
| Medium Risk | 6.0 |
| Low Risk | 2.0 |
</div>

Table 7, on the other hand, shows the most common clast size based on the risk of a rock slope. For low-risk rock slopes the most common clast size is 2 cubic yards in volume, while for medium-risk it was 6 cubic yards, and 4 cubic yards for high-risk rock slopes. So for medium-risk rock slopes, they have the highest clast size, while as low risk has the lowest.

<p align="center">
<img width="900" alt="Clast Type Results"
src="results_for_question_1(1).png" /><br>
<b>Figure 2: Clast Type Frequency by Risk Level</b>
</p>

<p align="center">
<img width="900" alt="Clast Size Results"
src="results_for_question_1(2).png" /><br>
<b>Figure 3: Clast Size Frequency by Risk Level</b>
</p>

Question 2:

<div align="center">
Table 8: Results of Ordinal Regression

| Variable | Coefficient | Std. Error | z-value | P-value | 95% CI Lower | 95% CI Upper |
|---|---:|---:|---:|---:|---:|---:|
| Height (ft) | 0.8726 | 0.1355 | 6.4410 | 1.18701 × 10⁻¹⁰ | 0.6071 | 1.1381 |
| Length (ft) | 0.2745 | 0.1068 | 2.5691 | 0.0102 | 0.0651 | 0.4839 |
| Slope (°) | 0.3145 | 0.1138 | 2.7631 | 0.0057 | 0.0914 | 0.5376 |
| 0/1 (Threshold) | -0.1967 | 0.1200 | -1.6399 | 0.1010 | -0.4319 | 0.0384 |
| 1/2 (Threshold) | 0.7954 | 0.0832 | 9.5565 | 0.0000 | 0.6322 | 0.9585|
</div>

Table 8 summarizes the results of the ordinal regression of slope height, length, and angle to the risk classification. The p-value for all independent variables are significantly smaller than 0.05, implying that there is a significant statistical association between these variables and the risk classifications. Thus, the null hypotheses is rejected.

The positive coefficients indicate that greater slope height, length, and angle are associated with higher odds of a slope being classified into a higher risk category, holding the other predictors constant. Because the independent variables were standardized, height stands out for having a much larger coefficient suggesting that is has the strongest estimated association with risk classification among the three physical characteristics.



<p align="center">
<img width="1260" height="410" alt="image" src="results_for_question_2.png" /><br>
<b>Figure 4: Predicted Probability of Risk Categories for Slope Height, Length, and Angle</b>
</p>


Question 3:

<div align="center">
Table 9 –Python Compiled Count of Risk per County (Observed Frequency)

|County     |Low | Medium | High |   
|-----------|----|--------|------|             
|Alleghany  |  28|      22|     6|
|Augusta    |   7|      11|     7|
|Bath       |  21|      12|     4|
|Clarke     |   2|       3|     0|
|Frederick  |  10|       9|     1|
|Highland   |  28|      14|     0|
|Page       |   6|       5|     0|
|Rockbridge |  29|      23|    18|
|Rockingham |  10|       8|     6|
|Shenandoah |   7|      14|     4|
|Warren     |   3|       3|     2|
</div>

- Chi-square statistic: 35.41223593395713  
- P-value: 0.01801547973991742  
- Degrees of freedom: 20  

Table 9 summarizes the chi-squared test results from the python script. The calculated chi-square statistic is 35.41, with a corresponding p-value of 0.0180. At a significance level of 0.05, the p-value is sufficiently small to reject the null hypothesis. This suggests that there is a significant statistical association between county and risk classification. The results from using python to calculate the chi-square statistic and p-value differ from using excel. The Excel analysis reports χ² = 34.46 and p = 0.0110, while the Python analysis reports χ² = 35.41 and p = 0.0180. This is due to adding Clark County to the dataset.
              
<div align="center">
Table 10 –Python Compiled Expected Frequency 

|County     | Low   |  Medium | High |
|-----------|-------|---------|------|               
|Alleghany  | 26.18 |  21.50  | 8.32 |
|Augusta    | 11.69 |   9.60  | 3.72 |
|Bath       | 17.30 |  14.20  | 5.50 |
|Clarke     |  2.34 |   1.92  | 0.74 |
|Frederick  |  9.35 |   7.68  | 2.97 |
|Highland   | 19.63 |  16.12  | 6.24 |
|Page       |  5.14 |   4.22  | 1.63 |
|Rockbridge | 32.72 |  26.87  |10.40 |
|Rockingham | 11.22 |   9.21  | 3.57 |
|Shenandoah | 11.69 |  9.60   | 3.72 |
|Warren     |  3.74 |   3.07  | 1.19 |
</div>

- Bins with expected count < 5: 12  
- Percentage of bins with expected count < 5: 36.36363636363637  

However, a limitation of the analysis is that approximately 36% of cells have an expected frequency below 5. With the chi-squared test, it is expected that at least 80% of the cells have a value of 5 or greater. With 36% of the cells being below a count of 5, the results should be interpreted with caution.

- Null hypothesis: There is not an association between county and risk classification.
- Alternative hypothesis: There is an association between county and risk classification.
- Chi2 result: the p-value is less than 0.05, reject the null hypothesis.

Because approximately 36% of the cells have expected frequencies below five, the core assumptions of the chi-square test are not satisfied. A Monte Carlo simulation was performed as an additional method for evaluating association. With 100,000 simulations, the Monte Carlo p-value was 0.0169. This was consistent with the chi-squared test, suggesting that there is an association between county and risk level. 

- Observed chi2:  35.41223593395713  
- Number of simulations:  100000  
- Monte Carlo p-value:  0.016949830501694983  
- Null hypothesis: There is not an association between county and risk classification.  
- Alternative hypothesis: There is an association between county and risk classification.  
- Chi2 result: the p-value is less than 0.05, reject the null hypothesis.  

Figure 3 provides a visual representation of the accuracy and precision of the results. The Pearson Residual Heat map shows outliers in the expected vs observed counts. The Rockbridge and Highland High Risk counts are outliers compared to the rest with the absolute value of the residual being greater than 2.

The Monte Carlo Chi-square Null distribution is a visualization of the 100000 simulations under the null hypothesis, represented by the blue histogram. The Chi-square statistic is represented by the red dashed line. The Monte Carlo p-value is represented by the shaded red region. Approximately 1.69% (p-value 0.0169) of the simulations fall in the shaded red region, visualizing the 1.69% of the simulated chi-square statistics were equal to or greater than the observed statistic.

<p align="center">
<img width="1260" height="510" alt="image" src="results_for_question_3.png" /><br>
<b>Figure 5: County vs. Risk Classification Pearson Residual Heat map & Monte Carlo Chi-square Null Distribution</b>
</p>

CONCLUSIONS 

Question 1

The results of the tables generated for this question revealed that spheroidal clast types are the most common clast type of the identified rock slopes in the Staunton District (Table 5). The results also revealed that medium-risk rock slopes generally hold the largest clast size (Table 6), drawing a possible conclusion that high-risk rock slopes are not guaranteed to have clasts larger than 4 cubic yards. Observing the relationship between clast size and type prove valuable, but there are additional factors that also contribute to risk.

Question 2

The results of the ordinal regression found a statistically significant association between slope height, length, angle and the risk classification. All three of the independent variables had p-values less than 0.05, resulting in a rejection in the null hypothesis.

Slope height, length and angle all had positive regression coefficients (Table 7), meaning that there is a correlation with an increase in size and angle of a slope with an increase of risk classification. This is also shown in Figure 2. Of the three physical characteristics, height had the largest regression coefficient indicating that it has the strongest estimated association with risk.

Is size and angle of the rock slope related to risk? These findings imply that there is indeed a relation between a rock slopes' physical characteristics and risk classification. 

Question 3

The results of the chi-square test found a statistically significant association between county and risk classification. The analysis produced a p-value of 0.0180, which is below the 0.05 significant level. Therefore, the null hypothesis was rejected, indicating that the distribution of rock slope risk classifications differs among counties. The Pearson residual heat map also identified Rockbridge and Highland counties as having notable differences in their observed high-risk counts compared to expected frequencies. 

However, approximately 36% of the expected cell frequencies were below five. This violates an important assumption of the chi-square test. A Monte Carlo simulation provides additional support for the finding, with a p-value of 0.0169. This is still below the 0.05 significant level.

A limitation of the chi-squared test is that while it shows that there is a correlation, it does not show what drives the correlation. However, county location appears to be an important factor with the distribution of rock slope hazards in the Staunton District. This is useful for determining the next steps for building a more accurate model for determining risk classifications in rock slopes. Future statistical analysis should take county locations into account to improve accuracy.

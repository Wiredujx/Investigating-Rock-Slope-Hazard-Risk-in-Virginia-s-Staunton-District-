import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency, random_table

from statsmodels.miscmodels.ordinal_model import OrderedModel

alpha = 0.05

def importData():
    rock_slopes = pd.read_csv('Rock_Slopes_Table-Rock_Slope_Data.csv', encoding='cp1252')
    #print(rock_slopes.to_string())
    #print(rock_slopes.head(5).to_string())
    return rock_slopes

#Solving Question 1:

"Qualitative Analysis"

def clastTypes(rock_slopes):
    """"
    The groupby function takes the Risk column from the dataset and generates groups based on
    risk classification

    The aggregate function calculates a summary statistic from each data group, in this case,
     summary statistic is common clast type

    The lambda function executes the operation without having to define a new function relating
    clast types to risk groups

    The mode function selects the element that appears the most and the [0] returns the mode as
    a single value
    """
    rock_slopes = rock_slopes[rock_slopes['Risk'] != 'Risk']
    types_result = rock_slopes.groupby('Risk').agg(common_type =("Clast Type", lambda x: x.mode()[0]))
    print("Common Clast Types:")
    print(types_result, '\n')

    clasttype_count = rock_slopes.groupby(['Risk', 'Clast Type']).size().unstack(fill_value=0)
    print(clasttype_count)
    clasttype_count.plot(kind='bar', figsize=(8,5))

    plt.title("Clast Type Frequency based on Risk Level")
    plt.xlabel("Risk Level")
    plt.ylabel("Number of slopes")
    plt.legend(title = 'Clast Type')
    plt.tight_layout()
    plt.show()
    
    return types_result


def clastSizes(rock_slopes):
    """
    The method to determine most common clast sizes was done in a similar fashion to determine most common
    clast types

    Now the summary statistic is based on Clast Size

    the dropna function was implemented because there were some missing clast sizes
    in the dataset that had to be removed in order to find the most common clast size

    The iloc[0] function was implemented due to some clast sizes having the same frequency of appearances
    for the same type of risk

    The conditional statement ensures that the mode function returns a present value instead of a missing
    value
    """
    rock_slopes = rock_slopes[rock_slopes['Risk'] != 'Risk']
    size_result = rock_slopes.groupby('Risk').agg(common_size = ("Clast Size (cy)", lambda x: x.dropna().mode().iloc[0] if not x.dropna().mode().empty else None))
    print("Common Clast Sizes")
    print(size_result, '\n')

    clastsize_count = rock_slopes.groupby(['Risk', 'Clast Size (cy)']).size().unstack(fill_value=0)
    clastsize_count.plot(kind='bar', figsize =(10,5))

    plt.title("Clast Size frequency based on Risk Level")
    plt.xlabel("Risk Level")
    plt.ylabel("Number of slopes")
    plt.legend(title = 'Clast Size (cy)')
    plt.tight_layout()
    plt.show()

    return size_result

def commonCharacteristicsTable(rock_slopes):
    types_results = clastTypes(rock_slopes)
    size_result = clastSizes(rock_slopes)

    summary_table = types_results.join(size_result)

    print(summary_table, '\n')

    # -------------------------
    # Q1 Visual
    # -------------------------
    # Create a figure with two side-by-side plots. 
    # Left plot is frequency of clast types for each risk category
    # Right plot is frequency of clast sizes for each risk category.
    
    fig, axes = plt.subplots(1, 2, figsize=(14,5))
    
    # Count the number of occurrences of each clast type
    # within each risk category (Low, Medium, High).
    
    clasttype_count = (
        rock_slopes
        .groupby(['Risk', 'Clast Type'])
        .size()
        .unstack(fill_value=0)
    )

    # Generate the clast type frequency bar chart
    clasttype_count.plot(
        kind='bar',
        ax=axes[0]
    )

    axes[0].set_title("Clast Type Frequency by Risk Level")
    axes[0].set_xlabel("Risk Level")
    axes[0].set_ylabel("Number of Slopes")

    # Count the number of occurrences of each clast size
    # within each risk category
    
    clastsize_count = (
        rock_slopes
        .groupby(['Risk', 'Clast Size (cy)'])
        .size()
        .unstack(fill_value=0)
    )

    # Generate the clast size frequency bar chart.
    clastsize_count.plot(
        kind='bar',
        ax=axes[1]
    )

    axes[1].set_title("Clast Size Frequency by Risk Level")
    axes[1].set_xlabel("Risk Level")
    axes[1].set_ylabel("Number of Slopes")

    # Adjust spacing so labels and titles do not overlap.
    plt.tight_layout()

    # Save the figure as a PNG so it can be referenced directly in the README.
    plt.savefig(
        "results_for_question_1.png",
        dpi=300,
        bbox_inches="tight"
    )

    return summary_table

"""
ordinalRegression

Takes height, length and slope angle data, sanatizes it, then nomalizes each category. Converts each
risk category: Low, Medium, and High to an ordinal: 0, 1 and 2 respectively. The Ordinal regresion is then calculated 
using the normalized height, length, and angle data as the independents and the ordinals of the risk categories as the 
dependents. The resulting regression is fitted using the Broyden–Fletcher–Goldfarb–Shanno method. Results are outputed 
to console and returned to be used in a predicted probabilities plot.


Parameters:
rock_slopes: PANDAS dataframe containing data from the VDOT dataset on slopes

returns:
numeric_columns: PANDAS dataframe containing height, length, and slope angles data as numerics
means: PANDAS dataframe containing means of height, length and slope angles
stds: PANDAS dataframe containing standard deviations of height, length and slope angles
slopes: PANDAS dataframe containing sanatized height, length, slope angles, and risk categories as strings
results: PANDAS dataframe containing results from ordinal regression
"""
def ordinalRegression(rock_slopes):
    slopes = rock_slopes[['Height (ft)', 'Length (ft)', 'Slope (°)', 'Risk']]
    
    #clean data
    #convert height, length, and slope columns to numerics
    numeric_columns = ['Height (ft)', 'Length (ft)', 'Slope (°)']
    
    #all variables that are not numbers are converted to NaN
    for col in numeric_columns:
        slopes[col] = pd.to_numeric(slopes[col], errors='coerce')
    
    #correct accedental negative values
    slopes['Slope (°)'] = slopes['Slope (°)'].abs()

    #drops rows that contain a NaN
    slopes = slopes.dropna()
    
    #define predictors for regression
    risk_order = ['Low', 'Medium', 'High']

    #removes rows that risk does not contain Low, Medium, or High
    slopes = slopes[slopes['Risk'].isin(risk_order)]

    #maps risk, Low to 0, Medium to 1, and High to 2 and stores as ints
    y = slopes['Risk'].map({'Low':0, 'Medium':1, 'High':2}).astype(int)

    #creates a dataframe containing floats of Height, Length, and Slope angle
    x = slopes[numeric_columns].astype(float)

    #z score, standardizes height, length, and slope angle 
    #z = ((original measuement) - (mean of measuement))/(standard deviation)
    means = x.mean()
    stds = x.std()
    x = (x - means) / stds

    print("Ordinal regression results\n")
    #ordinal logistic regression
    regression = OrderedModel(y,x,distr='logit')
    
    #best fits the results using Broyden–Fletcher–Goldfarb–Shanno
    results = regression.fit(method='bfgs')

    #need to increase precision as the standard output is only accurate to 
    #three decimal places.
    regression_table = pd.DataFrame({
    'Coefficient': results.params,
    'Std. Error': results.bse,
    'z-value': results.tvalues,
    'P-value': results.pvalues,
    '95% CI Lower': results.conf_int()[0],
    '95% CI Upper': results.conf_int()[1]
    })

    print("\n",regression_table.to_string(float_format=lambda x: f'{x:.6f}'))

    print("\nNull hypothesis: slope height, slope length, and slope angle have no statistically significant " \
    "association with rock slope risk classification.")
    print("Alternative hypothesis: at least one of these physical characteristics has a statistically significant" \
    " association with risk classification.")

    if (regression_table["P-value"]["Height (ft)"] < alpha):
        print("\nOrdinal Regression Height result: the p-value is less than alpha, reject the null hypothesis.")
    else:
        print("\nOrdinal Regression Height result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")

    if (regression_table["P-value"]["Length (ft)"] < alpha):
        print("\nOrdinal Regression Length result: the p-value is less than alpha, reject the null hypothesis.")
    else:
        print("\nOrdinal Regression Length result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")

    if (regression_table["P-value"]["Slope (°)"] < alpha):
        print("\nOrdinal Regression Slope Angle result: the p-value is less than alpha, reject the null hypothesis.")
    else:
        print("\nOrdinal Regression Slope Angle result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")




    return numeric_columns, means, stds, slopes, results

"""
chiSquared 

Tallies the Low, Medium, and High risk categories per county and generates a chi-square test of 
independence to determine whether there is an association between county and risk classification.
Prints the chi-square statistic, p-value, and degrees of freedom to console and returns the 
risk count by county table, residuals, and chi-squared statistic for use in the monte carlo
estimation and rendering the heatmap.

Parameters:
rock_slopes: PANDAS dataframe containing slope data from the VDOT dataset on slopes

returns:
risk_summary: dataframe containing risk count by county
residuals_df: dataframe containing the residuals (differences between observed and expected frequencies)
chi2: float containing the calculated chi-square statistic.
"""
def chiSquared(rock_slopes):

    risk_summary = (
    rock_slopes.groupby("County")["Risk"] #groupby: groups dataframe by unique values in specified column. risk will be selected as the working column
    .value_counts() #value_counts: counts each unique risk amount
    .unstack(fill_value=0) #unstack: converts one level of a multi-level index and converts to columns
    .reindex(columns=["Low", "Medium", "High"], fill_value=0) #reindex: specifies column order
    )

    risk_summary.columns.name = None #fixes from formatting

    print("\n", "Chi-Square results")
    print(risk_summary, "\n")

    #chi2 test of independence 
    chi2, p, dof, expected = chi2_contingency(risk_summary)
    print("Chi-square statistic:", chi2)
    print("P-value:", p)
    print("Degrees of freedom:", dof)

    #examine expected frequencies
    expected_df = pd.DataFrame(expected,
        index=risk_summary.index,
        columns=risk_summary.columns
        )

    print("Expected Frequencies")
    print(expected_df.round(2), "\n")

    #bins with count less than 5
    bins_five = (expected < 5).sum()
    print("Bins with expected count < 5:",bins_five)

    bins_five_percent = (expected < 5).mean() * 100
    print("Percentage of bins with expected count < 5:",bins_five_percent)

    if(bins_five_percent > 30):
        print("The number of bins that contain a number less then 5 is more than 30%, interpret results with caution.")
        print("Use another statistical tool to reenforce results.", "\n")

    
    #hypothesis
    print("Null hypothesis: There is not an association between county and risk classification.")
    print("Alternative hypothesis: There is an association between county and risk classification.")
    if (p < alpha):
        print("\nChi2 result: the p-value is less than alpha, reject the null hypothesis.")
    else:
        print("\nChi2 result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")

    # Calculates standardized Pearson residuals by comparing observed
    # frequencies to expected frequencies, scaled by the square root
    # of the expected frequencies.
    residuals=(risk_summary.values - expected)/np.sqrt(expected)
    residuals_df = pd.DataFrame(residuals, index=risk_summary.index, columns=risk_summary.columns)
    

    return risk_summary, residuals_df, chi2

"""
monteCarlo

Performs a Monte Carlo simulation of the chi-square test of independence by generating
random contingency tables. Calculates a chi-square statistic for each simulated table
and estimatesa Monte Carlo p-value by comparing the simulated statistics to the observed 
chi-square statistic.

Parameters:
risk_summary: PANDAS dataframe containing observed risk counts by county from chi-squared function
chi2_observed: float containing the chi-squared static generated by chiSquared function

returns:
simulated_chi2: array containing chi-square statistics calculated from each simulated contingency table.
p_value: float containing p-value from monte carlo calculation
"""
def monteCarlo(risk_summary, chi2_observed):
    #number of monte carlo simulations
    n_simulations = 100000

    #random number generator with fixed seed for 
    #reproducable simulation results
    rng = np.random.default_rng(42)

    #total observations for each county
    rows_totals = risk_summary.sum(axis=1)

    #total observations for each risk category
    columns_totals = risk_summary.sum(axis=0)

    #random contengecy tables (randomy distributes observations amoung categories)
    simulated_tables = random_table.rvs(rows_totals, columns_totals, size=n_simulations, random_state=rng)

    #expected frequencies
    expected = np.outer(rows_totals, columns_totals)/risk_summary.values.sum()

    #calculates the chi-squared statistic for each simulated table
    # axis=(1,2) sums across the county and risk category dimensions,
    # leaving one chi-square statistic for each simulation.
    simulated_chi2=np.sum((simulated_tables - expected)**2/expected, axis=(1,2))

    #monte carlo p-value
    p_value = (1+np.sum(simulated_chi2 >= chi2_observed))/(n_simulations+1)

    print("\n\n\n Monte Carlo test. \n\n")
    print("Observed chi2: ", chi2_observed)
    print("number of simulations: ", n_simulations)
    print("monte carlo p-value: ", p_value)

    #hypothesis
    print("Null hypothesis: There is not an association between county and risk classification.")
    print("Alternative hypothesis: There is an association between county and risk classification.")
    if (p_value < alpha):
        print("\nChi2 result: the p-value is less than alpha, reject the null hypothesis.")
    else:
        print("\nChi2 result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")
    
    
    return simulated_chi2, p_value

def gui(residuals_df, simulated_chi2, chi2_observed, monte_p, ordinal_predictors, ordinal_means, ordinal_stds, ordinal_slopes, ordinal_results):

    #-----------------------------
    # CHI-SQUARE AND MONTE CARLO
    #-----------------------------

    chi_fig, chi_axes = plt.subplots(1,2,figsize=(17,7))

    #residuals heatmap
    sns.heatmap(
    residuals_df,
    annot=True,
    fmt=".2f",
    cmap="RdBu_r",
    center=0,
    linewidths=0.5,
    cbar_kws={"label": "Pearson Residual"},
    ax=chi_axes[0]
    )

    chi_axes[0].set_title("County vs. Risk Classification\nPearson Residual Heatmap")
    chi_axes[0].set_xlabel("Risk Classification")
    chi_axes[0].set_ylabel("County")

    #Monte carlo distribution

    chi_axes[1].hist(
        simulated_chi2,
        bins=60,
        density=True,
        color="steelblue",
        edgecolor="white",
        alpha=0.8
    )

    # Observed chi-square statistic
    chi_axes[1].axvline(
        chi2_observed,
        color="red",
        linestyle="--",
        linewidth=2,
        label=f"Observed Chi-square = {chi2_observed:.2f}"
    )

    # Shade the right tail
    chi_axes[1].axvspan(
        chi2_observed,
        max(simulated_chi2),
        color="red",
        alpha=0.2,
        label=f"Monte Carlo p-value = {monte_p:.4f}"
    )


    chi_axes[1].set_title("Monte Carlo Chi-square Null Distribution")
    chi_axes[1].set_xlabel("Simulated Chi-square Statistics")
    chi_axes[1].set_ylabel("Probability Density")
    chi_axes[1].legend()

    # Adjust spacing
    chi_fig.tight_layout()

    #-------------------------------------
    #ORDINAL REGRESSION PREDICTIONS GRAPH
    #-------------------------------------

    colors = ['blue', 'orange', 'green']

    risk_labels = ['Low Risk', 'Medium Risk', 'High Risk']

    ordinal_fig, ordinal_axes = plt.subplots(1, 3, figsize=(18, 5))

    for ax, predictor in zip(ordinal_axes, ordinal_predictors):

        # Use the central 90% of observed values
        x_values = np.linspace(
            ordinal_slopes[predictor].quantile(0.05),
            ordinal_slopes[predictor].quantile(0.95),
            150
        )

        # Hold other predictors at their means
        prediction_data = pd.DataFrame({
            col: np.repeat(ordinal_means[col], len(x_values))
            for col in ordinal_predictors
        })

        # Vary the predictor
        prediction_data[predictor] = x_values

        # Standardize using original means and standard deviations
        prediction_data = (
            prediction_data - ordinal_means
        ) / ordinal_stds

        # Predict probabilities
        probabilities = ordinal_results.model.predict(
            ordinal_results.params,
            exog=prediction_data
        )

        # Plot each category
        for i in range(3):

            ax.plot(
                x_values,
                probabilities[:, i],
                color=colors[i],
                linewidth=2.5,
                label=risk_labels[i]
            )

        ax.set_title(predictor)
        ax.set_xlabel(predictor)
        ax.set_ylabel('Predicted Probability')

        # Give the y-axis a little padding around the probabilities
        ymin = probabilities.min()
        ymax = probabilities.max()

        padding = max((ymax - ymin) * 0.15, 0.005)

        ax.set_ylim(
            max(0, ymin - padding),
            min(1, ymax + padding)
        )

        ax.grid(alpha=0.3)

    ordinal_axes[0].legend()

    plt.suptitle('Predicted Probability of Risk Categories')

    ordinal_fig.tight_layout()

    # Display all plots
    plt.show()
    
    return

def main():
    rock_slopes = importData()
    commonCharacteristicsTable(rock_slopes)
    ordinal_data = ordinalRegression(rock_slopes)
    chi_data = chiSquared(rock_slopes)
    monte_carlo_data = monteCarlo(chi_data[0], chi_data[2])
    gui(chi_data[1], monte_carlo_data[0], chi_data[2], monte_carlo_data[1], ordinal_data[0], ordinal_data[1], ordinal_data[2], ordinal_data[3], ordinal_data[4])

if __name__ == "__main__":
    main()

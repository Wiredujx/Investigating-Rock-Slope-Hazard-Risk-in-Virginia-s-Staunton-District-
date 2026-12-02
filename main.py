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


def clastTypes(rock_slopes):
    commontype_high = pd.crosstab(rock_slopes["Risk"] == "High", rock_slopes["Clast Type"])
    commontype_medium = pd.crosstab(rock_slopes["Risk"] == "Medium", rock_slopes["Clast Type"])
    commontype_low = pd.crosstab(rock_slopes["Risk"] == "Low", rock_slopes["Clast Type"])
    print(commontype_high)
    print(commontype_medium)
    print(commontype_low)

    return commontype_high, commontype_medium, commontype_low



def clastSizes(rock_slopes):
    commonsize_high = pd.crosstab(rock_slopes["Risk"] == "High", rock_slopes["Clast Size (cy)"])
    commonsize_medium = pd.crosstab(rock_slopes["Risk"] == "Medium", rock_slopes["Clast Size (cy)"])
    commonsize_low = pd.crosstab(rock_slopes["Risk"] == "Low", rock_slopes["Clast Size (cy)"])

    return commonsize_high, commonsize_medium, commonsize_low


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

    #ordinal logistic regression
    regression = OrderedModel(y,x,distr='logit')
    
    #best fits the results using Broyden–Fletcher–Goldfarb–Shanno
    results = regression.fit(method='bfgs')
    print(results.summary())

    return numeric_columns, means, stds, slopes, results
    #gui move this to gui section
    #rewrite to clean up


    predictors = numeric_columns

    colors = ['blue', 'orange', 'green']

    risk_labels = ['Low Risk', 'Medium Risk', 'High Risk']

    fig, axes = plt.subplots(1, 3, figsize=(18, 5))

    for ax, predictor in zip(axes, predictors):

        # Use the central 90% of observed values
        x_values = np.linspace(
            slopes[predictor].quantile(0.05),
            slopes[predictor].quantile(0.95),
            150
        )

        # Hold other predictors at their means
        prediction_data = pd.DataFrame({
            col: np.repeat(means[col], len(x_values))
            for col in predictors
        })

        # Vary the predictor
        prediction_data[predictor] = x_values

        # Standardize using original means and standard deviations
        prediction_data = (
            prediction_data - means
        ) / stds

        # Predict probabilities
        probabilities = results.model.predict(
            results.params,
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

    axes[0].legend()

    plt.suptitle('Predicted Probability of Risk Categories')

    plt.tight_layout()
    plt.show()

    return results, slopes
    



def chiSquared(rock_slopes):

    risk_summary = (
    rock_slopes.groupby("County")["Risk"] #groupby: groups dataframe by unique values in specified column. risk will be selected as the working column
    .value_counts() #value_counts: counts each unique risk amount
    .unstack(fill_value=0) #unstack: converts one level of a multi-level index and converts to columns
    .reindex(columns=["Low", "Medium", "High"], fill_value=0) #reindex: specifies column order
    )

    risk_summary.columns.name = None #fixes from formatting


    #for printing to console
    risk_summary = risk_summary.rename(columns={
    "County": "County",
    "Low": "Low",
    "Medium": "Medium",
    "High": "High"
    })
    print(risk_summary)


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

    print(expected_df.round(2))

    #bins with count less than 5
    bins_five = (expected < 5).sum()
    print("Bins with expected count < 5:",bins_five)

    bins_five_percent = (expected < 5).mean() * 100
    print("Percentage of bins with expected count < 5:",bins_five_percent)

    if(bins_five_percent > 30):
        print("The number of bins that contain a number less then 5 is more than 30%, interpret results with caution.")
        print("Use another statistical tool to reenforce results.")

    
    #hypothesis
    print("Null hypothesis: There is not an association between county and risk classification.")
    print("Alternative hypothesis: There is an association between county and risk classification.")
    if (p < alpha):
        print("\nChi2 result: the p-value is less than alpha, reject the null hypothosis.")
    else:
        print("\nChi2 result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")

    residuals=(risk_summary.values - expected)/np.sqrt(expected)
    residuals_df = pd.DataFrame(residuals, index=risk_summary.index, columns=risk_summary.columns)
    

    return risk_summary, residuals_df

def monteCarlo(risk_summary):
    n_simulations = 100000
    rng = np.random.default_rng(42)

    chi2_observed,_,_,expected = chi2_contingency(risk_summary, correction=False)

    rows_totals = risk_summary.sum(axis=1)
    columns_totals = risk_summary.sum(axis=0)

    simulated_tables = random_table.rvs(rows_totals, columns_totals, size=n_simulations, random_state=rng)
    
    expected = np.outer(rows_totals, columns_totals)/risk_summary.values.sum()

    simulated_chi2=np.sum((simulated_tables - expected)**2/expected, axis=(1,2))

    p = (1+np.sum(simulated_chi2 >= chi2_observed))/(n_simulations+1)

    print("\n\n\n Monte Carlo test. \n\n")
    print("Observed chi2: ", chi2_observed)
    print("number of simulations: ", n_simulations)
    print("monte carlo p-vaule: ", p)

    #hypothesis
    print("Null hypothesis: There is not an association between county and risk classification.")
    print("Alternative hypothesis: There is an association between county and risk classification.")
    if (p < alpha):
        print("\nChi2 result: the p-value is less than alpha, reject the null hypothosis.")
    else:
        print("\nChi2 result: the p-value is greater than alpha, fail to reject the null hypothesis.\n")
    
    
    return simulated_chi2, chi2_observed, p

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
    ordinal_data = ordinalRegression(rock_slopes)
    chi_data = chiSquared(rock_slopes)
    monte_carlo_data = monteCarlo(chi_data[0])
    gui(chi_data[1], monte_carlo_data[0], monte_carlo_data[1], monte_carlo_data[2], ordinal_data[0], ordinal_data[1], ordinal_data[2], ordinal_data[3], ordinal_data[4])

if __name__ == "__main__":
    main()
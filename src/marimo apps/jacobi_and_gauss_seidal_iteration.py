import marimo

__generated_with = "0.25.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import numpy as np
    import matplotlib.pyplot as plt

    return mo, np, plt


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## **Defining the Problem (Q1)**
    ---

    ![Here the question appears....](public\image_1.png)
    """)
    return


@app.cell
def _():
    # x = 17 - (2z - y) / 20
    # y = -18 - (z + 20y) / 20
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Jacobi Iteration Method**
    ---

    The Jacobi iteration method is an iterative algorithm used to solve a system of linear equations of the form $Ax = b$. It starts with an initial guess for the solution vector and successively refines it until convergence is achieved.

    For a system of equations, the update formula for the $i$-th component at the $(k+1)$-th iteration is given by:

    $x_i^{(k+1)} = \frac{1}{A_{ii}} \left( b_i - \sum_{j \neq i} A_{ij} x_j^{(k)} \right)$

    where:
    - $A_{ii}$ are the diagonal elements of the coefficient matrix $A$.
    - $b_i$ are the elements of the right-hand side vector $b$.
    - $x_j^{(k)}$ are the values from the previous iteration.
    """)
    return


@app.cell
def _():
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    1. **Write the equations:** Rearrange each linear equation to solve for its corresponding diagonal variable (e.g., solve equation 1 for $x_1$, equation 2 for $x_2$).
    2. **Make an initial guess:** Start with an initial guess for the solution vector (usually all zeros, $x^{(0)} = [0, 0, \dots, 0]$).
    3. **Iterate:** Substitute the current values of the variables into the rearranged equations to compute the new values $x^{(k+1)}$.
    4. **Check for convergence:** Repeat the iteration process until the difference between successive iterations is smaller than your desired tolerance.
    """), kind="info", title="Steps of using Jacobi Method")
    return


@app.cell
def _(np):
    A = np.array([[20, 1, -2], [3, 20, -1], [2, -3, 20]])

    B = np.array([17, -18, 25])
    return A, B


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/image.png", width=1000, height=500)
    return


@app.cell
def _(A):
    A
    return


@app.cell
def _(B):
    B
    return


@app.function
def jacobi_iteration(_A, _b, iter=10):

    n = len(_b)
    x_new = [0.0]*n    # x_new = [0.0, 0.0, 0.0]
    _res = []

    for k in range(iter):

        x = x_new.copy()

        for i in range(n):
            s = 0.0
            for j in range(n):
                if i!=j :
                    s += _A[i][j]*x[j]
            x_new[i] = (_b[i] - s) / _A[i][i]

        _res.append(x_new.copy())

    return _res


@app.cell
def _(A, B):
    jac_res = jacobi_iteration(A, B)
    return (jac_res,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Gauss-Seidel Iteration Method**
    ---

    The Gauss-Seidel iteration method is an iterative technique used to solve a system of linear equations $Ax = b$. It is very similar to the Jacobi method, but with a key improvement: it uses the most recently computed values as soon as they are available during the same iteration step.

    For a system of equations, the update formula for the $i$-th component at the $(k+1)$-th iteration is given by:

    $x_i^{(k+1)} = \frac{1}{A_{ii}} \left( b_i - \sum_{j < i} A_{ij} x_j^{(k+1)} - \sum_{j > i} A_{ij} x_j^{(k)} \right)$

    where:
    - $A_{ii}$ are the diagonal elements of the coefficient matrix $A$.
    - $b_i$ are the elements of the right-hand side vector $b$.
    - $x_j^{(k+1)}$ are the newly computed values from the current iteration (for $j < i$).
    - $x_j^{(k)}$ are the values from the previous iteration (for $j > i$).
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    1. **Write the equations:** Rearrange each linear equation to solve for its corresponding diagonal variable (just like in Jacobi).
    2. **Make an initial guess:** Start with an initial guess for the solution vector (usually all zeros, $x^{(0)} = [0, 0, \dots, 0]$).
    3. **Iterate sequentially:** As you compute each variable in the current iteration, immediately use the newly updated values for the subsequent variables in the same step.
    4. **Check for convergence:** Repeat the iteration process until the difference between successive iterations or the error falls below your desired tolerance.
    """), kind="info", title="Steps of using Gauss-Seidel Method")
    return


@app.function
def gauss_seidal_iteration(_A, _b , iter=10):

    n = len(_b)
    x_new = [0.0]*n    # x_new = [0.0, 0.0, 0.0]
    _res = []

    for k in range(iter):

        for i in range(n):
            s = 0.0
            for j in range(n):
                if i!=j :
                    s += _A[i][j]*x_new[j]     # using the updated values instead of prev. values
            x_new[i] = (_b[i] - s) / _A[i][i]

        _res.append(x_new.copy())

    return _res


@app.cell
def _(A, B):
    gs_res = gauss_seidal_iteration(A, B)
    return (gs_res,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Comparing the results**
    ---
    """)
    return


@app.cell
def _(np, plt):
    def make_progress_plot(x_true, jac_res, gs_res, K):
        '''
        generates plot comparing results of both iteration methods. 
        '''
        jac_err = [np.max(np.abs(np.array(x) - x_true)) for x in jac_res]
        gs_err  = [np.max(np.abs(np.array(x) - x_true)) for x in gs_res]

        k = range(1, K)
        plt.figure(figsize=(7, 4.5))
        plt.semilogy(k, jac_err, "o-", label="Jacobi")
        plt.semilogy(k, gs_err,  "s-", label="Gauss-Seidel")
        plt.xlabel("Iteration")
        plt.ylabel("Max error vs true solution (log scale)")
        plt.title("Convergence: Jacobi vs Gauss-Seidel")
        plt.grid(True, which="both", alpha=0.3)
        plt.legend()
        plt.show()


    return (make_progress_plot,)


@app.cell
def _(gs_res, np):
    np.shape(gs_res)
    return


@app.cell
def _(A, B, np):
    x_true = np.linalg.solve(A, B)

    x_true
    return (x_true,)


@app.cell
def _(gs_res):
    gs_res[-1]
    return


@app.cell
def _(gs_res, jac_res, make_progress_plot, x_true):
    make_progress_plot(x_true, jac_res, gs_res, K=11)
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()

import marimo

__generated_with = "0.25.2"
app = marimo.App(width="medium", auto_download=["html"])


@app.cell
def _():
    import marimo as mo

    return (mo,)


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## **What is Euler's Modified Method?**
    ---

    We have a differential equation $\dfrac{dy}{dx} = f(x, y)$ with a starting value $y(x_0) = y_0$, and we can't solve it exactly. So we walk forward in small steps of size $h$, and at each step we estimate the next value of $y$.

    **Starting point: Euler's method**

    Euler uses only the slope at the start of the step:

    $y_{n+1} = y_n + h\,f(x_n, y_n)$

    It is simple, but the curve bends within the step, so the error is large. The modified method fixes this by also looking at the slope at the **end** of the step, and then using the **average** of the two slopes.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **The Formulas**

    **Predictor** (a plain Euler step, only a first guess):

    $y_{n+1}^{(0)} = y_n + h\,f(x_n,\; y_n)$

    **Corrector** (average of the slope at the start and the slope at the predicted end):

    $$y_{n+1}^{(k+1)} = y_n + \frac{h}{2}\left[f(x_n,\; y_n) + f\!\left(x_{n+1},\; y_{n+1}^{(k)}\right)\right]$$

    The corrector is repeated, using each new value in the right-hand side, until two successive values agree to the required decimal places.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    1. **Start:** Take the known point $(x_n, y_n)$ and choose a step size $h$.
    2. **Predict:** Find $y_{n+1}^{(0)} = y_n + h\,f(x_n, y_n)$.
    3. **Correct:** Compute $y_{n+1}^{(1)} = y_n + \frac{h}{2}\left[f(x_n, y_n) + f(x_{n+1}, y_{n+1}^{(0)})\right]$.
    4. **Iterate:** Repeat the corrector until two consecutive values match.
    5. **Move ahead:** Set $x_{n+1} = x_n + h$, and repeat from step 2.
    """), kind="info", title="Steps of using Euler's Modified Method")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Why does averaging help?**

    - The slope at the **start** of the step is usually too low or too high for the whole step, because the curve bends.
    - The slope at the **end** has the opposite error.
    - Their average is much closer to the true average slope over the step. This is the same idea as the **trapezoidal rule** for integration.

    ### **How is it different from Euler?**

    | Method | Slopes used per step | Global error |
    |---|---|---|
    | Euler | 1 | $O(h)$ |
    | **Euler Modified** | **2** | $O(h^2)$ |
    | RK4 | 4 | $O(h^4)$ |

    > Halving the step size cuts the modified method's error by about 4 times, while Euler's error is only halved.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Worked Example
    ---

    Apply Euler's modified method to evaluate $y$ at $x = 0.2,\ 0.4,\ 0.6$, given

    $\dfrac{dy}{dx} = x + y, \qquad y(0) = 1$

    Taking $h = 0.2$. The exact solution is $y = 2e^{x} - x - 1$.
    """)
    return


@app.function
def euler_modified_method(x, y, dydx, h, target_x, K):

    if x >= (target_x):
        return (x, y)

    start_slope = dydx(x, y)

    # predictor
    y_new = y + (h*(start_slope))

    # corrector
    for _ in range(K):
        y_new = y + (h/2)*(start_slope + dydx(x+h, y_new))

    x += h
    y = y_new

    return euler_modified_method(x, y, dydx, h, target_x, K)


@app.cell
def _():
    fx = lambda x, y : x + y
    euler_modified_method(x=0, y=1, dydx=fx, h=0.2, target_x=0.6, K=5)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Strengths and Limits**

    - Much more accurate than Euler for very little extra work, and it needs no derivatives of $f$.
    - It uses at least 2 function evaluations per step (more if the corrector is repeated).
    - Still only second order, so for high accuracy RK4 is the better choice.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    Euler's modified method first predicts the end of the step with a plain Euler step, then corrects it using the average of the start and end slopes, so it follows the curve far better than Euler.
    """), kind="success", title="In short")
    return


if __name__ == "__main__":
    app.run()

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
    ## **What is the Runge-Kutta Method (4th Order) ?**
    ---

    We have a differential equation $\dfrac{dy}{dx} = f(x, y)$ with a starting value $y(x_0) = y_0$, and we can't solve it exactly. So we walk forward in small steps of size $h$, and at each step we estimate the next value of $y$.

    **Starting point: Euler's method**

    Euler uses only the slope at the start of the step:

    $y_{n+1} = y_n + h\,f(x_n, y_n)$

    It is simple, but the curve bends within the step, so the error is large. RK4 fixes this by checking the slope at several places inside the step and averaging them.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/r2.png", width=650, height=450).center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **The RK4 Formulas**

    $k_1 = f(x_n,\; y_n)$

    $k_2 = f\!\left(x_n + \dfrac{h}{2},\; y_n + \dfrac{h}{2}k_1\right)$

    $k_3 = f\!\left(x_n + \dfrac{h}{2},\; y_n + \dfrac{h}{2}k_2\right)$

    $k_4 = f\!\left(x_n + h,\; y_n + h\,k_3\right)$

    $$y_{n+1} = y_n + \frac{h}{6}\left(k_1 + 2k_2 + 2k_3 + k_4\right)$$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    1. **Start:** Take the known point $(x_n, y_n)$ and choose a step size $h$.
    2. **Find the four slopes:** Calculate $k_1, k_2, k_3, k_4$ using the formulas above.
    3. **Average them with weights:** Compute $\frac{h}{6}(k_1 + 2k_2 + 2k_3 + k_4)$.
    4. **Move ahead:** Add it to $y_n$ to get $y_{n+1}$, set $x_{n+1} = x_n + h$, and repeat.
    """), kind="info", title="Steps of using RK4 Method")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **What does each $k$ mean?**

    - $k_1$: the slope at the **start** of the step.
    - $k_2$: the slope at the **midpoint**, using $k_1$ to reach it.
    - $k_3$: the slope at the **midpoint** again, but using $k_2$ to reach it (a better estimate).
    - $k_4$: the slope at the **end** of the step, using $k_3$ to reach it.

    ### **Why the weights 1, 2, 2, 1?**

    The midpoint slope is more reliable, so it gets double weight. The start and end slopes get single weight.

    This is the same pattern as Simpson's rule (1, 4, 1), which links it to our earlier topics.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/r1.png", width=600, height=400, caption="K slopes").center()
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **How is it different from Euler?**

    | Method | Slopes used per step | Global error |
    |---|---|---|
    | Euler | 1 | $O(h)$ |
    | RK2 (midpoint) | 2 | $O(h^2)$ |
    | **RK4** | **4** | $O(h^4)$ |

    > Halving the step size cuts RK4's error by about 16 times, while Euler's error is only halved.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ## Worked Example
    ---

    Solve $\dfrac{dy}{dx} = x + y$, with $y(0) = 1$ and $h = 0.1$, to find $y(0.1)$.

    The exact solution is $y = 2e^{x} - x - 1$.
    """)
    return


@app.cell
def _():
    dydx = lambda x, y : x + y
    x0, y0 = 0, 1

    # step size (h)
    h = 0.1
    return dydx, h, x0, y0


@app.cell
def _(h):
    def rk4(_x, _y, _dydx, _h, n):

        y = _y

        for i in range(n):

            k1 = _h * _dydx(_x, _y)
            k2 = _h * _dydx((_x+(_h/2)), (_y+(k1/2)))
            k3 = _h * _dydx((_x+(_h/2)), (_y+(k2/2)))
            k4 = _h * _dydx((_x+_h), (_y+k3))

            _x += _h
            _y += ((h/6) * (k1 + (2*k2) + (2*k3) + k4))

        return y

    return (rk4,)


@app.cell
def _(dydx, h, rk4, x0, y0):
    rk4(x0, y0, dydx, h, 1)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Strengths and Limits**

    - Very accurate for the effort, and it needs no derivatives of $f$.
    - It uses 4 function evaluations per step, so each step costs more than Euler.
    - For stiff equations, it may need a very small $h$ to stay stable.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""
    RK4 takes four slope readings in each step (start, two at the midpoint, end) and averages them with weights 1, 2, 2, 1, so it follows the curve far better than Euler.
    """), kind="success", title="In short")
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
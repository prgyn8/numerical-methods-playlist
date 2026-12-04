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
    ## **What is Gauss-Legendre Quadrature ?**
    ---

    Gauss-Legendre quadrature is a numerical integration method used to approximate a definite integral $\int_a^b f(x)\,dx$. Instead of using equally spaced points like the Trapezoidal and Simpson's rules, it uses specially chosen points (Gauss points) along with weights.

    On the standard interval $[-1, 1]$, the approximation is given by:

    $\int_{-1}^{1} f(t)\,dt \approx \sum_{i=1}^{n} w_i \, f(t_i)$

    where:
    - $t_i$ are the Gauss points, the roots of the Legendre polynomial $P_n(t)$.
    - $w_i$ are the corresponding weights.
    - $n$ is the number of points used.

    With $n$ points, the method is exact for all polynomials up to degree $2n-1$.

    In trapezoid and Simpson, we decide the points first (equally spaced) and only find the weights. In Gauss Legendre, we find both the points and the weights. That's why it is more accurate with fewer points.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.callout(mo.md(r"""

    1. **Change the interval:** Convert $[a, b]$ to $[-1, 1]$ using $x = \frac{b-a}{2}\,t + \frac{a+b}{2}$, so the same table of points and weights can be reused.
    2. **Pick n and get the Gauss points:** Take the roots $t_i$ of the Legendre polynomial $P_n(t)$, along with their weights $w_i$.
    3. **Evaluate the function:** Convert each $t_i$ back to $x_i$ and calculate $f(x_i)$.
    4. **Add up:** Compute $\frac{b-a}{2}\sum_{i=1}^{n} w_i \, f(x_i)$, which is the approximate value of the integral.
    """), kind="info", title="Steps of using Gauss-Legendre Method")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    **Gauss-Legendre Polynomial:**

    Recurrence relation (easiest to use):

    (n+1) Pₙ₊₁(x) = (2n+1) x Pₙ(x) − n Pₙ₋₁(x)

    Example: for n = 1,

    2P₂ = 3x·x − 1·1,

    so, P₂ = (3x² − 1)/2.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ### **Gauss Points & Weights for `n`**
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/table.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/image 1.png")
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    > Notice the pattern: with n points, we get exact answers up to degree 2n − 1.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.image("public/q.png")
    return


@app.cell
def _():
    import numpy as np

    t = np.array([-np.sqrt(3/5), 0, np.sqrt(3/5)])

    w = [5/9, 8/9, 5/9]
    return np, t, w


@app.cell
def _():
    f = lambda x : 1 / (1+x)

    a, b = 0, 1
    return a, b, f


@app.cell
def _(a, b, t):
    # convert the interval [0,1] -> [-1, 1]

    x = ((b - a) / 2 * t) + ((a+b)/2)

    print(f"{x = }")
    return (x,)


@app.cell
def _(a, b, f, np, w, x):
    I = (b-a)/2 * (np.sum((f(x) * w)))

    print(I)
    return


if __name__ == "__main__":
    app.run()

# Mathematical Verification Report

**Project:** Understanding the Gradient — The Mathematics of Steepest Ascent  
**Subject:** Linear Algebra and Calculus (M3)  
**Primary Function:** $f(x, y) = x^2 + y^2$, Surface: $z = f(x, y) = x^2 + y^2$

---

## 1. Partial Derivatives & Gradient Formula

Given $f(x, y) = x^2 + y^2$:

- Differentiating with respect to $x$ while holding $y$ constant:
  $$\frac{\partial f}{\partial x} = \frac{\partial}{\partial x}(x^2 + y^2) = 2x + 0 = 2x$$
- Differentiating with respect to $y$ while holding $x$ constant:
  $$\frac{\partial f}{\partial y} = \frac{\partial}{\partial y}(x^2 + y^2) = 0 + 2y = 2y$$

Combining both partial derivatives into the gradient column vector:
$$\nabla f(x, y) = \begin{bmatrix} \dfrac{\partial f}{\partial x} \\[6pt] \dfrac{\partial f}{\partial y} \end{bmatrix} = \begin{bmatrix} 2x \\ 2y \end{bmatrix}$$

---

## 2. Worked Numerical Example at $P = (1, 2)$

1. **Function value & 3D surface point:**
   $$f(1, 2) = 1^2 + 2^2 = 1 + 4 = 5 \implies P_3 = (1, 2, 5)$$
2. **Gradient substitution:**
   $$\nabla f(1, 2) = \begin{bmatrix} 2(1) \\ 2(2) \end{bmatrix} = \begin{bmatrix} 2 \\ 4 \end{bmatrix}$$
3. **Gradient magnitude:**
   $$\|\nabla f(1, 2)\| = \sqrt{2^2 + 4^2} = \sqrt{4 + 16} = \sqrt{20} = 2\sqrt{5} \approx 4.4721$$
4. **Unit gradient direction (direction of steepest ascent):**
   $$\mathbf{u}_{\max} = \frac{\nabla f(1, 2)}{\|\nabla f(1, 2)\|} = \frac{1}{2\sqrt{5}} \begin{bmatrix} 2 \\ 4 \end{bmatrix} = \frac{1}{\sqrt{5}} \begin{bmatrix} 1 \\ 2 \end{bmatrix} \approx \begin{bmatrix} 0.4472 \\ 0.8944 \end{bmatrix}$$
   Check unit length:
   $$\|\mathbf{u}_{\max}\| = \sqrt{\left(\frac{1}{\sqrt{5}}\right)^2 + \left(\frac{2}{\sqrt{5}}\right)^2} = \sqrt{\frac{1}{5} + \frac{4}{5}} = \sqrt{1} = 1.$$

---

## 3. Steepest Increase & Directional Derivative Proof

For any unit vector $\mathbf{u}$ ($\|\mathbf{u}\| = 1$) making an angle $\theta$ with $\nabla f(x, y)$:
$$D_{\mathbf{u}} f = \nabla f \cdot \mathbf{u} = \|\nabla f\| \|\mathbf{u}\| \cos\theta = \|\nabla f\| \cos\theta$$

Since $-1 \le \cos\theta \le 1$:
- The maximum value of $D_{\mathbf{u}} f$ occurs when $\cos\theta = 1$, i.e., $\theta = 0^\circ$ ($\mathbf{u}$ points in the exact direction of $\nabla f$).
- The maximum instantaneous rate of increase at $(1, 2)$ is $\|\nabla f(1, 2)\| = 2\sqrt{5}$.

---

## 4. Contour Lines & Perpendicularity Proof

A contour (level curve) at level $c > 0$ satisfies:
$$x^2 + y^2 = c$$
which is a circle centered at $(0, 0)$ of radius $r = \sqrt{c}$. Examples shown in the animation:
- $c = 1 \implies r = 1$
- $c = 4 \implies r = 2$
- $c = 5 \implies r = \sqrt{5} \approx 2.236$ (passes directly through $P=(1,2)$)
- $c = 9 \implies r = 3$
- $c = 16 \implies r = 4$

Parameterizing the circle of radius $r$ by $\mathbf{r}(t) = (r\cos t, r\sin t)$ (or taking any smooth curve $(x(s), y(s))$ along $x^2 + y^2 = c$):
$$\frac{d}{ds}\left(x(s)^2 + y(s)^2\right) = 2x\,x'(s) + 2y\,y'(s) = 0 \implies \nabla f(x, y) \cdot \mathbf{r}'(s) = 0.$$
Specifically, a tangent vector to the circle $x^2 + y^2 = c$ at $(x, y)$ is $\mathbf{t} = (-y, x)$, and:
$$\nabla f(x, y) \cdot (-y, x) = (2x)(-y) + (2y)(x) = -2xy + 2xy = 0.$$
At $P = (1, 2)$, $\nabla f(1, 2) = (2, 4)$ and $\mathbf{t} = (-2, 1)$:
$$(2, 4) \cdot (-2, 1) = -4 + 4 = 0.$$
Thus $\nabla f(1, 2)$ is strictly perpendicular (normal) to the contour circle $x^2 + y^2 = 5$ at $(1, 2)$ (since $\nabla f(1, 2) \neq \mathbf{0}$).

---

## 5. Automated Verification Check

Run `python Code/verify_math.py` (with the project virtual environment) to verify all analytic formulas against numerical central differences, directional derivative maximization, contour curve evaluation, and dot-product orthogonality checks.

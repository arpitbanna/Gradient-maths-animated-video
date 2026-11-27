"""
Independent symbolic and numerical verification of all mathematical claims
in the M3 Gradient Animation project for f(x, y) = x^2 + y^2.
"""

import math
from dataclasses import dataclass


@dataclass
class VerificationResult:
    name: str
    expected: str
    computed: str
    passed: bool


def f(x: float, y: float) -> float:
    return x**2 + y**2


def grad_f(x: float, y: float) -> tuple[float, float]:
    return (2.0 * x, 2.0 * y)


def norm(v: tuple[float, float]) -> float:
    return math.hypot(v[0], v[1])


def dot(a: tuple[float, float], b: tuple[float, float]) -> float:
    return a[0] * b[0] + a[1] * b[1]


def run_verification() -> list[VerificationResult]:
    results: list[VerificationResult] = []
    px, py = 1.0, 2.0

    # 1. Function value at P = (1, 2)
    z_val = f(px, py)
    results.append(
        VerificationResult(
            "Function value f(1, 2)",
            "5.0",
            f"{z_val}",
            math.isclose(z_val, 5.0, rel_tol=1e-12),
        )
    )

    # 2. Partial derivatives via central finite difference check
    eps = 1e-6
    df_dx_num = (f(px + eps, py) - f(px - eps, py)) / (2 * eps)
    df_dy_num = (f(px, py + eps) - f(px, py - eps)) / (2 * eps)
    gx, gy = grad_f(px, py)
    results.append(
        VerificationResult(
            "Partial derivative df/dx at (1, 2)",
            "2.0",
            f"analytic={gx}, numeric={df_dx_num:.8f}",
            math.isclose(gx, 2.0, abs_tol=1e-12) and math.isclose(gx, df_dx_num, abs_tol=1e-7),
        )
    )
    results.append(
        VerificationResult(
            "Partial derivative df/dy at (1, 2)",
            "4.0",
            f"analytic={gy}, numeric={df_dy_num:.8f}",
            math.isclose(gy, 4.0, abs_tol=1e-12) and math.isclose(gy, df_dy_num, abs_tol=1e-7),
        )
    )

    # 3. Gradient magnitude ||grad f(1, 2)|| = sqrt(20) = 2*sqrt(5)
    mag = norm((gx, gy))
    expected_mag = 2.0 * math.sqrt(5.0)
    results.append(
        VerificationResult(
            "Gradient magnitude ||grad f(1, 2)||",
            f"2*sqrt(5) = {expected_mag:.10f}",
            f"{mag:.10f}",
            math.isclose(mag, expected_mag, rel_tol=1e-12),
        )
    )

    # 4. Unit gradient vector u_max = (1/sqrt(5), 2/sqrt(5))
    u_max = (gx / mag, gy / mag)
    expected_u = (1.0 / math.sqrt(5.0), 2.0 / math.sqrt(5.0))
    u_norm = norm(u_max)
    results.append(
        VerificationResult(
            "Unit gradient direction u_max",
            f"({expected_u[0]:.10f}, {expected_u[1]:.10f}), norm=1.0",
            f"({u_max[0]:.10f}, {u_max[1]:.10f}), norm={u_norm:.10f}",
            math.isclose(u_max[0], expected_u[0], rel_tol=1e-12)
            and math.isclose(u_max[1], expected_u[1], rel_tol=1e-12)
            and math.isclose(u_norm, 1.0, rel_tol=1e-12),
        )
    )

    # 5. Directional derivative optimality over 360 angles
    max_dir_deriv = -float("inf")
    best_angle = 0.0
    for deg in range(3600):
        theta = math.radians(deg / 10.0)
        u = (math.cos(theta), math.sin(theta))
        d_u = dot((gx, gy), u)
        if d_u > max_dir_deriv:
            max_dir_deriv = d_u
            best_angle = theta
    d_umax = dot((gx, gy), u_max)
    results.append(
        VerificationResult(
            "Maximum directional derivative D_u f(1, 2)",
            f"{expected_mag:.10f}",
            f"at u_max={d_umax:.10f}, grid_max={max_dir_deriv:.10f}",
            math.isclose(d_umax, expected_mag, rel_tol=1e-12)
            and max_dir_deriv <= d_umax + 1e-12,
        )
    )

    # 6. Contour equations & radii for c in {1, 4, 9, 16} and c=5
    contour_checks = []
    for c in [1, 4, 5, 9, 16]:
        r = math.sqrt(c)
        val_on_circle = f(r * math.cos(0.7), r * math.sin(0.7))
        contour_checks.append(math.isclose(val_on_circle, c, rel_tol=1e-12))
    results.append(
        VerificationResult(
            "Contour curves x^2 + y^2 = c for c in {1, 4, 5, 9, 16}",
            "All sampled points satisfy f(x,y) == c",
            f"all_passed={all(contour_checks)}",
            all(contour_checks),
        )
    )

    # 7. Perpendicularity: grad f(x,y) . (-y, x) == 0
    tangent_at_p = (-py, px)
    ortho_dot_p = dot((gx, gy), tangent_at_p)
    general_dots = [
        dot(grad_f(x, y), (-y, x))
        for x, y in [(1.0, 2.0), (-1.5, 0.8), (3.0, -2.0), (0.0, 2.0)]
    ]
    results.append(
        VerificationResult(
            "Perpendicularity grad f(x,y) . (-y, x) = 0",
            "0.0",
            f"at (1,2): {ortho_dot_p:.2e}; all samples max |dot|={max(abs(d) for d in general_dots):.2e}",
            all(math.isclose(d, 0.0, abs_tol=1e-12) for d in general_dots),
        )
    )

    return results


if __name__ == "__main__":
    all_results = run_verification()
    all_ok = True
    print("=== M3 Gradient Mathematical Verification ===")
    for item in all_results:
        status = "PASS" if item.passed else "FAIL"
        print(f"[{status}] {item.name}")
        print(f"       Expected: {item.expected}")
        print(f"       Computed: {item.computed}")
        all_ok = all_ok and item.passed

    if not all_ok:
        raise SystemExit(1)
    print("\nAll mathematical checks passed successfully.")

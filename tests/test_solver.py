"""Check the page's solver against closed-form seepage solutions."""
import math
from pathlib import Path

from playwright.sync_api import sync_playwright
from scipy.special import ellipk

html = (Path(__file__).parent.parent / "index.html").read_text(encoding="utf-8")
end = "}\n</script></body>"
assert html.count(end) == 1
html = html.replace(end, "window.__solve = o => { const s = solve({...DEF, ...o}); return [s.Q, s.exit]; };\n" + end)


def shape(m):
    """q/(kH) for modulus m; scipy's ellipk takes m squared."""
    return ellipk(1 - m * m) / (2 * ellipk(m * m))


def check(name, got, exact, tol):
    err = got / exact - 1
    print(f"{name:34s} {got:.4f}  ref {exact:.4f}  {err:+.2%}")
    assert abs(err) <= tol, name


with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    errors = []
    page.on("pageerror", lambda e: errors.append(str(e)))
    page.set_content(html, wait_until="domcontentloaded")
    page.wait_for_function("window.__solve")

    def solve(**o):
        return page.evaluate("o => __solve(o)", {"D": 0, "s1": 0, "s2": 0, **o})

    for B, T, r in [(20, 10, 1), (40, 10, 1), (20, 10, 4)]:
        exact = shape(math.tanh(math.pi * B / math.sqrt(r) / (4 * T)))
        check(f"Flat base B={B} T={T} kh/kv={r}", solve(B=B, T=T, r=r)[0], exact, 0.02)

    q, exit_gradient = solve(B=0.02, T=40, s1=4, x1=0.01)
    check("Sheet pile discharge", q, shape(math.sin(math.pi * 4 / 80)), 0.02)
    check("Sheet pile exit gradient", exit_gradient, 1 / (math.pi * 4), 0.05)
    # Unequal beds. References: extrapolated uniform-grid finite differences (0.5 m and 0.25 m).
    sec = dict(B=24, T=18, x1=0, x2=24)
    for o, ref in [
        (dict(zd=-4, D=5.5, s1=5, s2=3), 0.2491),
        (dict(zu=5, D=2, s1=5), 0.3114),
        (dict(zu=-3, zd=2, D=4, s1=6), 0.2755),
        (dict(zu=3, zd=-2, D=2, s1=6, s2=4), 0.2937),
    ]:
        check(f"Beds {o.get('zu', 0)} / {o.get('zd', 0)} m", solve(**sec, **o)[0], ref, 0.01)

    assert not errors, errors
    browser.close()
print("All checks passed")

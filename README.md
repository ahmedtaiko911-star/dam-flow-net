# Dam flow net explorer

An interactive flow net for seepage under a concrete dam, with guided lessons from age 11 to master's level. It is one HTML file with no build step.

## Use it

Open `index.html` in a current version of Chrome, Edge or Firefox. It works offline, except that the text font falls back to a system one.

- **Learn:** 25 lessons at five levels, with tasks checked against the live model, questions, and flow net sketching. Link to a level with `#ages-11-14`, `#ages-15-18`, `#undergraduate`, `#design` or `#masters`.
- **Workbench:** drag or type the water levels, base, cutoffs and soil. Results include seepage, uplift, exit gradient and piping safety factor. Zoom with the wheel, a pinch or the buttons.

Progress and the workbench section are stored in the browser only.

## Method

Steady 2D seepage in homogeneous soil, solved for head by finite volumes on a graded mesh with a banded Cholesky factorisation. The stream function comes from summing face fluxes. Anisotropy (kh/kv) is supported, and the master's level includes a lognormal random field Monte Carlo.

The dam, cutoffs and lower layer are impervious, and ground level is the same on both sides. For study and preliminary checks, not final design.

## Tests

`tests/test_solver.py` compares discharge with exact conformal mapping solutions, and the exit gradient of a sheet pile with the deep-soil solution.

```
pip install playwright scipy
playwright install chromium
python tests/test_solver.py
```

## References

- Lane, E. W. (1935). Security from under-seepage: masonry dams on earth foundations. *Transactions ASCE*, 100.
- Griffiths, D. V. and Fenton, G. A. (1993). Seepage beneath water retaining structures founded on spatially random soil. *Géotechnique*, 43(4).

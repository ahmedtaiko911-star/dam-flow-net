# Dam flow net explorer

An interactive flow net for seepage under a concrete dam, with guided lessons at five levels, from first ideas to advanced theory. It is one HTML file with no build step.

## Use it

Open `index.html` in a current version of Chrome, Edge or Firefox. It works offline, except that the text font falls back to a system one.

- **Learn:** 25 lessons at five levels, with tasks checked against the live model, questions, and flow net sketching. Link to a level with `#level-1` to `#level-5`.
- **Workbench:** drag or type the water levels, bed levels, base, cutoffs and soil. Results include seepage, uplift, exit gradient and piping safety factor. Zoom with the wheel, a pinch or the buttons. The analysis mesh can be shown, at three densities.

Progress and the workbench section are stored in the browser only.

## Method

Steady 2D seepage in homogeneous soil, solved for head by finite volumes on a graded mesh with a banded Cholesky factorisation. The stream function comes from summing face fluxes. The moving dots travel at the pore water speed, v = k·i/n, under a time-lapse scale shown on the drawing; porosity n comes from the saturated unit weight with Gs = 2.67. The effect at the toe is graded by the ratio of exit speed to critical speed, from gentle seepage to a violent boil; speed and width are calculated, the motion is illustrative. Anisotropy (kh/kv) is supported, and level 5 includes a lognormal random field Monte Carlo.

The dam, cutoffs and lower layer are impervious, and each bed is flat. The upstream and downstream bed levels can differ. For study and preliminary checks, not final design.

## Tests

`tests/test_solver.py` compares discharge with exact conformal mapping solutions, the exit gradient of a sheet pile with the deep-soil solution, and four sections with unequal beds with independent finite difference results.

```
pip install playwright scipy
playwright install chromium
python tests/test_solver.py
```

## References

- Lane, E. W. (1935). Security from under-seepage: masonry dams on earth foundations. *Transactions ASCE*, 100.
- Griffiths, D. V. and Fenton, G. A. (1993). Seepage beneath water retaining structures founded on spatially random soil. *Géotechnique*, 43(4).

## License

MIT. See `LICENSE`.

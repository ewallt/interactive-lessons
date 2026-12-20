# Validation

Run `node --test tests/*.test.js` from the root. This checks the independent answer key, all six group states and the controller with a simulated DOM. It cannot assess typography or touch behavior.

For browser tests, start the local server as described in the README. In a Python environment with Playwright and Chromium installed run `python tests/browser.py`. The script checks 375×812 and 1280×800, colors, history, navigation, exploration, reduced motion and a timed replay.

On a real phone inspect each fixed label during motion, activate Back mid-turn, and enlarge text. On a new subject independently verify sources or computations. Compare all changed behavior to the written spec and record any unverified cases.

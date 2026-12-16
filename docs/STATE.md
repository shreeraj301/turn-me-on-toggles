# Turn Me On · current checkpoint

Status: Integration approved and underway on work/current.

Scope: Build the single-toggle-first offline review in this repository. Preserve the original six controls, Kinetic Serif, paired On, locked desktop and phone C. No deployment, loader, main update or new toggle.

Progress: Captured twelve original endpoints and grip bounds. The new standalone shell builds from product/ and the unchanged baseline. It includes swipe and keyboard navigation, live gallery, speed, fullscreen and routes. Paper Valley opens for review. No server is necessary.

Checks: Run `python3 scripts/verify.py` and `python3 product/build.py`. Open dist/Turn-Me-On.html locally. Smoke-tested opening each tile and operating the six switches in offline Chromium on desktop.

Open: Gesture, rotation, fullscreen, history, scale, performance and visual regression checks before delivery. Physical phones and screen readers remain unverified.

Next: Finish the desktop and touch acceptance tests against the integrated file, fix any regressions, then deliver the standalone review with QA evidence. The owner's go for this work is current.

"""Generates the static site pages from shared header/footer templates."""
import os

ROOT = os.path.dirname(os.path.abspath(__file__))

TABS = [
    ("Home", "index.html", "home"),
    ("Projects", "projects/index.html", "projects"),
    ("About", "about.html", "about"),
    ("Experience", "experience.html", "experience"),
    ("Contact", "contact.html", "contact"),
]


def page(path, title, active, body, desc):
    depth = path.count("/")
    pre = "../" * depth
    nav = "\n".join(
        f'<li><a href="{pre}{href}"{" aria-current=\"page\"" if key == active else ""}>{label}</a></li>'
        for label, href, key in TABS
    )
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} | Arnav Tevatia</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600;700&display=swap">
<link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
<a class="skip" href="#main">Skip to main content</a>
<header class="site">
  <div class="bar">
    <a class="brand" href="{pre}index.html">Arnav Tevatia<span>.</span></a>
    <nav class="tabs" aria-label="Main">
      <ul>
{nav}
      </ul>
    </nav>
  </div>
</header>
<main id="main">
{body}
</main>
<footer class="site">
  <div class="bar">
    <span>Arnav Tevatia, Cornell Engineering, Class of 2027</span>
    <span><a href="https://www.linkedin.com/in/arnav-tevatia">LinkedIn</a> · <a href="https://github.com/arnavtevatia">GitHub</a></span>
  </div>
</footer>
</body>
</html>
"""
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(html)


# ---------------- Home ----------------
HOME = """
<section class="hero">
  <div>
    <h1>I make models run fast and work on real machines.</h1>
    <p class="lede">I'm a Cornell CS senior focused on machine learning systems. I write GPU code, train models efficiently, and have built teleoperation software for real robots. I'm looking for a full-time role on a small robotics team.</p>
    <p class="lede">I run squash and engineering on the same loop: try, measure, adjust. <a href="about.html#loop">See how</a>.</p>
  </div>
  <aside class="hero-card" aria-label="About me">
    <img class="me" src="assets/arnav-card.webp" width="480" height="480" alt="Arnav Tevatia, with string lights in the background">
    <ul>
      <li>ML systems intern, Frontier Machines</li>
      <li>Captain, Cornell Division I Men's Squash</li>
    </ul>
  </aside>
</section>

<h2>Featured work</h2>
<div class="grid">
  <a class="card" href="projects/force-estimation.html">
    <img class="thumb" src="assets/thumb-insertion.jpg" alt="">
    <span><span class="tag">Robotics</span><span class="tag">Simulation</span></span>
    <div class="mini"><span class="cap">Pins seated safely</span><span class="k">Fixed depth</span><i style="width:67%" aria-hidden="true"></i><span class="v">67%</span><span class="k">Sensorless</span><i class="w" style="width:96%" aria-hidden="true"></i><span class="v">96%</span></div>
    <h3>Force sensing without a force sensor</h3>
    <p class="muted">Pins a simulated robot arm seats safely once it can feel force and retry. That matches a perfect sensor.</p>
    <span class="more">See the simulation</span>
  </a>
  <a class="card" href="projects/cuda-kernels.html">
    <img class="thumb" src="assets/thumb-cuda.png" alt="">
    <span><span class="tag">Speed</span><span class="tag">GPU code</span></span>
    <div class="mini"><span class="cap">One 4096 × 4096 multiply</span><span class="k">First</span><i style="width:100%" aria-hidden="true"></i><span class="v">2.5 s</span><span class="k">Final</span><i class="w" style="width:2.4%" aria-hidden="true"></i><span class="v">0.06 s</span></div>
    <h3>GPU kernels for transformer inference</h3>
    <p class="muted">The same math, rewritten four times until it ran 40 to 130 times faster.</p>
    <span class="more">See the speedup</span>
  </a>
  <a class="card" href="projects/lora-dora.html">
    <img class="thumb" src="assets/thumb-lora.png" alt="">
    <span><span class="tag">AI training</span><span class="tag">Efficiency</span></span>
    <div class="mini"><span class="cap">Settings trained</span><span class="k">Retrain all</span><i style="width:100%" aria-hidden="true"></i><span class="v">124M</span><span class="k">LoRA</span><i class="w" style="width:0.12%" aria-hidden="true"></i><span class="v">147K</span></div>
    <h3>Fine-tuning GPT-2 with LoRA and DoRA</h3>
    <p class="muted">Training an add-on 843 times smaller than the model, and getting a better result.</p>
    <span class="more">Compare the setups</span>
  </a>
</div>
<p><a class="btn ghost" href="projects/index.html">See all 5 projects</a></p>
"""

# ---------------- Projects index ----------------
PROJECTS = """
<h1>Work you can check</h1>
<p class="lede">Each page shows the problem, what I built, the measured result and the code.</p>
<div class="grid">
  <a class="card" href="force-estimation.html">
    <img class="thumb" src="../assets/thumb-insertion.jpg" alt="">
    <span><span class="tag">Simulation</span><span class="tag">Python, MuJoCo</span></span>
    <h3>Force sensing without a force sensor</h3>
    <p class="muted">Estimating contact force from a robot arm's own motors, then using it to seat pins in a socket.</p>
    <span class="more">See the simulation</span>
  </a>
  <a class="card" href="cuda-kernels.html">
    <img class="thumb" src="../assets/thumb-cuda.png" alt="">
    <span><span class="tag">CS 4787</span><span class="tag">CUDA, C++</span></span>
    <h3>GPU kernels for transformer inference</h3>
    <p class="muted">From a naive kernel to shared-memory tiling to TensorCores, benchmarked against PyTorch.</p>
    <span class="more">See the speedup</span>
  </a>
  <a class="card" href="lora-dora.html">
    <img class="thumb" src="../assets/thumb-lora.png" alt="">
    <span><span class="tag">CS 4782</span><span class="tag">PyTorch</span></span>
    <h3>LoRA and DoRA on GPT-2, from scratch</h3>
    <p class="muted">Parameter-efficient fine-tuning without any library, compared across six configurations.</p>
    <span class="more">Compare the setups</span>
  </a>
  <a class="card" href="gan-demo.html">
    <img class="thumb" src="../assets/thumb-gan.png" alt="">
    <span><span class="tag live">Interactive</span><span class="tag">JavaScript</span></span>
    <h3>GAN loss curves demo</h3>
    <p class="muted">A six-step interactive explainer of why the non-saturating loss trains faster.</p>
    <span class="more">Try it yourself</span>
  </a>
{CS3420_PROJ_CARD}</div>
"""

# ---------------- Force estimation ----------------
FORCE = """
<p class="crumb"><a href="index.html">All projects</a></p>
<h1>Force sensing without a force sensor</h1>
<p class="meta">Solo project, in simulation · Fall 2026 · Python, MuJoCo, scikit-learn, PyTorch</p>
<p class="lede">With no camera, a robot arm has to feel its way into a socket. Force sensors are the usual answer, but they cost money and break. I tested whether a simulated arm could do it using only its own motor torques and joint positions.</p>

<figure>
  <video id="insertion" class="clip" controls autoplay muted loop playsinline preload="metadata" poster="../assets/insertion-poster.jpg" aria-label="Simulated robot arm pushing a blue pin into a see-through socket, beside a live chart of the true force and the sensorless estimate. The pin jams three times. Each time the arm backs off and shifts sideways. On the fourth push the pin seats. The estimate follows the true force closely while the pin is being pushed.">
    <source media="(max-width: 600px)" src="../assets/insertion-tall.mp4" type="video/mp4">
    <source src="../assets/insertion.mp4" type="video/mp4">
    <a href="../assets/insertion.mp4">Watch the insertion video</a>
  </video>
  <script>if(matchMedia("(prefers-reduced-motion: reduce)").matches){var v=document.getElementById("insertion");v.autoplay=false;v.pause();}</script>
  <figcaption>One test trial in real time. The pin jams three times (yellow), and the fourth push seats it. The red line is the only force reading the robot gets.</figcaption>
</figure>

<table class="readout">
  <caption>100 simulated insertions the robot had never seen</caption>
  <thead><tr><th>What the robot feels with</th><th>Seated safely</th><th>Pushed too hard</th><th class="scale">Comparison</th></tr></thead>
  <tbody>
    <tr><td>Nothing (fixed push depth)</td><td>67%</td><td>33%</td><td class="scale" aria-hidden="true"><i style="width:67%"></i></td></tr>
    <tr><td>A perfect force sensor</td><td>96%</td><td>0%</td><td class="scale" aria-hidden="true"><i style="width:96%"></i></td></tr>
    <tr><td><b>My sensorless estimate</b></td><td class="win">96%</td><td class="win">0%</td><td class="scale" aria-hidden="true"><i class="w" style="width:96%"></i></td></tr>
  </tbody>
</table>
<p>The last two rows use the same depth check and retries, described below, so only the force signal differs. The sensorless robot succeeded and failed on exactly the same trials as the one with a perfect sensor. The four pins it couldn't seat, it reported as not seated. The retries matter too: without them, both force-sensing versions seated 82.</p>

<figure>
  <video id="compare" class="clip" controls autoplay muted loop playsinline preload="metadata" poster="../assets/insertion-compare-poster.jpg" aria-label="Two simulated runs of the same trial, side by side, above or beside a chart of the true force on the pin. Without force feedback, the pin jams at the entry, the force climbs to more than twice the 40 newton limit, and the robot still reports the pin as seated. With the sensorless estimate, the robot backs off three times, stays under the limit and seats the pin on the fourth push.">
    <source media="(max-width: 600px)" src="../assets/insertion-compare-tall.mp4" type="video/mp4">
    <source src="../assets/insertion-compare.mp4" type="video/mp4">
    <a href="../assets/insertion-compare.mp4">Watch the comparison video</a>
  </video>
  <script>(function(){var v=document.getElementById("compare");if(matchMedia("(max-width: 600px)").matches)v.poster="../assets/insertion-compare-poster-tall.jpg";if(matchMedia("(prefers-reduced-motion: reduce)").matches){v.autoplay=false;v.pause();}})();</script>
  <figcaption>The same trial with and without force feedback. Without it, the robot pushes a jammed pin to more than twice the force limit, then reports it as seated.</figcaption>
</figure>

<h2>How it works</h2>
<ul>
  <li><b>Estimate the force.</b> A physics model predicts the torque each joint should need. Whatever is left over is read as contact.</li>
  <li><b>Check the depth.</b> A jammed pin pushes back as hard as a seated one, so the robot also checks how deep the pin is.</li>
  <li><b>Recover.</b> If the pin is stuck, the sideways force shows which way the hole is. The robot backs off 4 mm, shifts 2 mm that way and tries again, up to six times.</li>
</ul>

<h2>The surprise</h2>
<p>I expected the most accurate estimator to be the best one for the job. I added a small neural network to the physics model and trained it on an arm pressing a table, where it cut the error by 59%. Then I used it to insert pins, and it pushed past the force limit every time.</p>
<table class="readout">
  <caption>Same network, different training</caption>
  <thead><tr><th>Estimator</th><th>Error, pressing a table</th><th>Error, inserting a pin</th><th>Seated safely</th></tr></thead>
  <tbody>
    <tr><td>Physics model alone</td><td>1.52</td><td>1.09</td><td class="num">96%</td></tr>
    <tr><td>+ network trained on the table</td><td>0.63</td><td>1.21</td><td class="num">0%</td></tr>
    <tr><td>+ network trained on insertions</td><td>–</td><td>0.49</td><td class="num win">98%</td></tr>
  </tbody>
</table>
<p>The table-trained network had never seen an insertion. On the pins it was less accurate than the physics model alone and read about 7 N too low, so the robot stopped pushing too late. I retrained the same network on insertions, and it seated 98 of 100. The difference was what I had trained it on.</p>
<p>The physics model alone is still the version in my main result. On 100 trials, 98 and 96 are too close to call, and on arms unlike its training data the retrained network pushed too hard more often than any other version I tested there.</p>

<h2>What I got wrong first</h2>
<ul>
  <li><b>A result that was too good.</b> An early version beat the physics model by about 20 times. Almost all of that gap came from mistakes in my setup, such as one joint hitting its mechanical stop, which the network had simply memorized. I fixed the measurements and gave every simulated arm its own friction, mass and sensor errors. The honest gap is about 2.4 times.</li>
  <li><b>A spoiled test set.</b> I redesigned the recovery step after looking at failures in my test trials, so those trials could no longer test it. I threw out the numbers and ran new ones.</li>
</ul>

<h2>What this doesn't show yet</h2>
<p>Everything here is simulated, with one pin shape and a force limit I chose myself. The next step is a real arm, with a load cell under the socket to check the estimate.</p>

<details>
  <summary>Technical notes: learned corrections and unfamiliar arms</summary>
  <p>"Seated safely" means within 1 mm of the bottom, latch engaged, and never above 40 N averaged over 100 ms. The 95% interval on 96 of 100 is 90–98%. Both error columns are joint contact-torque RMSE in N·m: the first over whole table-pressing runs, the second over the moments of contact in 40 insertions held out from training.</p>
  <p>The plain estimate isn't perfect. In 200 trials on arms outside its tested range, it had 4 failures that a perfect sensor avoided, and one of those was a pin reported as seated when it wasn't.</p>
  <p>On those same 200 trials, the network retrained on insertions caused 10 overloads that a perfect sensor avoided. I also tried a correction that needs no contact data. Calibrating each arm from 4 seconds of free motion needs no contact labels, because the true contact force there is zero. It removed 30–60% of the model error, and on the unfamiliar arms it had 2–3 failures that the perfect sensor didn't.</p>
</details>

<p class="small muted">Code, data and full results: <a href="https://github.com/arnavtevatia/sensorless-force-estimation">github.com/arnavtevatia/sensorless-force-estimation</a>. I built it separately from my internship, using only public tools and simulated data.</p>
"""

# ---------------- Teleoperation ----------------
TELEOP = """
<p class="crumb"><a href="../experience.html">Experience</a></p>
<h1>Force feedback for robot teleoperation</h1>
<p class="meta">ML Systems Engineer Intern, Frontier Machines · Summer 2026 · Rust</p>
<p class="lede">When you steer a robot hand remotely, you can't feel how hard it's squeezing. I worked on giving that sense of touch back to the operator without adding a force sensor.</p>

<figure class="diagram">
  <picture>
    <source media="(max-width: 600px)" srcset="../assets/teleop-loop-tall.svg">
    <img src="../assets/teleop-loop.svg" alt="Diagram of the teleoperation loop. The operator moves a hand controller, which sends a move command to the robot arm and gripper, where my control code runs in its real-time system. The robot's existing signals feed a force estimate, made with no added sensor. The estimated force goes to the operator's controller, which pushes back so they can feel the grip, and the operator adjusts. The robot and the force estimate are highlighted as where my work went.">
  </picture>
  <figcaption>The loop I worked on. Signals the robot already has stand in for a dedicated force sensor, which would add cost, weight and wiring.</figcaption>
</figure>

<table class="readout">
  <caption>Before and after my changes</caption>
  <thead><tr><th>Measured</th><th>Before</th><th>After</th><th class="scale">Comparison</th></tr></thead>
  <tbody>
    <tr><td>Time from closing the gripper to a stable hold</td><td>4–5 s</td><td class="win">&lt; 0.6 s</td><td class="scale" aria-hidden="true"><i style="width:100%"></i><i class="w" style="width:13%"></i></td></tr>
    <tr><td>Force estimate error on held-out data</td><td class="words">Original estimate</td><td class="win">−22%</td><td class="scale" aria-hidden="true"><i style="width:100%"></i><i class="w" style="width:78%"></i></td></tr>
  </tbody>
</table>

<h2>What I worked on</h2>
<ul>
  <li>A sensorless force estimate: a physics model of the arm predicts the torque it should need, and the leftover is read as contact force.</li>
  <li>Force-controlled grasping, deployed into production on the robot's 300 Hz real-time control system, written in Rust.</li>
  <li>Benchmarking vision-language-action (VLA) models, including Physical Intelligence's pi0.5 and pi0.7 and NVIDIA GR00T, on live robot sessions.</li>
</ul>

<h2>Why it matters to me</h2>
<p>It was the first time my code ran on a physical machine, where a bug shows up as a robot doing the wrong thing.</p>

<p class="small muted">The rest of what I did that summer is on my <a href="../experience.html">experience page</a>. For a project on the same idea with public code, see <a href="force-estimation.html">force sensing without a force sensor</a>.</p>
"""

# ---------------- CUDA ----------------
CUDA = r"""
<p class="crumb"><a href="index.html">All projects</a></p>
<h1>GPU kernels for transformer inference</h1>
<p class="meta">CS 4787, Cornell · CUDA, C++, PyTorch</p>
<p class="lede">Language models spend most of their time multiplying large matrices. I wrote that operation on a GPU four times and measured each version.</p>

<table class="readout">
  <caption>My first version vs. my final version</caption>
  <thead><tr><th>Measured</th><th>v1 naive</th><th>v4 final</th><th class="scale">Comparison</th></tr></thead>
  <tbody>
    <tr><td>One 4096 × 4096 multiply</td><td>2.5 s</td><td class="win">0.06 s</td><td class="scale" aria-hidden="true"><i style="width:100%"></i><i class="w" style="width:2%"></i></td></tr>
    <tr><td>Speedup</td><td>1×</td><td class="win">40–130×</td><td class="scale note">depends on matrix size</td></tr>
    <tr><td>Rounding error</td><td>1 in 9K</td><td class="win">1 in 15B</td><td class="scale note">vs. a high-precision reference</td></tr>
  </tbody>
</table>
<p>Faster multiplies mean faster model answers and fewer GPUs to pay for. On a robot, they decide whether the model can react in time.</p>

<figure>
  <img src="../assets/cuda-benchmark.png" alt="Line chart on a log scale of runtime versus matrix size from 256 to 4096. The naive kernels (sgemm_p1, hgemm_p1) are slowest, reaching about 2.5 to 3.4 seconds at size 4096. Tiled kernels are several times faster. TensorCore kernels hgemm_p3 and hgemm_p4 are about 0.05 to 0.06 seconds at 4096. PyTorch's cuBLAS FP16 is fastest at about 0.003 seconds.">
  <figcaption>Runtime vs. matrix size (log scale, lower is faster). Each drop is one design change. PyTorch's cuBLAS is still fastest at large sizes.</figcaption>
</figure>

<h2>Four versions, one idea each</h2>
<table class="steps" role="table" aria-label="The four kernel versions">
  <thead role="rowgroup"><tr role="row"><th role="columnheader">Version</th><th role="columnheader">How it works</th><th role="columnheader">In plain language</th><th role="columnheader">Time</th></tr></thead>
  <tbody role="rowgroup">
    <tr role="row"><th scope="row" role="rowheader"><span>1. Naive</span><svg viewBox="5 0 176 60" role="img" aria-label="Every thread fetches every value from far-away memory itself"><rect x="6" y="6" width="9" height="9"/><circle cx="139" cy="10.5" r="4.5" class="fill"/><rect x="6" y="19" width="9" height="9"/><circle cx="139" cy="23.5" r="4.5" class="fill"/><rect x="6" y="32" width="9" height="9"/><circle cx="139" cy="36.5" r="4.5" class="fill"/><rect x="6" y="45" width="9" height="9"/><circle cx="139" cy="49.5" r="4.5" class="fill"/><path d="M15 10.5L134 10.5"/><path d="M15 10.5L134 23.5"/><path d="M15 10.5L134 36.5"/><path d="M15 10.5L134 49.5"/><path d="M15 23.5L134 10.5"/><path d="M15 23.5L134 23.5"/><path d="M15 23.5L134 36.5"/><path d="M15 23.5L134 49.5"/><path d="M15 36.5L134 10.5"/><path d="M15 36.5L134 23.5"/><path d="M15 36.5L134 36.5"/><path d="M15 36.5L134 49.5"/><path d="M15 49.5L134 10.5"/><path d="M15 49.5L134 23.5"/><path d="M15 49.5L134 36.5"/><path d="M15 49.5L134 49.5"/></svg></th><td role="cell">One thread per output value, reading straight from global memory</td><td role="cell" class="plain">Every worker walks to the warehouse for every single item.</td><td role="cell" class="time"><b>2.5 s</b>starting point</td></tr>
    <tr role="row"><th scope="row" role="rowheader"><span>2. Tiled</span><svg viewBox="5 0 176 60" role="img" aria-label="One tile is copied next to the threads, which then share it"><rect x="6" y="9" width="9" height="9"/><rect x="17" y="9" width="9" height="9"/><rect x="28" y="9" width="9" height="9"/><rect x="39" y="9" width="9" height="9"/><rect x="6" y="20" width="9" height="9"/><rect x="17" y="20" width="9" height="9"/><rect x="28" y="20" width="9" height="9"/><rect x="39" y="20" width="9" height="9"/><rect x="6" y="31" width="9" height="9"/><rect x="17" y="31" width="9" height="9"/><rect x="28" y="31" width="9" height="9"/><rect x="39" y="31" width="9" height="9"/><rect x="6" y="42" width="9" height="9"/><rect x="17" y="42" width="9" height="9"/><rect x="28" y="42" width="9" height="9"/><rect x="39" y="42" width="9" height="9"/><rect x="6" y="9" width="9" height="9" class="hot"/><rect x="17" y="9" width="9" height="9" class="hot"/><rect x="6" y="20" width="9" height="9" class="hot"/><rect x="17" y="20" width="9" height="9" class="hot"/><path class="go" d="M54 30H82M77 25l5 5-5 5"/><rect x="92" y="20" width="9" height="9" class="hot"/><rect x="103" y="20" width="9" height="9" class="hot"/><rect x="92" y="31" width="9" height="9" class="hot"/><rect x="103" y="31" width="9" height="9" class="hot"/><path d="M113 30L134 24"/><path d="M113 30L134 37"/><path d="M113 30L147 24"/><path d="M113 30L147 37"/><circle cx="139" cy="24" r="4.5" class="fill"/><circle cx="139" cy="37" r="4.5" class="fill"/><circle cx="152" cy="24" r="4.5" class="fill"/><circle cx="152" cy="37" r="4.5" class="fill"/></svg></th><td role="cell">Blocks of 256 threads share 16×16 tiles in fast on-chip memory</td><td role="cell" class="plain">A team brings a box back to their desk once, then reuses it 16 times.</td><td role="cell" class="time"><b>0.34 s</b>about 7× faster</td></tr>
    <tr role="row"><th scope="row" role="rowheader"><span>3. TensorCore</span><svg viewBox="5 0 176 60" role="img" aria-label="Two tiles go into dedicated matrix hardware and one result tile comes out"><rect x="6" y="7" width="9" height="9" class="hot"/><rect x="17" y="7" width="9" height="9" class="hot"/><rect x="6" y="18" width="9" height="9" class="hot"/><rect x="17" y="18" width="9" height="9" class="hot"/><rect x="6" y="33" width="9" height="9" class="hot"/><rect x="17" y="33" width="9" height="9" class="hot"/><rect x="6" y="44" width="9" height="9" class="hot"/><rect x="17" y="44" width="9" height="9" class="hot"/><path class="go" d="M30 17.5L58 26M30 43L58 34"/><rect x="64" y="12" width="36" height="36" class="fill"/><path class="pin" d="M70 12V7M70 48v5"/><path class="pin" d="M78 12V7M78 48v5"/><path class="pin" d="M86 12V7M86 48v5"/><path class="pin" d="M94 12V7M94 48v5"/><path class="go" d="M106 30h20M121 25l5 5-5 5"/><rect x="134" y="20" width="9" height="9" class="hot"/><rect x="145" y="20" width="9" height="9" class="hot"/><rect x="134" y="31" width="9" height="9" class="hot"/><rect x="145" y="31" width="9" height="9" class="hot"/></svg></th><td role="cell">WMMA instructions run the multiply on dedicated matrix hardware</td><td role="cell" class="plain">Hand the job to a machine built for exactly this task.</td><td role="cell" class="time"><b>0.05 s</b>about 6× faster again</td></tr>
    <tr role="row"><th scope="row" role="rowheader"><span>4. Mixed precision</span><svg viewBox="5 0 176 60" role="img" aria-label="The same hardware, but the running totals are stored in wider numbers"><rect x="6" y="7" width="9" height="9" class="hot"/><rect x="17" y="7" width="9" height="9" class="hot"/><rect x="6" y="18" width="9" height="9" class="hot"/><rect x="17" y="18" width="9" height="9" class="hot"/><rect x="6" y="33" width="9" height="9" class="hot"/><rect x="17" y="33" width="9" height="9" class="hot"/><rect x="6" y="44" width="9" height="9" class="hot"/><rect x="17" y="44" width="9" height="9" class="hot"/><path class="go" d="M30 17.5L58 26M30 43L58 34"/><rect x="64" y="12" width="36" height="36" class="fill"/><path class="pin" d="M70 12V7M70 48v5"/><path class="pin" d="M78 12V7M78 48v5"/><path class="pin" d="M86 12V7M86 48v5"/><path class="pin" d="M94 12V7M94 48v5"/><path class="go" d="M106 30h20M121 25l5 5-5 5"/><rect x="134" y="20" width="38" height="9" class="hot"/><rect x="134" y="31" width="38" height="9" class="hot"/></svg></th><td role="cell">Half-precision inputs, full-precision running sums</td><td role="cell" class="plain">About the same speed, but keep the running total exact so rounding errors don't pile up.</td><td role="cell" class="time"><b>0.06 s</b>error 1 in 70K → 1 in 15B</td></tr>
  </tbody>
</table>
<p class="small muted">Squares are numbers in memory, dots are threads, and the black chip is the TensorCore hardware. Times are for one 4096 × 4096 multiply in half precision, read from the chart above.</p>

<details>
  <summary>Technical notes: accuracy checks and what I'd do next</summary>
  <p>I checked every kernel against a high-precision reference. Version 1 was off by about 1 in 9,000 and version 3 by about 1 in 70,000. Keeping the running sum in full precision (version 4) cut that to about 1 in 15 billion at essentially the same speed as version 3, the same trade-off that makes mixed-precision training work.</p>
  <p>cuBLAS still wins at large sizes because of techniques I left out on purpose: register blocking, staging TensorCore inputs in shared memory, double buffering, avoiding bank conflicts, and autotuning per GPU. Those are my next steps, roughly in order of payoff.</p>
</details>

<details>
  <summary>See the TensorCore kernel (CUDA)</summary>
<pre><code>__global__ void hgemm_p3_kernel(const __half* A, const __half* B, __half* C,
                                const size_t M, const size_t N, const size_t K) {
  // each block is a single warp that computes one 16x16 tile of C
  const int row = blockIdx.x * 16;
  const int col = blockIdx.y * 16;

  wmma::fragment&lt;wmma::matrix_a, 16, 16, 16, half, wmma::row_major&gt; a_frag;
  wmma::fragment&lt;wmma::matrix_b, 16, 16, 16, half, wmma::col_major&gt; b_frag;
  wmma::fragment&lt;wmma::accumulator, 16, 16, 16, half&gt; c_frag;
  wmma::fill_fragment(c_frag, __float2half(0.0f));

  for (int k0 = 0; k0 &lt; (int)K; k0 += 16) {
    const half* tile_A = reinterpret_cast&lt;const half*&gt;(A + row * K + k0);
    // read B (N x K, row-major) as B^T (K x N, col-major): no transpose needed
    const half* tile_B = reinterpret_cast&lt;const half*&gt;(B + col * K + k0);
    wmma::load_matrix_sync(a_frag, tile_A, K);
    wmma::load_matrix_sync(b_frag, tile_B, K);
    wmma::mma_sync(c_frag, a_frag, b_frag, c_frag);  // runs on TensorCores
  }
  // ... store c_frag to C
}</code></pre>
</details>

<p class="small muted">Full source and benchmark script: <a href="https://github.com/arnavtevatia/cuda-transformer-inference-optimization">github.com/arnavtevatia/cuda-transformer-inference-optimization</a></p>
"""

# ---------------- LoRA ----------------
LORA = """
<p class="crumb"><a href="index.html">All projects</a></p>
<h1>Fine-tuning GPT-2 with LoRA and DoRA, from scratch</h1>
<p class="meta">CS 4782 Deep Learning, Cornell · PyTorch</p>
<p class="lede">Adapting a language model usually means retraining all 124 million of its settings. LoRA trains a tiny add-on instead. I built LoRA and its extension DoRA from scratch and compared six setups.</p>

<table class="readout">
  <caption>Retraining everything vs. a LoRA add-on</caption>
  <thead><tr><th>Measured</th><th>Full fine-tune</th><th>LoRA r=4</th><th class="scale">Comparison</th></tr></thead>
  <tbody>
    <tr><td>Settings trained</td><td>124M</td><td class="win">147K</td><td class="scale" aria-hidden="true"><i style="width:100%"></i><i class="w" style="width:.5%"></i></td></tr>
    <tr><td>Perplexity (lower is better)</td><td>32.13</td><td class="win">25.65</td><td class="scale" aria-hidden="true"><i style="width:100%"></i><i class="w" style="width:80%"></i></td></tr>
  </tbody>
</table>
<p>Perplexity measures how surprised a model is by new text. An add-on 843 times smaller than the model beat retraining all of it, so each new task is cheaper to train and store. My DoRA extension did slightly better still, reaching 25.22 at r=8.</p>

<table class="strip">
  <caption>Perplexity for all six setups on WikiText-2 (lower is better)</caption>
  <thead><tr><th>Setup</th><th class="axis"><span class="sr">Perplexity</span><i style="left:0.0%" aria-hidden="true">24</i><i style="left:28.6%" aria-hidden="true">28</i><i style="left:57.1%" aria-hidden="true">32</i><i style="left:85.7%" aria-hidden="true">36</i></th><th>Settings trained</th><th>Peak memory, MB</th></tr></thead>
  <tbody>
    <tr><td>Frozen GPT&#8209;2<small>no training</small></td><td class="plot"><b style="left:86.3%">36.08</b></td><td>0</td><td>–</td></tr>
    <tr><td>Full fine&#8209;tune<small>retrain everything</small></td><td class="plot"><b style="left:58.1%">32.13</b></td><td>124,440K</td><td>5,753</td></tr>
    <tr class="w"><td>LoRA r=4<small>smallest add-on</small></td><td class="plot"><b style="left:11.8%">25.65</b></td><td>147K</td><td>4,118</td></tr>
    <tr class="w"><td>LoRA r=8</td><td class="plot"><b style="left:9.0%">25.26</b></td><td>295K</td><td>4,120</td></tr>
    <tr class="w"><td>DoRA r=4</td><td class="plot"><b style="left:10.7%">25.50</b></td><td>166K</td><td>4,227</td></tr>
    <tr class="w"><td>DoRA r=8<small>best score</small></td><td class="plot"><b style="left:8.7%">25.22</b></td><td>313K</td><td>4,228</td></tr>
  </tbody>
</table>
<p class="small muted">The dashed line marks full fine-tuning. Every add-on lands well to the left of it, while training under 0.3% as many settings.</p>

<h2>The surprise</h2>
<p>I expected LoRA to match full fine-tuning, not beat it. The curves show why: full fine-tuning starts memorizing the small training set after one epoch, while the small add-on can't, so it generalizes better.</p>
<figure>
  <img src="../assets/lora-curves.png" alt="Line chart of validation perplexity over three epochs. Full fine-tuning gets worse, rising from about 27.8 to 32.1, while all four LoRA and DoRA setups keep improving, ending between 25.2 and 25.7.">
  <figcaption>Validation perplexity by epoch. Full fine-tuning gets worse after epoch 1 while the adapters keep improving.</figcaption>
</figure>

<h2>How I made sure it was right</h2>
<ul>
  <li><strong>Parameter audit:</strong> confirmed only the adapter weights could change during training.</li>
  <li><strong>Equivalence check:</strong> confirmed the adapted model's output matched the original GPT-2 exactly before training started.</li>
</ul>

<h2>What's next</h2>
<p>DoRA beat LoRA at the same size every time, but by less than the original paper reports on much larger models. Whether that gap grows with model size is the question I'd test next.</p>

<h2>My poster</h2>
<object class="pdf" data="../assets/lora-dora-poster.pdf" type="application/pdf" aria-label="LoRA and DoRA project poster (PDF)">
  <p>Your browser can't show the poster here. <a href="../assets/lora-dora-poster.pdf">Open the poster PDF</a>.</p>
</object>

<p class="small muted">Full source, report and poster: <a href="https://github.com/arnavtevatia/lora-dora-gpt2">github.com/arnavtevatia/lora-dora-gpt2</a></p>
"""

# ---------------- GAN ----------------
GAN = """
<p class="crumb"><a href="index.html">All projects</a></p>
<h1>Why GANs use a different loss</h1>
<p class="meta">Interactive explainer · HTML, CSS, JavaScript</p>
<p class="lede">The textbook GAN loss gives the generator almost no signal early in training, when it needs help most. This demo lets you see that problem and the fix.</p>

<p>Think of a student who gets almost no feedback while they're worst at a skill. The fix flips that, so feedback is strongest early on.</p>

<figure class="demo" id="gan-demo" aria-label="Live interactive demo">
  <div class="demo-bar">
    <span class="live-dot">Live demo</span>
    <span class="hint">Click the numbered steps, press Play, and hover over the chart.</span>
    <a href="https://arnavtevatia.github.io/gan-loss-demo/" target="_blank" rel="noopener">Full screen ↗</a>
  </div>
  <iframe src="https://arnavtevatia.github.io/gan-loss-demo/" title="Interactive GAN loss curves demo" loading="lazy"></iframe>
  <div class="demo-cue" aria-hidden="true">
    <i class="ring"></i>
    <svg viewBox="0 0 24 24"><path d="M5 2.5 L5 19 L9.2 15.2 L12 21.5 L14.8 20.3 L12.1 14.1 L17.8 14.1 Z" fill="#fff" stroke="#15171a" stroke-width="1.6" stroke-linejoin="round"/></svg>
    <span>Try it: it's interactive</span>
  </div>
</figure>
<script>
(function(){var d=document.getElementById("gan-demo");if(!d)return;
function done(){d.classList.add("touched");}
d.addEventListener("pointerenter",done,{once:true});d.addEventListener("touchstart",done,{once:true,passive:true});})();
</script>

<h2>What's mine and what isn't</h2>
<p>The non-saturating loss is not my idea. Goodfellow et al. proposed it in the original GAN paper (2014). What I made is this demo and its explanations: the design, the visuals, the simulation and the code.</p>

<h2>How it's built</h2>
<p>Six steps: the two losses side by side, live gradient meters, proof both end in the same place, a speed race, a small training simulation, and free exploration.</p>
"""

# ---------------- About ----------------
ABOUT = """
<h1>The team I'm looking for</h1>
<p class="lede">I work best with clear standards, direct feedback and short loops between trying something and seeing whether it worked. That's what a good squash team runs on, and it's what I want in an engineering team: small enough that everyone owns something real, and close enough to hardware that problems show up fast.</p>

<div class="two settings">
  <div>
    <div class="photos">
      <img src="assets/squash-portrait.jpg" width="800" height="1000" alt="Arnav in a grey Cornell Squash polo, arms crossed, holding a racquet against a red backdrop">
      <img src="assets/squash-court.jpg" width="1416" height="797" alt="Arnav on a squash court in a dark Cornell shirt and protective eyewear, racquet in hand, looking up between shots">
    </div>
    <h2>On the court</h2>
    <p>I became captain as a junior, after we graduated eight seniors, and helped a young roster rebuild its standards. I coordinate training and recruitment for 15+ athletes, and won Team USA gold at the 2022 Pan American Junior Games.</p>
  </div>
  <div>
    <div class="photos one">
      <img src="assets/insertion-loop.jpg" width="1600" height="600" alt="A simulated robot seating a blue pin in a see-through socket, beside a chart of the force on the pin. Three shaded bands mark where the pin jammed and the robot backed off and shifted before trying again.">
    </div>
    <h2>In the lab</h2>
    <p>I change one thing at a time and trust the measurement over the hope. My <a href="projects/cuda-kernels.html">GPU kernels</a> went through four versions that way. My <a href="projects/force-estimation.html">simulated robot</a> works like that too: it jams, backs off, shifts and tries again.</p>
  </div>
</div>

<section id="loop" class="loop">
<h2>How I work</h2>
<p>I run squash and robotics on the same habit: try something, look honestly at what happened, adjust, and repeat quickly.</p>
<figure class="diagram loop-svg">
  <picture>
    <source media="(max-width: 760px)" srcset="assets/squash-loop-tall.svg">
    <img src="assets/squash-loop.svg" alt="A circular four-step loop. 1, Try: in squash, run a drill with one intention; in robotics, run an experiment with one question. 2, Observe: watch where the ball lands and review the match; read the results and failure logs. 3, Adjust: change one thing, like serving a high lob; change one variable, like how hard the gripper closes. 4, Repeat: go again next practice with what you learned; run the next version and measure. Then back to Try.">
  </picture>
</figure>
</section>
"""

# ---------------- Contact ----------------
CONTACT = """
<h1>Let's talk</h1>
<p class="lede">I'm looking for a full-time software engineering role at a robotics or physical AI company, ideally lower in the stack. I can start as early as January 2027.</p>

<div class="grid">
  <a class="card" href="https://www.linkedin.com/in/arnav-tevatia">
    <h3>LinkedIn</h3>
    <p class="muted">The best way to reach me.</p>
    <span class="more">linkedin.com/in/arnav-tevatia</span>
  </a>
  <a class="card" href="https://github.com/arnavtevatia">
    <h3>GitHub</h3>
    <p class="muted">Source code for every project on this site.</p>
    <span class="more">github.com/arnavtevatia</span>
  </a>
</div>
"""

# ---------------- Experience ----------------
EXPERIENCE = """
<h1>Experience</h1>
<p class="lede">I've worked on robots, energy markets and web products, and I'm now doing research on parallel optimization. The common thread is making systems faster and finding out why they fail.</p>

<ol class="xp">
  <li>
    <div class="when"><span class="tag live">Now</span>Sep 2026 – present<br>Ithaca, NY · part-time</div>
    <div>
      <h3>Undergraduate Researcher</h3>
      <p class="org">Bindel Research Group, Cornell Bowers CIS</p>
      <p>Some optimization problems are slow because every trial is an expensive simulation. In our framework, a cheap approximate model picks which trials to run next, and those trials run across many workers at once.</p>
      <ul>
        <li>Building a Rust framework for asynchronous parallel optimization with a small team of students.</li>
        <li>Extending POAP (Plumbing for Optimization with Asynchronous Parallelism), Professor David Bindel's open-source Python framework, into Rust.</li>
        <li>Studying related orchestration tools, libEnsemble and Ax, to shape the framework's interfaces and its controller and worker design.</li>
        <li>Presenting progress at weekly group meetings with Professor Bindel and fellow researchers.</li>
      </ul>
      <p class="stack">Rust · Python · parallel computing</p>
    </div>
  </li>
  <li>
    <div class="when">May – Aug 2026<br>Mountain View, CA · on-site</div>
    <div>
      <h3>ML Systems Engineer Intern</h3>
      <p class="org">Frontier Machines</p>
      <p>I worked across the whole stack of a teleoperated robot fleet: the real-time control code, the video path to the operator's VR headset, the AI models driving the robots, and the hardware when it broke. <a href="projects/teleoperation.html">See how the force feedback works</a>.</p>
      <h4>Robot control</h4>
      <ul>
        <li>Deployed force-controlled grasping into production on a 300 Hz real-time Rust control stack, cutting close-to-hold time from 4–5 s to under 0.6 s.</li>
        <li>Designed a sensorless force-feedback system that estimates contact torque with no force/torque sensor, using a physics-informed residual over rigid-body dynamics. It cut held-out error by 22%.</li>
      </ul>
      <h4>Latency</h4>
      <ul>
        <li>Built a photosensor rig to measure glass-to-glass latency of the real-time VR teleoperation stack. Five independent methods converged on a 76 ms median floor, and I traced a phantom 50 ms gap to clock drift.</li>
        <li>Cut Jetson video encode latency from 19 ms to 7 ms with NVENC.</li>
      </ul>
      <h4>Models and data</h4>
      <ul>
        <li>Brought up JAX/XLA training and serving for Physical Intelligence's pi0.5 on a new-generation Blackwell GPU (RTX 5090, sm_120), resolving XLA/CUDA toolkit compatibility and tuning GPU memory fractions so training and serving could run at the same time.</li>
        <li>Built a relay that split live robot sessions 50/50 between two vision-language-action models with per-episode attribution, producing a 381-episode, 82.8 GiB A/B dataset for Physical Intelligence. Benchmarked pi0.5, pi0.7 and NVIDIA GR00T.</li>
      </ul>
      <h4>Reliability</h4>
      <ul>
        <li>Root-caused gripper lockups to a corrupted motor firmware zero offset using raw CAN register dumps, and traced session-killing USB/CAN dropouts to relay EMI.</li>
        <li>Built fleet-wide failure analytics over robot telemetry. This reframed the main failure mode from speed to grasp reliability and corrected a survivorship bias in the existing metric.</li>
      </ul>
      <p class="stack">Rust · JAX/XLA · CUDA · Jetson · NVENC · CAN · VR teleoperation</p>
    </div>
  </li>
  <li>
    <div class="when">Jun – Aug 2025<br>Houston, TX · on-site</div>
    <div>
      <h3>ML Engineer Intern</h3>
      <p class="org">Greenflash Infra</p>
      <p>Battery storage makes money by buying power when it's cheap and selling when it's expensive. I built the forecasts, data pipelines and backtests behind those decisions on the Texas grid (ERCOT).</p>
      <ul>
        <li>Built ML forecast engines in Python to predict solar and wind output for a 1 GW+ battery storage portfolio, optimizing energy arbitrage across 4 Texas locations.</li>
        <li>Designed and deployed ERCOT and NOAA API ingestion pipelines processing 100K+ market intervals for shadow dispatch and real-time strategy evaluation.</li>
        <li>Developed probabilistic pricing models for day-ahead and real-time markets using statistical analysis and risk modeling.</li>
        <li>Built backtesting frameworks in SQL and Pandas to compare trading strategies against the theoretical maximum revenue.</li>
        <li>Built automated pipelines to analyze market fundamentals across ERCOT, including pricing, liquidity and product interactions.</li>
      </ul>
      <p class="stack">Python · machine learning · SQL · Pandas · forecasting</p>
    </div>
  </li>
  <li>
    <div class="when">May – Aug 2024<br>SF Bay Area · hybrid</div>
    <div>
      <h3>Full Stack Engineer Intern</h3>
      <p class="org">Sense</p>
      <ul>
        <li>Expanded asynchronous ETL pipelines using Python, PostgreSQL, AWS and Datadog APM, improving data speed and stability by 25% while processing millions of records across customer systems.</li>
        <li>Designed performance dashboards in Grafana and implemented CI/CD testing frameworks, reducing downtime and improving monitoring visibility by 30%.</li>
        <li>Built and evaluated an LLM-powered response generation system, designing prompt templates and guardrails to improve relevance and reduce hallucinations across 10K+ historical recruiter conversations.</li>
        <li>Improved front-end performance through React-Redux optimization, lowering page latency for 50K+ users.</li>
      </ul>
      <p class="stack">Python · PostgreSQL · AWS · Datadog · Grafana · React · LLMs</p>
    </div>
  </li>
  <li>
    <div class="when">Jan 2019 – Aug 2023<br>Philadelphia, PA</div>
    <div>
      <h3>Junior National Team Member</h3>
      <p class="org">US Squash</p>
      <ul>
        <li>Selected to represent Team USA at the 2020 British Junior Open.</li>
        <li>Selected to represent Team USA in the individual and team events of the 2022 Pan American Junior Games, and won gold.</li>
      </ul>
      <p>More on how squash shapes the way I work is on the <a href="about.html">About</a> page.</p>
    </div>
  </li>
</ol>

<h2>Education</h2>
<p><strong>Cornell University, College of Engineering</strong>, Aug 2023 – May 2027<br>
B.S. Computer Science</p>
<p class="muted">Men's varsity squash captain · Founding member and e-board, Men of Color in Athletics (MOCA) · Student-Athlete Advisory Committee (SAAC)</p>

<h3>Relevant coursework</h3>
<div class="courses">
  <ul>
    <li><code>CS 5414</code>Distributed Systems</li>
    <li><code>CS 4414</code>Systems Programming</li>
    <li><code>CS 4787</code><a href="projects/cuda-kernels.html">Large-Scale Machine Learning</a></li>
    <li><code>CS 4782</code><a href="projects/lora-dora.html">Deep Learning</a></li>
    <li><code>CS 4820</code>Algorithms</li>
    <li><code>CS 3420</code><a href="projects/cs3420.html">Embedded Systems</a></li>
    <li><code>CS 4320</code>Databases</li>
    <li><code>CS 3110</code>Functional Programming</li>
  </ul>
  <ul>
    <li><code>AEP 3630</code>Electronic Circuits</li>
    <li><code>AEP 3200/4200</code>Mathematical Physics</li>
    <li><code>AEP 3610</code>Quantum Mechanics</li>
    <li><code>AEP 3330</code>Mechanics of Particles and Solid Bodies</li>
  </ul>
</div>
<p class="small muted">Course names link to the project I built in that class.</p>
"""

# ---------------- Reflex Duel (CS 3420 / ECE 3140) ----------------
CS3420_URL = "https://www.youtube-nocookie.com/embed/EYeT3OXSJQw"
CS3420_TITLE = "Reflex Duel"
CS3420_ONE_LINE = "A two-player reaction game on a microcontroller: hit the matching button before the light goes out."
CS3420 = f"""
<p class="crumb"><a href="index.html">All projects</a></p>
<h1>Reflex Duel: a two-player reaction game</h1>
<p class="meta">CS 3420 / ECE 3140 Embedded Systems, Cornell · with Parsa Tehranipoor · C, ARM assembly</p>
<p class="lede">A red or green light flashes after a random delay, and you have to hit the matching button before it goes out. Two players get the same conditions, and the higher score wins.</p>

<div class="video-wrap">
  <iframe src="{CS3420_URL}" title="Reflex Duel gameplay demo" loading="lazy" allow="encrypted-media; picture-in-picture" allowfullscreen></iframe>
</div>

<dl class="specs">
  <div><dt>Players</dt><dd>2, same conditions</dd></div>
  <div><dt>Rounds</dt><dd>30 each, 10 per level</dd></div>
  <div><dt>Difficulty</dt><dd>3 levels, shorter window each</dd></div>
  <div><dt>Real-time tasks</dt><dd>3 on one processor</dd></div>
</dl>

<p>The board has to catch every press on time while it also runs the lights and the display. A robot controller has the same problem.</p>

<h2>How a round works</h2>
<ol class="round">
  <li>After a random delay, the red or green light turns on for a short window.</li>
  <li>The player presses SW1 for red or SW3 for green. A correct press inside the window scores +1. A wrong button or an early press scores −1, so mashing doesn't pay.</li>
  <li>After 10 rounds the other player takes the same 10. Then the window shrinks for the next level: easy, medium, hard.</li>
  <li>After all three levels the display shows the winner: 1111 for player 1, 2222 for player 2, or 0000 for a tie.</li>
</ol>

<h2>How the board runs it</h2>
<figure class="flow">
  <svg class="wide" viewBox="0 0 520 570" role="img" aria-labelledby="rd-t">
  <title id="rd-t">System diagram. The PIT timer and the player buttons feed the EDF scheduler. The scheduler runs stimulus generation, which lights the red or green LED, and input polling, which reads SW1 and SW3. Both feed scoring, which gives +1 for the right button inside the window and −1 for a wrong or early press. Scoring updates the 4-digit LCD.</title>
  <defs><marker id="rd-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L8 5L1 9Z"/></marker></defs>
  <path class="e" d="M160 48H182"/><path class="e" d="M360 48H338"/><path class="e" d="M85 76V187"/><path class="e" d="M435 76V187"/><path class="e" d="M225 76V132H85V187"/><path class="e" d="M295 76V132H435V187"/><path class="e" d="M260 76V357"/><path class="e" d="M85 246V388H182"/><path class="e" d="M435 246V388H338"/><path class="e" d="M260 416V497"/>
  <g class="io"><rect x="10" y="20" width="150" height="56" rx="3"/><text x="85" y="44" class="t">PIT timer</text><text x="85" y="63" class="s">Hardware clock</text></g>
  <g class="core"><rect x="185" y="20" width="150" height="56" rx="3"/><text x="260" y="44" class="t">EDF scheduler</text><text x="260" y="63" class="s">Runs the 3 tasks</text></g>
  <g class="io"><rect x="360" y="20" width="150" height="56" rx="3"/><text x="435" y="44" class="t">SW1 / SW3</text><text x="435" y="63" class="s">Player buttons</text></g>
  <g class="task"><rect x="10" y="190" width="150" height="56" rx="3"/><text x="85" y="214" class="t">Stimulus</text><text x="85" y="233" class="s">Red or green LED</text></g>
  <g class="task"><rect x="360" y="190" width="150" height="56" rx="3"/><text x="435" y="214" class="t">Input polling</text><text x="435" y="233" class="s">SW1 / SW3 press</text></g>
  <g class="score"><rect x="185" y="360" width="150" height="56" rx="3"/><text x="260" y="384" class="t">Scoring</text><text x="260" y="403" class="s">+1 right, −1 wrong</text></g>
  <g class="out"><rect x="185" y="500" width="150" height="56" rx="3"/><text x="260" y="524" class="t">Score + LCD</text><text x="260" y="543" class="s">4-digit display</text></g>
</svg>
  <svg class="tall" viewBox="0 0 320 456" aria-hidden="true">
  <defs><marker id="rd-b" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L8 5L1 9Z"/></marker></defs>
  <path class="e" style="marker-end:url(#rd-b)" d="M120 66V103"/><path class="e" style="marker-end:url(#rd-b)" d="M200 66V103"/><path class="e" style="marker-end:url(#rd-b)" d="M40 66V199"/><path class="e" style="marker-end:url(#rd-b)" d="M280 66V199"/><path class="e" style="marker-end:url(#rd-b)" d="M110 162V199"/><path class="e" style="marker-end:url(#rd-b)" d="M210 162V199"/><path class="e" style="marker-end:url(#rd-b)" d="M160 162V295"/><path class="e" style="marker-end:url(#rd-b)" d="M120 258V295"/><path class="e" style="marker-end:url(#rd-b)" d="M200 258V295"/><path class="e" style="marker-end:url(#rd-b)" d="M160 354V391"/>
  <g class="io"><rect x="5" y="10" width="150" height="56" rx="3"/><text x="80" y="34" class="t">PIT timer</text><text x="80" y="53" class="s">Hardware clock</text></g>
  <g class="io"><rect x="165" y="10" width="150" height="56" rx="3"/><text x="240" y="34" class="t">SW1 / SW3</text><text x="240" y="53" class="s">Player buttons</text></g>
  <g class="core"><rect x="85" y="106" width="150" height="56" rx="3"/><text x="160" y="130" class="t">EDF scheduler</text><text x="160" y="149" class="s">Runs the 3 tasks</text></g>
  <g class="task"><rect x="5" y="202" width="150" height="56" rx="3"/><text x="80" y="226" class="t">Stimulus</text><text x="80" y="245" class="s">Red or green LED</text></g>
  <g class="task"><rect x="165" y="202" width="150" height="56" rx="3"/><text x="240" y="226" class="t">Input polling</text><text x="240" y="245" class="s">SW1 / SW3 press</text></g>
  <g class="score"><rect x="85" y="298" width="150" height="56" rx="3"/><text x="160" y="322" class="t">Scoring</text><text x="160" y="341" class="s">+1 right, −1 wrong</text></g>
  <g class="out"><rect x="85" y="394" width="150" height="56" rx="3"/><text x="160" y="418" class="t">Score + LCD</text><text x="160" y="437" class="s">4-digit display</text></g>
</svg>
  <figcaption>Redrawn from our course project page. One ARM Cortex-M0+ processor runs all three tasks, and the scheduler always runs the one with the nearest deadline first.</figcaption>
</figure>

<h2>My part</h2>
<ul>
  <li>Wrote the EDF real-time scheduler that runs the game's three tasks, including the ARM assembly that switches between them. I first built it for a course lab, then extended it for the game.</li>
  <li>Wrote most of the game itself: the hardware timer, the light stimulus, the button inputs and the difficulty levels.</li>
  <li>Led system debugging. Parsa built the LCD display and score tracking, and we integrated and tested together.</li>
</ul>

<h2>What was hard</h2>
<p>The board crashed on startup. We traced it to a timer set for the wrong clock speed, too little memory, and a display task that never gave the processor back.</p>

<details>
  <summary>Technical notes: the startup crash fixes</summary>
  <ul>
    <li>PIT load values recomputed for the 48 MHz clock (150000/15000 to 480000/48000).</li>
    <li>Heap raised from 0x800 to 0x2000 bytes so malloc would stop failing.</li>
    <li>Real-time stack raised from 20 to 100.</li>
    <li>task_display changed to run once and return, since its loop starved task_input.</li>
    <li>RNG bits shifted after the fixed seed kept choosing green.</li>
    <li>The SDK's slcd.c example left out of the build, since its own main() broke linking.</li>
  </ul>
  <p>Hardware: FRDM-KL46Z board (ARM Cortex-M0+), onboard LEDs, SW1 and SW3, segment LCD. Scheduling is EDF, built from my course lab version. Switching between tasks happens in ARM assembly: on each timer interrupt, the handler saves the running task's registers and loads the next one's.</p>
</details>

<details>
  <summary>See the difficulty progression (C)</summary>
<pre><code>// Each level shortens how long the light stays on
static unsigned int get_window(void) {{
    if (difficulty == EASY)   return WINDOW_EASY;
    if (difficulty == MEDIUM) return WINDOW_MEDIUM;
    return WINDOW_HARD;
}}

// In task_stimulus, after every round
if (current_player-&gt;rounds_completed &gt;= NUM_ROUNDS) {{
    if (state == PLAYER1_TURN) {{
        // ... show both scores, pause
        current_player = &amp;player2;
        player2.rounds_completed = 0;
        state = PLAYER2_TURN;
    }} else if (state == PLAYER2_TURN) {{
        if (difficulty == HARD) {{
            // All three difficulty rounds done
            state = GAME_OVER;
            // ... show final scores, pause
            if (player1.score &gt; player2.score) {{
                display_winner(1);
            }} else if (player2.score &gt; player1.score) {{
                display_winner(2);
            }} else {{
                display_winner(0);
            }}
        }} else {{
            // Advance difficulty, P1 goes again
            if (difficulty == EASY) difficulty = MEDIUM;
            else difficulty = HARD;
            current_player = &amp;player1;
            player1.rounds_completed = 0;
            player2.rounds_completed = 0;
            state = PLAYER1_TURN;
            // ... pause before the next level
        }}
    }}
}}</code></pre>
  <p class="small muted">Excerpt from game.c. Lines marked "..." only update the display or pause.</p>
</details>

<p class="small muted">Full write-up: <a href="https://pages.github.coecis.cornell.edu/ece3140-spr2026/at846-pt427/">course project page</a>, with testing notes for each part of the game.</p>
"""
CS3420_CARD = '''  <a class="card" href="{pre}cs3420.html">
    <img class="thumb" src="{a}assets/thumb-reflex.svg" alt="">
    <span><span class="tag">ECE 3140</span><span class="tag">C, ARM assembly</span></span>
    <h3>{t}</h3>
    <p class="muted">{d}</p>
    <span class="more">Watch the demo</span>
  </a>
'''
PROJECTS = PROJECTS.replace("{CS3420_PROJ_CARD}", CS3420_CARD.format(pre="", a="../", t=CS3420_TITLE, d=CS3420_ONE_LINE))
page("projects/cs3420.html", "Reflex Duel", "projects", CS3420, CS3420_ONE_LINE)

page("index.html", "Home", "home", HOME, "Arnav Tevatia, Cornell CS senior building ML systems for robotics and physical AI.")
page("projects/index.html", "Projects", "projects", PROJECTS, "Engineering projects by Arnav Tevatia.")
page("projects/force-estimation.html", "Sensorless force estimation", "projects", FORCE, "A simulated robot arm that inserts a pin with no force sensor, by Arnav Tevatia.")
page("projects/teleoperation.html", "Teleoperation force feedback", "experience", TELEOP, "Force feedback for robot teleoperation, ML systems internship at Frontier Machines.")
page("projects/cuda-kernels.html", "GPU kernels", "projects", CUDA, "CUDA matrix multiply kernels for transformer inference.")
page("projects/lora-dora.html", "LoRA and DoRA", "projects", LORA, "LoRA and DoRA fine-tuning on GPT-2 from scratch.")
page("projects/gan-demo.html", "GAN loss demo", "projects", GAN, "Interactive explainer of the non-saturating GAN loss.")
page("about.html", "About", "about", ABOUT, "How squash captaincy and robotics engineering connect for Arnav Tevatia.")
page("contact.html", "Contact", "contact", CONTACT, "Contact Arnav Tevatia.")
page("experience.html", "Experience", "experience", EXPERIENCE, "Work experience, research, education and coursework of Arnav Tevatia.")
print("built")

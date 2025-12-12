"""
╔══════════════════════════════════════════════════════════════════════════════╗
║   ENTROPIC CAPACITY: EXTENDED EDITION                                        ║
║   ═══════════════════════════════════                                        ║
║                                                                              ║
║   EVERY SCENE NOW HAS RICH ASSOCIATIVE CONTEXT:                              ║
║   ═════════════════════════════════════════════                              ║
║                                                                              ║
║   Scene01: 4-Panel Hook (Speed, Wiring, Flow, Structure)                     ║
║   Scene02: ABP with highlighted path + packet + edge labels                  ║
║   Scene03: MPS with physical indices, bond D label, entanglement bound       ║
║   Scene04: Entropy as "weather forecast certainty" + sand redistribution     ║
║   Scene05: Capacity as "highway traffic jam" + explicit bottleneck           ║
║   Scene06: Monotonicity as "image blurring" + rubber band stretch            ║
║   Scene07: Findings with thermometer gauges + ice crystal vs water drop      ║
║   Scene08: SPD as "shadow scanner" + X-ray metaphor                          ║
║   Scene09: Takeaways with visual callbacks to all metaphors                  ║
║                                                                              ║
║   METAPHOR ANCHORS:                                                          ║
║   ═════════════════                                                          ║
║   ABP        → Highway system with toll booths                               ║
║   MPS        → Factory assembly line, conveyor belts                         ║
║   Entropy    → Weather forecast certainty / dice rolls                       ║
║   Capacity   → Water pipe / highway bottleneck / internet bandwidth          ║
║   Monotone   → Blurring a photo / stretching rubber band                     ║
║   Stability  → Ice crystal vs water droplet under heat                       ║
║   SPD        → X-ray scanner revealing hidden structure                      ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
"""

from manim import *
import numpy as np
import time
import os

# =============================================================================
# CONFIGURATION
# =============================================================================

VOICE_SERVICE = "elevenlabs"
VOICE_DELAY_SECONDS = 0

ELEVENLABS_KEY = os.getenv("ELEVENLABS_KEY", "")
OPENAI_KEY = os.getenv("OPENAI_KEY", "")

# =============================================================================
# VOICEOVER SETUP
# =============================================================================

USE_VOICEOVER = True

if USE_VOICEOVER:
    try:
        import manim_voiceover.services.base as base_module

        def patched_set_transcription(self, model=None, kwargs=None):
            self.transcription_model = None
            self._whisper_model = None

        base_module.SpeechService.set_transcription = patched_set_transcription

        from manim_voiceover import VoiceoverScene

        if VOICE_SERVICE == "gtts":
            from manim_voiceover.services.gtts import GTTSService
        elif VOICE_SERVICE == "elevenlabs":
            from manim_voiceover.services.elevenlabs import ElevenLabsService
        elif VOICE_SERVICE == "openai":
            from manim_voiceover.services.openai import OpenAIService

        BASE_SCENE = VoiceoverScene
        print(f"✓ Voiceover loaded: {VOICE_SERVICE}")
    except ImportError as e:
        print(f"⚠ Voiceover failed: {e}")
        BASE_SCENE = Scene
        USE_VOICEOVER = False
else:
    BASE_SCENE = Scene

# =============================================================================
# LAYOUT CONSTANTS
# =============================================================================

SIDEBAR_WIDTH = 1.8
CONTENT_SHIFT = RIGHT * (SIDEBAR_WIDTH / 2)
SAFE_BOTTOM_BUFF = 1.3

# =============================================================================
# COLOR GRAMMAR
# =============================================================================

EASY_COLOR = "#10B981"
HARD_COLOR = "#EF4444"
TENSOR_COLOR = "#8B5CF6"
BOND_COLOR = "#06B6D4"
CUT_COLOR = "#F59E0B"
ENTROPY_COLOR = "#EC4899"
GOLD = "#FCD34D"
GLOW_BLUE = "#3B82F6"
FROZEN_COLOR = "#60A5FA"
FLUID_COLOR = "#F472B6"
SIDEBAR_BG = "#0F172A"
TEXT_COLOR = "#ECECEC"

# =============================================================================
# EXTENDED SCRIPT WITH MORE CONTEXT
# =============================================================================

SCRIPT = {
    "intro": {
        "hook": "Welcome to a story about the shape of computation... "
                "Not just how fast can we solve a problem — but something deeper: "
                "how much structure does a computation need just to exist?",

        "hook_tie": "You can think about computation as speed, wiring, flow, or architecture... "
                    "But all of these pictures are secretly about shape — "
                    "how much structure you need just to make the computation exist.",

        "vp_vnp": "In algebraic complexity, there's a question that haunts researchers... "
                  "VP versus VNP. Think of it like P versus NP, but for polynomials.",

        "boxes": "On the left, VP — like a well-organized factory. Efficient, tractable. "
                 "On the right, VNP — like a chaotic warehouse. "
                 "Polynomials that seem to require exponentially many pieces.",

        "visual": "Watch how organized structure differs from chaos... "
                  "On the left, the determinant — neat rows and columns, like soldiers in formation. "
                  "On the right, the permanent — same formula, but wild and untamed.",

        "quantum": "Here's our key insight... We encode polynomials as quantum states. "
                   "Why? Because quantum states have entanglement — "
                   "like invisible threads connecting distant parts. "
                   "Entanglement measures exactly how much plumbing our computation needs.",

        "slogan": "The slogan to remember: Complexity of a polynomial... "
                  "equals entanglement structure of its quantum state. "
                  "More threads means more complex."
    },

    "roadmap": {
        "intro": "Here's the journey we'll take today. "
                 "Think of it as building a diagnostic toolkit for polynomials.",
    },

    "act1": {
        "card": "Act One — How to draw a computation. "
                "ABPs and MPS: the blueprints our polynomials live in."
    },

    "act2": {
        "card": "Act Two — How to weigh a computation. "
                "Entropy and capacity: finding the traffic jams in information flow.",
        "recap": "So far, we've learned that width in an ABP and bond dimension in an MPS "
                 "both limit how entangled the state can be across a cut. "
                 "Like how many lanes on a highway limit rush hour traffic."
    },

    "act3": {
        "card": "Act Three — How to compare computations. "
                "Geometry and tools that prove who's genuinely harder.",
        "recap": "Width of a layer, thickness of a bond, diameter of a pipe — "
                 "they're all the same story: how much can squeeze through a bottleneck."
    },

    "abp": {
        "intro": "Let's meet our first character — the Algebraic Branching Program, or ABP. "
                 "Think of it as a highway system with toll booths... for routing algebra.",

        "structure": "On the far left, a source — where your journey starts. "
                     "On the far right, a sink — your destination. "
                     "In between — layers of checkpoints, like a series of toll plazas.",

        "highway": "Watch as we add highway lanes... "
                   "Each layer has a certain width — the number of parallel lanes at that checkpoint. "
                   "More lanes means more traffic can flow simultaneously.",

        "compute": "To compute a polynomial... "
                   "pick any path from source to sink — that's one possible route. "
                   "Each edge carries a linear form — like a toll you pay. "
                   "Multiply all the tolls on your path, then sum over ALL possible routes.",

        "path": "Watch this golden packet travel along one specific route... "
                "At each edge, it picks up a factor. "
                "The product of all factors along this path gives one term of our polynomial.",

        "width": "The crucial insight — WIDTH equals information bottleneck. "
                 "Think of rush hour: if you have 3 lanes at the narrowest point, "
                 "only 3 cars can pass at once, no matter how wide the rest of the highway is."
    },

    "mps": {
        "intro": "Now let's see the same structure through quantum physicist eyes... "
                 "The ABP becomes a Matrix Product State, or MPS. "
                 "Same math, different costume — like seeing a circuit as a pipe system.",

        "structure": "An MPS is a chain of tensors — like machines on an assembly line. "
                     "Each machine has an input port at the bottom — that's your variable x_i. "
                     "Between machines, conveyor belts called bonds carry intermediate results.",

        "pulse": "Watch the information flow through the channels... "
                 "The belt thickness is the bond dimension D. "
                 "A thicker belt can carry more information — more quantum channels.",

        "cut": "Here's the key question... If we cut the conveyor belt at any point — "
               "how entangled are the two halves of the factory? "
               "How many quantum threads are severed?",

        "capacity": "The answer never exceeds log of the bond dimension D. "
                    "If your belt has 8 channels, entanglement across that cut is at most log(8) = 3 bits. "
                    "The belt thickness caps how correlated the two halves can be.",

        "bridge": "The magical bridge — ABP width equals MPS bond dimension. "
                  "Highway lanes equal conveyor belt thickness. "
                  "Same bottleneck, different metaphor."
    },

    "entropy": {
        "setup": "We keep saying 'information flow' and 'entanglement'... "
                 "Let's make this precise with entropy — "
                 "the same concept that measures disorder in physics.",

        "analogy": "Think of entropy like weather forecast certainty. "
                   "When the forecast says 100% chance of rain, you're certain — that's LOW entropy. "
                   "When it says 25% rain, 25% snow, 25% sun, 25% hail — you have no idea. "
                   "That's HIGH entropy — maximum uncertainty.",

        "bars_intro": "These bars represent probabilities of different outcomes... "
                      "Like rolling a weighted die. "
                      "The height shows how likely each face is.",

        "low": "Here, one outcome dominates — you're almost certain what will happen... "
               "Like a die loaded to always show 6. "
               "This is PREDICTABLE — low entropy.",

        "transform": "Now watch this transformation... "
                     "We redistribute the probability sand from tall piles to equal piles — "
                     "like unloading the die. Entropy rises as certainty falls.",

        "high": "When all bars are equal, every outcome is equally likely... "
                "A perfectly fair die. "
                "This is MAXIMUM CHAOS — high entropy. You can't predict anything.",

        "formula": "The von Neumann entropy formula captures this mathematically. "
                   "Negative sum of p log p — peaked distribution means low value, "
                   "flat distribution means high value. "
                   "Entropy measures spread, surprise, uncertainty."
    },

    "capacity": {
        "intro": "Now we arrive at the main character of this story... Entropic Capacity. "
                 "One number that tells you how tight the computation has to squeeze. "
                 "Think of it as the narrowest point in your entire plumbing system.",

        "analogy": "Imagine rush hour traffic on a highway that narrows from 6 lanes to 2 lanes. "
                   "Or internet data squeezing through a slow router. "
                   "Or water in a pipe that suddenly gets thin. "
                   "The bottleneck determines everything.",

        "pipe": "Watch this pipe system. Water flows freely through the wide sections... "
                "Then it hits the narrow section. "
                "No matter how wide the rest of the pipe is, "
                "that bottleneck controls maximum flow.",

        "flow": "Watch what happens as particles approach the narrow section... "
                "They pile up, they slow down, some even turn red from congestion. "
                "That's what a hard computation looks like — "
                "too much information, not enough bandwidth. Traffic jam.",

        "theorem": "The Fundamental Theorem — Entropic Capacity equals log of the minimal bond dimension. "
                   "Find your narrowest belt, take the log — that's your capacity. "
                   "E of P equals log of D min."
    },

    "mono": {
        "intro": "Now geometry enters our story... We study orbit closures. "
                 "Don't worry about the jargon — think of it as a container or mold.",

        "analogy": "Here's the intuition: imagine you have a sharp, detailed photograph. "
                   "You can blur it, shrink it, simplify it — but you can never sharpen a blurry photo. "
                   "Simplifying operations are one-way streets.",

        "container": "Polynomial P defines a container — a mold of possible complexities. "
                     "If polynomial Q is simpler, it fits inside the mold like a smaller shape.",

        "overflow": "But if Q is too complex, too spiky — it bursts out of the mold. "
                    "Like trying to fit a porcupine into a soccer ball. "
                    "Q's orbit closure cannot be contained in P's.",

        "inequality": "This gives us our weapon... "
                      "If the permanent has higher capacity than the determinant, "
                      "it physically cannot fit inside. "
                      "Capacity is a volume check — bigger thing can't fit in smaller container.",

        "mono_rule": "The key property — Capacity can only decrease as we simplify. "
                     "You cannot create complexity from nothing... "
                     "Blurring can't sharpen. Compression can't add detail. "
                     "Stretching a rubber band can't make it thicker."
    },

    "findings": {
        "intro": "Here's where the research gets fascinating... "
                 "We ran experiments on small matrices, N equals 3 through 6. "
                 "We expected to see differences. We got a surprise.",

        "wall": "We hit a 'Compression Wall'. For both determinant AND permanent, "
                "the entanglement spectra are identical — perfectly flat. "
                "At small N, they look exactly the same! Like identical twins.",

        "crossover": "Why? The crossover point is around N equals 14. "
                     "Below that, the naive brute-force representation is actually more efficient "
                     "than the clever algebraic one. "
                     "The determinant's advantage only appears at scale — it's asymptotic.",

        "stability_intro": "So how DO we tell them apart at small N? "
                           "The answer — Stability. Not what they look like, but how they respond to poking.",

        "stability_setup": "Imagine two objects: an ice crystal and a water droplet. "
                           "Both contain H₂O. But poke them — the crystal stays rigid, the droplet sloshes.",

        "stability": "The determinant is FROZEN — a rigid crystal. "
                     "Its entropy gauge stays pinned at maximum no matter how you poke it. "
                     "The permanent MELTS — a fluid droplet. "
                     "Its entropy fluctuates wildly under the same pokes.",

        "simulation": "Applying random GL(N) transformations — like heating or shaking... "
                      "The determinant barely moves. Rock solid. "
                      "The permanent sloshes around. Liquid instability.",

        "conclusion": "The Determinant is frozen at maximal entanglement due to its symmetries. "
                      "The Permanent melts into low-entanglement states under generic operations... "
                      "This proves they live in different neighborhoods — different orbits."
    },

    "spd": {
        "advanced": "This next section is more technical... "
                    "If you're comfortable with calculus, here's one last tool. "
                    "Otherwise, feel free to skip ahead.",

        "intro": "Shifted Partial Derivatives, or SPD. "
                 "Think of it as an X-ray scanner for polynomials. "
                 "Each derivative is a different angle — a different probe.",

        "scanner": "Each derivative shines a different light on your polynomial... "
                   "Like an airport X-ray showing different cross-sections of your luggage. "
                   "Watch as each probe creates a unique shadow pattern.",

        "dimension": "On this shelf, each block is one independent shadow pattern. "
                     "More blocks means higher SPD dimension — "
                     "and a more internally complex polynomial. "
                     "Like luggage with more hidden compartments.",

        "chain": "The dream chain — Large SPD forces large capacity, which forces large width. "
                 "Many compartments means big capacity means wide highway. "
                 "Each step is a proven theorem.",

        "program": "The program... Prove the permanent has many compartments, "
                   "conclude it needs an exponentially wide highway. "
                   "VP not equal to VNP!"
    },

    "conclusion": {
        "recap": "Let's bring it all together with four key takeaways. "
                 "Four tools in your complexity toolkit.",

        "object": "First — the Object. "
                  "Entropic Capacity E measures the minimum information bandwidth "
                  "across any computational cut. "
                  "Find the narrowest pipe in your system.",

        "property": "Second — the Property. "
                    "Capacity is monotone — simplifying can't add complexity. "
                    "You can blur but never sharpen.",

        "connection": "Third — the Connection. "
                      "Minimal ABP width equals e to the E — two to the capacity. "
                      "Bottleneck size directly determines circuit size.",

        "goal": "Fourth — the Goal. "
                "Prove permanent has higher capacity than determinant — "
                "or use the Stability Gap to show they live in different orbits. "
                "Either path separates VP from VNP.",

        "invite": "If you work in complexity, tensors, or quantum info — "
                  "this is where the paths cross. "
                  "Thanks for watching."
    }
}

# =============================================================================
# CHAPTERS
# =============================================================================

CHAPTERS = [
    ("Intro", GLOW_BLUE),
    ("ABP", BOND_COLOR),
    ("MPS", TENSOR_COLOR),
    ("Entropy", ENTROPY_COLOR),
    ("Capacity", ENTROPY_COLOR),
    ("Mono", TENSOR_COLOR),
    ("Findings", GOLD),
    ("SPD", GLOW_BLUE),
    ("Summary", HARD_COLOR)
]


# =============================================================================
# MIXIN: PROGRESS TRACKER
# =============================================================================

class ProgressTrackerMixin:
    def setup_progress_tracker(self, current_chapter=0):
        if hasattr(self, "sidebar") and self.sidebar is not None:
            self.remove(self.sidebar)

        self.current_chapter = current_chapter

        bg = Rectangle(
            height=config.frame_height, width=SIDEBAR_WIDTH,
            fill_color=SIDEBAR_BG, fill_opacity=0.95, stroke_width=0
        )
        bg.to_edge(LEFT, buff=0)

        title = Text("Progress", font="Arial", font_size=14, color=GRAY, weight=BOLD)
        title.move_to(bg.get_top() + DOWN * 0.4)

        self.chapter_dots = VGroup()
        self.chapter_labels = VGroup()
        start_y = bg.get_top()[1] - 0.9

        for i, (name, color) in enumerate(CHAPTERS):
            y = start_y - i * 0.7
            active = (i == current_chapter)

            dot = Dot(radius=0.08, color=color if active else GRAY)
            dot.set_opacity(1.0 if active else 0.3)
            dot.move_to([bg.get_center()[0] - 0.5, y, 0])
            self.chapter_dots.add(dot)

            label = Text(name, font="Arial", font_size=12, color=color if active else GRAY)
            label.set_opacity(1.0 if active else 0.4)
            label.next_to(dot, RIGHT, buff=0.15)
            self.chapter_labels.add(label)

        lines = VGroup()
        for i in range(len(CHAPTERS) - 1):
            line = Line(
                self.chapter_dots[i].get_center() + DOWN * 0.15,
                self.chapter_dots[i + 1].get_center() + UP * 0.15,
                stroke_width=1, color=GRAY, stroke_opacity=0.3
            )
            lines.add(line)

        self.sidebar = VGroup(bg, title, lines, self.chapter_dots, self.chapter_labels)
        self.sidebar.set_z_index(10_000)  # High z-index to always stay on top
        self.add(self.sidebar)

    def update_chapter(self, new_chapter):
        old = self.current_chapter
        self.current_chapter = new_chapter
        return AnimationGroup(
            self.chapter_dots[old].animate.set_color(GRAY).set_opacity(0.3),
            self.chapter_labels[old].animate.set_color(GRAY).set_opacity(0.4),
            self.chapter_dots[new_chapter].animate.set_color(CHAPTERS[new_chapter][1]).set_opacity(1.0),
            self.chapter_labels[new_chapter].animate.set_color(CHAPTERS[new_chapter][1]).set_opacity(1.0),
        )


# =============================================================================
# MIXIN: METAPHOR HELPERS (Extended)
# =============================================================================

class MetaphorMixin:
    """Extended metaphor factory with rich associative visuals."""

    # =========================================================================
    # Utility: Safe Fitting
    # =========================================================================

    def fit_into_rect(self, frame, content, buff=0.2, center=True):
        """
        Scales `content` down (never up) so its bounding box fits within `frame`
        with padding `buff`. Optionally centers it.
        """
        # Defensive: avoid division by zero
        if content.width == 0 or content.height == 0:
            return content

        target_w = max(frame.width - 2 * buff, 0.1)
        target_h = max(frame.height - 2 * buff, 0.1)

        scale = min(target_w / content.width, target_h / content.height, 1.0)
        content.scale(scale)

        if center:
            content.move_to(frame.get_center())
        return content

    # =========================================================================
    # 4-Panel Visual Hook
    # =========================================================================

    def make_hook_quadrants(self):
        """4 visual metaphors for different brain types."""
        def make_frame():
            return RoundedRectangle(
                width=3.5, height=2.2, corner_radius=0.15,
                fill_color=SIDEBAR_BG, fill_opacity=0.8,
                stroke_color=GRAY, stroke_width=1
            )

        # Panel A: Speed (Runner + Clock)
        p1 = make_frame()
        road = Line(LEFT * 1.2, RIGHT * 1.2, color=GRAY, stroke_width=3)
        road.move_to(p1.get_center() + DOWN * 0.4)
        runner = Dot(radius=0.15, color=GOLD).move_to(road.get_start())
        clock_face = Circle(radius=0.3, color=WHITE, stroke_width=2)
        clock_hand = Line(ORIGIN, UP * 0.2, color=WHITE, stroke_width=2)
        clock = VGroup(clock_face, clock_hand).move_to(p1.get_center() + UP * 0.4)
        label1 = Text("Speed", font="Arial", font_size=14, color=GRAY).next_to(p1, DOWN, buff=0.1)
        panel1 = VGroup(p1, road, runner, clock, label1)

        # Panel B: Wiring (Circuit DAG)
        p2 = make_frame()
        inputs = VGroup(*[Dot(radius=0.08, color=EASY_COLOR) for _ in range(3)])
        inputs.arrange(DOWN, buff=0.3).move_to(p2.get_center() + LEFT * 1.0)
        mids = VGroup(*[Square(side_length=0.25, color=TENSOR_COLOR, fill_opacity=0.4) for _ in range(3)])
        mids.arrange(DOWN, buff=0.25).move_to(p2.get_center())
        output = Dot(radius=0.1, color=HARD_COLOR).move_to(p2.get_center() + RIGHT * 1.0)
        dag_edges = VGroup()
        for inp in inputs:
            for mid in mids:
                dag_edges.add(Line(inp.get_center(), mid.get_center(), stroke_width=1, color=GRAY, stroke_opacity=0.5))
        for mid in mids:
            dag_edges.add(Line(mid.get_center(), output.get_center(), stroke_width=1.5, color=BOND_COLOR))
        label2 = Text("Wiring", font="Arial", font_size=14, color=GRAY).next_to(p2, DOWN, buff=0.1)
        panel2 = VGroup(p2, dag_edges, inputs, mids, output, label2)

        # Panel C: Flow (Pipe) — SAFE: keep everything inside the card
        p3 = make_frame()
        pipe = self.make_pipe_with_bottleneck(
            n_segments=4, bottleneck_idx=1, max_r=0.28, min_r=0.11, color=ENTROPY_COLOR
        )
        # Use drawn droplet instead of emoji
        droplet_shape = Circle(radius=0.12, fill_color=BOND_COLOR, fill_opacity=0.8, stroke_width=0)
        droplet_shape.stretch(1.4, 1)  # Elongate vertically for drop shape
        droplet = droplet_shape
        flow_group = VGroup(pipe, droplet)
        flow_group.arrange(RIGHT, buff=0.25)
        # Fit as a unit into the frame (prevents bleed outside rounded card)
        self.fit_into_rect(p3, flow_group, buff=0.35, center=True)
        label3 = Text("Flow", font="Arial", font_size=14, color=GRAY).next_to(p3, DOWN, buff=0.1)
        panel3 = VGroup(p3, flow_group, label3)
        # Keep meta handle consistent
        pipe = flow_group[0]

        # Panel D: Structure (Block Tower)
        p4 = make_frame()
        small_blocks = VGroup(*[
            Rectangle(width=0.35, height=0.2, fill_color=EASY_COLOR, fill_opacity=0.7, stroke_width=0)
            for _ in range(3)
        ])
        small_blocks.arrange(UP, buff=0.02).move_to(p4.get_center() + LEFT * 0.7 + DOWN * 0.2)
        tall_blocks = VGroup(*[
            Rectangle(width=0.35, height=0.2, fill_color=HARD_COLOR, fill_opacity=0.7, stroke_width=0)
            for _ in range(6)
        ])
        tall_blocks.arrange(UP, buff=0.02).move_to(p4.get_center() + RIGHT * 0.7 + DOWN * 0.2)
        label4 = Text("Structure", font="Arial", font_size=14, color=GRAY).next_to(p4, DOWN, buff=0.1)
        panel4 = VGroup(p4, small_blocks, tall_blocks, label4)

        panels = VGroup(panel1, panel2, panel3, panel4)
        panels.arrange_in_grid(rows=2, cols=2, buff=0.4)
        panels.shift(CONTENT_SHIFT)

        return panels, {
            "runner": runner, "road": road, "clock": clock, "clock_hand": clock_hand,
            "dag_edges": dag_edges, "pipe": pipe, "tall_blocks": tall_blocks
        }

    # =========================================================================
    # Shadow Screen for SPD
    # =========================================================================

    def make_shadow_screen(self, height=1.8, color=WHITE):
        screen = Rectangle(width=0.15, height=height, fill_color=color, fill_opacity=0.15, stroke_color=color, stroke_width=1)
        base = Line(screen.get_top(), screen.get_bottom(), color=color, stroke_width=2)
        base.next_to(screen, RIGHT, buff=0)
        return VGroup(screen, base)

    def make_shadow_shape(self, index, size=0.6):
        if index == 0:
            shape = Triangle(fill_color=ENTROPY_COLOR, fill_opacity=0.8, stroke_width=0)
        elif index == 1:
            shape = Square(fill_color=ENTROPY_COLOR, fill_opacity=0.8, stroke_width=0).rotate(PI / 4)
        else:
            shape = RegularPolygon(n=5, fill_color=ENTROPY_COLOR, fill_opacity=0.8, stroke_width=0)
        return shape.scale(size)

    # =========================================================================
    # Weather/Dice Analogy for Entropy
    # =========================================================================

    def make_weather_icons(self):
        """Create weather forecast icons for entropy analogy."""
        sun = VGroup(
            Circle(radius=0.2, fill_color=GOLD, fill_opacity=0.9, stroke_width=0),
            *[Line(ORIGIN, d * 0.15, color=GOLD, stroke_width=2).shift(d * 0.3)
              for d in [UP, DOWN, LEFT, RIGHT, UL, UR, DL, DR]]
        )

        cloud = VGroup(
            Circle(radius=0.15, fill_color=GRAY, fill_opacity=0.8, stroke_width=0),
            Circle(radius=0.12, fill_color=GRAY, fill_opacity=0.8, stroke_width=0).shift(RIGHT * 0.15),
            Circle(radius=0.1, fill_color=GRAY, fill_opacity=0.8, stroke_width=0).shift(LEFT * 0.12 + DOWN * 0.05),
        )

        rain = VGroup(
            cloud.copy(),
            *[Line(ORIGIN, DOWN * 0.15, color=BOND_COLOR, stroke_width=2).shift(DOWN * 0.3 + RIGHT * (i - 1) * 0.1)
              for i in range(3)]
        )

        return {"sun": sun, "cloud": cloud, "rain": rain}

    def make_dice(self, value=6, color=WHITE):
        """Create a die face."""
        face = RoundedRectangle(width=0.6, height=0.6, corner_radius=0.08, fill_color=color, fill_opacity=0.9, stroke_color=GRAY, stroke_width=2)
        dots = VGroup()
        positions = {
            1: [ORIGIN],
            2: [UL * 0.15, DR * 0.15],
            3: [UL * 0.15, ORIGIN, DR * 0.15],
            4: [UL * 0.15, UR * 0.15, DL * 0.15, DR * 0.15],
            5: [UL * 0.15, UR * 0.15, ORIGIN, DL * 0.15, DR * 0.15],
            6: [UL * 0.15, UR * 0.15, LEFT * 0.15, RIGHT * 0.15, DL * 0.15, DR * 0.15],
        }
        for pos in positions.get(value, []):
            dots.add(Dot(radius=0.05, color=SIDEBAR_BG).move_to(face.get_center() + pos))
        return VGroup(face, dots)

    # =========================================================================
    # Spiky Blob for SPD (Complex Polynomial)
    # =========================================================================

    def make_spiky_blob(self, color=EASY_COLOR, seed=42):
        """
        Create a 'Potato' shape with random bumps to represent a complex polynomial.
        More visually convincing for X-ray metaphor than a smooth ellipse.
        """
        np.random.seed(seed)  # Reproducible randomness
        points = []
        num_points = 12
        for i in range(num_points):
            angle = i * (TAU / num_points)
            # Vary radius to create lumps
            radius = 1.2 + np.random.uniform(-0.3, 0.4)
            x = radius * np.cos(angle)
            y = radius * np.sin(angle)
            points.append([x, y, 0])

        # Smooth out the corners so it looks organic, not polygonal
        blob = VMobject()
        blob.set_points_smoothly([*points, points[0]])
        blob.set_fill(color, opacity=0.3)
        blob.set_stroke(color, width=2)
        return blob

    # =========================================================================
    # Ice Crystal vs Water Drop for Stability
    # =========================================================================

    def make_ice_crystal(self, size=1.0):
        """Rigid hexagonal ice crystal."""
        hex_outer = RegularPolygon(n=6, radius=size, color=FROZEN_COLOR, fill_opacity=0.3, stroke_width=3)
        hex_inner = RegularPolygon(n=6, radius=size * 0.5, color=FROZEN_COLOR, fill_opacity=0.0, stroke_width=1.5)
        # Add internal structure lines connecting vertices
        lines = VGroup()
        outer_vertices = hex_outer.get_vertices()
        inner_vertices = hex_inner.get_vertices()
        for i in range(min(len(outer_vertices), len(inner_vertices))):
            lines.add(Line(
                inner_vertices[i],
                outer_vertices[i],
                color=FROZEN_COLOR, stroke_width=1, stroke_opacity=0.5
            ))
        return VGroup(hex_outer, hex_inner, lines)

    def make_water_drop(self, size=1.0):
        """Fluid water droplet."""
        drop = Ellipse(width=size * 2, height=size * 1.4, fill_color=FLUID_COLOR, fill_opacity=0.4, stroke_color=FLUID_COLOR, stroke_width=2)
        # Add wobble highlight
        highlight = Ellipse(width=size * 0.5, height=size * 0.3, fill_color=WHITE, fill_opacity=0.3, stroke_width=0)
        highlight.move_to(drop.get_center() + UL * size * 0.3)
        return VGroup(drop, highlight)

    # =========================================================================
    # Original Helpers (Preserved)
    # =========================================================================

    def make_highway_layer(self, n_lanes=3, width=3.5, height=1.2, color=BOND_COLOR):
        road = RoundedRectangle(width=width, height=height, corner_radius=0.15, fill_color=color, fill_opacity=0.08, stroke_color=color, stroke_width=1.5)
        lanes = VGroup()
        if n_lanes > 1:
            dy = height / n_lanes
            for i in range(1, n_lanes):
                y = -height / 2 + i * dy
                lane = DashedLine(road.get_left() + UP * y, road.get_right() + UP * y, dash_length=0.1, stroke_width=1, color=color, stroke_opacity=0.4)
                lanes.add(lane)
        return VGroup(road, lanes)

    def make_eigenvalue_bars(self, values, bar_width=0.5, max_height=2.0, base_y=-1.0, color=BOND_COLOR):
        bars = VGroup()
        n = len(values)
        total_width = n * bar_width * 1.5
        start_x = -total_width / 2 + bar_width / 2
        max_val = max(values) if values else 1
        for i, v in enumerate(values):
            h = (v / max_val) * max_height if max_val > 0 else 0.1
            bar = Rectangle(width=bar_width, height=h, fill_color=color, fill_opacity=0.8, stroke_color=WHITE, stroke_width=1)
            x = start_x + i * bar_width * 1.5
            bar.move_to([x, base_y + h / 2, 0])
            bars.add(bar)
        return bars

    def make_pipe_segment(self, x, seg_width, radius, color=ENTROPY_COLOR):
        return RoundedRectangle(width=seg_width, height=2 * radius, corner_radius=min(0.15, radius), fill_color=color, fill_opacity=0.15, stroke_color=color, stroke_width=2).move_to(x * RIGHT)

    def make_pipe_with_bottleneck(self, n_segments=6, bottleneck_idx=3, max_r=0.5, min_r=0.18, color=ENTROPY_COLOR):
        segments = VGroup()
        total_width = 10
        seg_width = total_width / n_segments
        start_x = -total_width / 2 + seg_width / 2
        for i in range(n_segments):
            if i == bottleneck_idx:
                r = min_r
            elif abs(i - bottleneck_idx) == 1:
                r = (min_r + max_r) / 2
            else:
                r = max_r
            x = start_x + i * seg_width
            seg = self.make_pipe_segment(x, seg_width * 0.95, r, color)
            segments.add(seg)
        return segments

    def make_water_particles(self, n=15, color=BOND_COLOR):
        particles = VGroup()
        for _ in range(n):
            p = Dot(radius=np.random.uniform(0.04, 0.08), color=color, fill_opacity=np.random.uniform(0.5, 0.9))
            particles.add(p)
        return particles

    def make_trek_badge(self, size=2.5, color=HARD_COLOR):
        pts = [np.array([0.0, 1.0, 0.0]), np.array([0.7, 0.1, 0.0]), np.array([0.4, -0.9, 0.0]), np.array([-0.3, -0.5, 0.0]), np.array([-0.4, 0.3, 0.0])]
        base = Polygon(*pts)
        base.set_fill(color, opacity=0.4)
        base.set_stroke(color, width=2)
        base.rotate(angle=0.15)
        inner = base.copy().scale(0.7)
        inner.set_fill(color, opacity=0.0)
        inner.set_stroke(WHITE, width=1.2, opacity=0.7)
        return VGroup(base, inner).scale(size / 2.0)

    def make_stability_blob(self, state="frozen", size=1.5):
        if state == "frozen":
            return self.make_ice_crystal(size)
        else:
            return self.make_water_drop(size)


# =============================================================================
# MIXIN: PRODUCTION HELPERS
# =============================================================================

class ProductionMixin:
    def setup_voice(self):
        global USE_VOICEOVER
        if not USE_VOICEOVER:
            return
        try:
            if VOICE_SERVICE == "elevenlabs":
                if not ELEVENLABS_KEY:
                    print("⚠ No ELEVENLABS_KEY – disabling voiceover.")
                    USE_VOICEOVER = False
                    return
                self.set_speech_service(ElevenLabsService(voice_name="Roger", api_key=ELEVENLABS_KEY))
            elif VOICE_SERVICE == "gtts":
                self.set_speech_service(GTTSService(lang="en", tld="com"))
            elif VOICE_SERVICE == "openai":
                if not OPENAI_KEY:
                    USE_VOICEOVER = False
                    return
                self.set_speech_service(OpenAIService())
        except Exception as e:
            print(f"⚠ Voice error: {e}")
            USE_VOICEOVER = False

    def speak(self, text, *animations, wait_after=0.8):
        if USE_VOICEOVER:
            if VOICE_DELAY_SECONDS > 0:
                time.sleep(VOICE_DELAY_SECONDS)
            with self.voiceover(text=text) as tracker:
                if animations:
                    self.play(*animations, run_time=min(tracker.duration, 3.0))
                    remaining = tracker.duration - 3.0
                    if remaining > 0:
                        self.wait(remaining)
                else:
                    self.wait(tracker.duration)
            if wait_after > 0:
                self.wait(wait_after)
        else:
            estimated_duration = len(text) / 15
            if animations:
                self.play(*animations, run_time=min(estimated_duration, 3.0))
                remaining = estimated_duration - 3.0
                if remaining > 0:
                    self.wait(remaining)
            else:
                self.wait(max(estimated_duration, 1.0))
            if wait_after > 0:
                self.wait(wait_after)

    def create_title(self, main_text, subtitle_text=None):
        title = Text(main_text, font="Arial", font_size=40, weight=BOLD)
        title.set_color_by_gradient(BOND_COLOR, TENSOR_COLOR)
        title.to_edge(UP, buff=0.5).shift(CONTENT_SHIFT)
        underline = Line(title.get_left() + DOWN * 0.2, title.get_right() + DOWN * 0.2, stroke_width=2, color=TENSOR_COLOR, stroke_opacity=0.5)
        result = VGroup(title, underline)
        if subtitle_text:
            sub = Text(subtitle_text, font="Arial", font_size=18, color=GRAY)
            sub.next_to(underline, DOWN, buff=0.15)
            result.add(sub)
        return result

    def create_act_card(self, act_text, subtitle_text):
        box = RoundedRectangle(width=9, height=2.5, corner_radius=0.2, fill_color=SIDEBAR_BG, fill_opacity=0.9, stroke_color=GOLD, stroke_width=2)
        box.shift(CONTENT_SHIFT)
        act_title = Text(act_text, font="Arial", font_size=28, color=GOLD, weight=BOLD)
        act_title.move_to(box.get_center() + UP * 0.4)
        act_sub = Text(subtitle_text, font="Arial", font_size=16, color=GRAY)
        act_sub.move_to(box.get_center() + DOWN * 0.4)
        return VGroup(box, act_title, act_sub)

    def create_analogy_box(self, text, icon="💡"):
        """Create a highlighted analogy/intuition box with DRAWN icons (not emoji)."""
        box = RoundedRectangle(width=8, height=1.2, corner_radius=0.15, fill_color=GOLD, fill_opacity=0.1, stroke_color=GOLD, stroke_width=2)

        # Use drawn icons instead of emojis to avoid SVG rendering issues
        if icon in ["🌤️", "☀️", "🌞"]:
            # Sun with rays for weather
            icon_mob = VGroup(
                Circle(radius=0.18, fill_color=GOLD, fill_opacity=0.9, stroke_width=0),
                *[Line(ORIGIN, d * 0.12, color=GOLD, stroke_width=2).shift(d * 0.25)
                  for d in [UP, DOWN, LEFT, RIGHT, UL, UR, DL, DR]]
            )
        elif icon in ["📸", "📷"]:
            # Camera icon
            body = RoundedRectangle(width=0.5, height=0.35, corner_radius=0.05, fill_color=GRAY, fill_opacity=0.8, stroke_width=1, stroke_color=WHITE)
            lens = Circle(radius=0.1, fill_color=SIDEBAR_BG, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1)
            flash = Rectangle(width=0.12, height=0.08, fill_color=GRAY, fill_opacity=0.8, stroke_width=0).move_to(body.get_top() + UP * 0.04 + LEFT * 0.12)
            icon_mob = VGroup(body, lens, flash)
        elif icon in ["💡"]:
            # Light bulb
            bulb = Circle(radius=0.15, fill_color=GOLD, fill_opacity=0.7, stroke_color=GOLD, stroke_width=1)
            base = Rectangle(width=0.1, height=0.1, fill_color=GRAY, fill_opacity=0.8, stroke_width=0).next_to(bulb, DOWN, buff=0)
            rays = VGroup(*[Line(ORIGIN, d * 0.08, color=GOLD, stroke_width=1.5).shift(d * 0.22) for d in [UL, UR, UP]])
            icon_mob = VGroup(bulb, base, rays)
        else:
            # Fallback: simple star shape
            icon_mob = Star(n=5, outer_radius=0.2, inner_radius=0.1, fill_color=GOLD, fill_opacity=0.8, stroke_width=0)

        icon_mob.move_to(box.get_left() + RIGHT * 0.6)
        content = Text(text, font="Arial", font_size=16, color=WHITE)
        content.next_to(icon_mob, RIGHT, buff=0.3)
        return VGroup(box, icon_mob, content)

    def safe_bottom(self, mobject, buff=0.2):
        mobject.to_edge(DOWN, buff=SAFE_BOTTOM_BUFF + buff)
        mobject.shift(CONTENT_SHIFT)
        return mobject

    def scene_transition(self):
        to_fade = [m for m in self.mobjects if m != getattr(self, 'sidebar', None)]
        if to_fade:
            self.play(*[FadeOut(m) for m in to_fade], run_time=0.5)


# =============================================================================
# SCENE 01: INTRO (4-Panel Hook)
# =============================================================================

class Scene01_Intro(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=0)

        # 4-Panel Visual Hook
        panels, meta = self.make_hook_quadrants()

        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.1, scale=0.95) for p in panels], lag_ratio=0.15), run_time=1.5)

        self.speak(
            SCRIPT["intro"]["hook"],
            AnimationGroup(
                meta["runner"].animate.move_to(meta["road"].get_end()),
                Rotate(meta["clock_hand"], angle=-2 * PI, about_point=meta["clock"][0].get_center()),
                run_time=3.0
            ),
            wait_after=0.5
        )

        self.play(Indicate(panels[0], color=HARD_COLOR, scale_factor=1.03), run_time=0.8)
        self.speak(SCRIPT["intro"]["hook_tie"], wait_after=0.8)
        self.play(FadeOut(panels, scale=0.8), run_time=0.8)

        # VP vs VNP
        title = Text("VP vs VNP", font="Arial", font_size=56, weight=BOLD)
        title.set_color_by_gradient(EASY_COLOR, HARD_COLOR)
        title.shift(CONTENT_SHIFT + UP * 2)

        self.speak(SCRIPT["intro"]["vp_vnp"], FadeIn(title, shift=UP * 0.3))

        vp_box = RoundedRectangle(width=4, height=3, corner_radius=0.2, fill_color=EASY_COLOR, fill_opacity=0.1, stroke_color=EASY_COLOR, stroke_width=3)
        vp_box.shift(LEFT * 3 + DOWN * 0.5 + CONTENT_SHIFT)
        vp_label = Text("VP", font="Arial", font_size=28, color=EASY_COLOR, weight=BOLD)
        vp_label.next_to(vp_box, UP, buff=0.15)

        vnp_box = RoundedRectangle(width=4, height=3, corner_radius=0.2, fill_color=HARD_COLOR, fill_opacity=0.1, stroke_color=HARD_COLOR, stroke_width=3)
        vnp_box.shift(RIGHT * 3 + DOWN * 0.5 + CONTENT_SHIFT)
        vnp_label = Text("VNP", font="Arial", font_size=28, color=HARD_COLOR, weight=BOLD)
        vnp_label.next_to(vnp_box, UP, buff=0.15)

        # Analogy labels - use text without emojis
        vp_analogy = Text("Organized Factory", font="Arial", font_size=12, color=EASY_COLOR)
        vp_analogy.next_to(vp_box, DOWN, buff=0.1)
        vnp_analogy = Text("Chaotic Warehouse", font="Arial", font_size=12, color=HARD_COLOR)
        vnp_analogy.next_to(vnp_box, DOWN, buff=0.1)

        self.play(FadeOut(title))
        self.speak(
            SCRIPT["intro"]["boxes"],
            Create(vp_box), Write(vp_label), FadeIn(vp_analogy),
            Create(vnp_box), Write(vnp_label), FadeIn(vnp_analogy),
            wait_after=1.0
        )

        organized = VGroup(*[Dot(radius=0.08, color=EASY_COLOR) for _ in range(16)])
        organized.arrange_in_grid(4, 4, buff=0.2).move_to(vp_box.get_center())

        chaotic = VGroup()
        for _ in range(16):
            d = Dot(radius=0.08, color=HARD_COLOR)
            d.move_to(vnp_box.get_center() + np.array([np.random.uniform(-0.8, 0.8), np.random.uniform(-0.8, 0.8), 0]))
            chaotic.add(d)

        self.speak(
            SCRIPT["intro"]["visual"],
            FadeIn(organized, lag_ratio=0.05),
            FadeIn(chaotic, lag_ratio=0.05),
            wait_after=0.8
        )

        self.play(
            Indicate(organized, scale_factor=1.05, color=EASY_COLOR),
            Indicate(chaotic, scale_factor=1.15, color=HARD_COLOR),
            run_time=1.0,
        )

        self.speak(SCRIPT["intro"]["quantum"], wait_after=1.0)

        self.play(FadeOut(vp_box), FadeOut(vnp_box), FadeOut(vp_label), FadeOut(vnp_label), FadeOut(organized), FadeOut(chaotic), FadeOut(vp_analogy), FadeOut(vnp_analogy))

        slogan = Text("Complexity = Entanglement Structure", font="Arial", font_size=32, weight=BOLD)
        slogan.set_color_by_gradient(BOND_COLOR, ENTROPY_COLOR)
        slogan.move_to(CONTENT_SHIFT)

        # Thread visual
        threads = VGroup()
        for i in range(5):
            thread = Line(LEFT * 2 + UP * (i - 2) * 0.4, RIGHT * 2 + UP * (i - 2) * 0.4 + RIGHT * np.random.uniform(-0.3, 0.3), stroke_width=2, color=ENTROPY_COLOR, stroke_opacity=0.5)
            threads.add(thread)
        threads.move_to(CONTENT_SHIFT + DOWN * 1.5)

        self.speak(SCRIPT["intro"]["slogan"], Write(slogan), Create(threads), wait_after=1.2)

        self.play(slogan.animate.scale(0.6).to_edge(UP).shift(DOWN * 0.3), FadeOut(threads))

        roadmap_items = VGroup(
            Text("1. ABP & MPS — shapes of computation", font="Arial", font_size=16),
            Text("2. Entropy & Capacity — measuring difficulty", font="Arial", font_size=16),
            Text("3. Monotonicity — geometric weapons", font="Arial", font_size=16),
            Text("4. Experimental Findings — the stability gap", font="Arial", font_size=16),
            Text("5. The Goal — separating VP from VNP", font="Arial", font_size=16),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).move_to(CONTENT_SHIFT)

        self.speak(SCRIPT["roadmap"]["intro"], FadeIn(roadmap_items, shift=UP * 0.2), wait_after=2.0)
        self.play(FadeOut(roadmap_items), FadeOut(slogan))

        act_card = self.create_act_card("Act I", "How to draw a computation")
        self.speak(SCRIPT["act1"]["card"], FadeIn(act_card, scale=0.95), wait_after=1.5)
        self.play(FadeOut(act_card))


# =============================================================================
# SCENE 02: ABP (With Path Highlighting)
# =============================================================================

class Scene02_ABP(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """ABP with highlighted path, packet animation, and edge labels."""

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=1)

        title = self.create_title("Algebraic Branching Programs")
        self.play(FadeIn(title))
        self.speak(SCRIPT["abp"]["intro"])

        layers_x = [-4.5, -1.5, 1.5, 4.5]

        def make_node(pos, label, color, big=False):
            r = 0.35 if big else 0.28
            circle = Circle(radius=r, color=color, fill_opacity=0.4 if big else 0.3, stroke_width=2.5).move_to(pos)
            text = MathTex(label, font_size=20 if big else 16).move_to(pos)
            return VGroup(circle, text)

        source = make_node([layers_x[0] + CONTENT_SHIFT[0], 0, 0], "s", EASY_COLOR, True)
        sink = make_node([layers_x[3] + CONTENT_SHIFT[0], 0, 0], "t", HARD_COLOR, True)

        layer1 = VGroup(*[make_node([layers_x[1] + CONTENT_SHIFT[0], y, 0], str(i + 1), TENSOR_COLOR) for i, y in enumerate([-1.0, 0, 1.0])])
        layer2 = VGroup(*[make_node([layers_x[2] + CONTENT_SHIFT[0], y, 0], str(i + 1), TENSOR_COLOR) for i, y in enumerate([-1.0, 0, 1.0])])

        # Analogy labels
        source_label = Text("Start", font="Arial", font_size=12, color=GRAY).next_to(source, DOWN, buff=0.15)
        sink_label = Text("End", font="Arial", font_size=12, color=GRAY).next_to(sink, DOWN, buff=0.15)

        self.speak(
            SCRIPT["abp"]["structure"],
            GrowFromCenter(source), FadeIn(source_label),
            *[GrowFromCenter(n) for n in layer1],
            *[GrowFromCenter(n) for n in layer2],
            GrowFromCenter(sink), FadeIn(sink_label),
            wait_after=0.8,
        )

        road1 = self.make_highway_layer(n_lanes=3, width=2.5, height=2.8)
        road1.move_to([layers_x[1] + CONTENT_SHIFT[0], 0, 0]).set_z_index(-1)
        road2 = self.make_highway_layer(n_lanes=3, width=2.5, height=2.8)
        road2.move_to([layers_x[2] + CONTENT_SHIFT[0], 0, 0]).set_z_index(-1)

        toll_label = Text("Toll Plazas", font="Arial", font_size=12, color=BOND_COLOR)
        toll_label.next_to(road1, UP, buff=0.1)

        self.speak(SCRIPT["abp"]["highway"], FadeIn(road1), FadeIn(road2), FadeIn(toll_label), wait_after=0.6)

        # Edges
        edges = VGroup()
        for n in layer1:
            edges.add(Line(source[0].get_right(), n[0].get_left(), stroke_width=1.5, color=GRAY))
        for i, j in [(0, 0), (0, 1), (1, 1), (1, 2), (2, 1), (2, 2)]:
            edges.add(Line(layer1[i][0].get_right(), layer2[j][0].get_left(), stroke_width=1.5, color=GRAY))
        for n in layer2:
            edges.add(Line(n[0].get_right(), sink[0].get_left(), stroke_width=1.5, color=GRAY))

        self.play(Create(edges), run_time=1.0)
        self.speak(SCRIPT["abp"]["compute"], wait_after=0.5)

        # Highlighted path: s → layer1[1] → layer2[2] → t
        path_edges = VGroup(
            Line(source[0].get_right(), layer1[1][0].get_left(), stroke_width=3, color=GOLD),
            Line(layer1[1][0].get_right(), layer2[2][0].get_left(), stroke_width=3, color=GOLD),
            Line(layer2[2][0].get_right(), sink[0].get_left(), stroke_width=3, color=GOLD),
        )

        # CONCRETE math values instead of abstract ℓ_i(x)
        edge_labels = VGroup()
        label_strings = ["2", "x", "y"]  # Concrete values!
        for edge, s in zip(path_edges, label_strings):
            lab = MathTex(s, font_size=22, color=GOLD).move_to(edge.get_center() + UP * 0.3)
            edge_labels.add(lab)

        packet = Dot(radius=0.12, color=GOLD).move_to(source[0].get_center())

        # "Backpack" label that accumulates the product
        backpack = MathTex("1", font_size=18, color=GOLD)
        backpack.next_to(packet, UP, buff=0.1)

        self.speak(
            SCRIPT["abp"]["path"],
            FadeIn(path_edges, lag_ratio=0.1),
            FadeIn(edge_labels, lag_ratio=0.1),
            FadeIn(packet), FadeIn(backpack),
            wait_after=0.2,
        )

        # Packet travels with accumulating product
        # Use always_redraw for cleaner updater behavior
        def update_backpack_pos():
            backpack.next_to(packet, UP, buff=0.1)

        self.play(MoveAlongPath(packet, path_edges[0]), UpdateFromFunc(backpack, lambda m: m.next_to(packet, UP, buff=0.1)), run_time=0.8)
        new_backpack1 = MathTex("2", font_size=18, color=GOLD)
        new_backpack1.next_to(packet, UP, buff=0.1)
        self.play(Transform(backpack, new_backpack1), Flash(packet, color=GOLD, flash_radius=0.2), run_time=0.4)

        self.play(MoveAlongPath(packet, path_edges[1]), UpdateFromFunc(backpack, lambda m: m.next_to(packet, UP, buff=0.1)), run_time=0.8)
        new_backpack2 = MathTex("2x", font_size=18, color=GOLD)
        new_backpack2.next_to(packet, UP, buff=0.1)
        self.play(Transform(backpack, new_backpack2), Flash(packet, color=GOLD, flash_radius=0.2), run_time=0.4)

        self.play(MoveAlongPath(packet, path_edges[2]), UpdateFromFunc(backpack, lambda m: m.next_to(packet, UP, buff=0.1)), run_time=0.8)
        new_backpack3 = MathTex("2xy", font_size=18, color=GOLD)
        new_backpack3.next_to(packet, UP, buff=0.1)
        self.play(Transform(backpack, new_backpack3), Flash(packet, color=GOLD, flash_radius=0.2), run_time=0.4)

        # Path term - now shows concrete multiplication
        term_eq = MathTex(r"\text{one path} \;\leadsto\; 2 \times x \times y = 2xy", font_size=28)
        self.safe_bottom(term_eq, buff=0.4)
        self.play(Write(term_eq), run_time=0.8)

        backpack.clear_updaters()
        self.play(FadeOut(packet), FadeOut(backpack), *[FadeOut(pe) for pe in path_edges], *[FadeOut(lab) for lab in edge_labels], run_time=0.7)

        sum_eq = MathTex(r"P(x,y) = \sum_{\text{paths}} \;\prod_{e \in \text{path}} \text{weight}_e", font_size=26)
        sum_eq.move_to(term_eq)
        self.play(Transform(term_eq, sum_eq), run_time=1.0)

        # Width
        width_brace = Brace(road1, DOWN, color=GOLD)
        width_label = Text("Width = 3 lanes", font="Arial", font_size=16, color=GOLD)
        width_label.next_to(width_brace, DOWN, buff=0.1)
        width_hint = Text("max simultaneous cars = ABP width", font="Arial", font_size=12, color=GRAY)
        width_hint.next_to(width_label, DOWN, buff=0.1)

        layer1_box = SurroundingRectangle(layer1, color=GOLD, buff=0.25, corner_radius=0.15, stroke_width=2)

        self.speak(
            SCRIPT["abp"]["width"],
            Create(width_brace), FadeIn(width_label), FadeIn(width_hint), Create(layer1_box),
            wait_after=1.0,
        )

        self.play(layer1_box.animate.scale(1.03), run_time=0.2)
        self.play(layer1_box.animate.scale(1 / 1.03), run_time=0.2)

        self.scene_transition()


# =============================================================================
# SCENE 03: MPS (Enhanced with Threads & Left/Right Halves)
# =============================================================================

class Scene03_MPS(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """
    MPS with physical indices, bond D labels, entanglement bound.

    Enhancements:
    - Parallel threads on bond to visualize D channels
    - Left/right half coloring around the cut
    - Legend under the bridge connecting ABP ↔ MPS
    """

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=2)

        title = self.create_title("Matrix Product States")
        self.play(FadeIn(title))
        self.speak(SCRIPT["mps"]["intro"])

        n_sites = 4
        spacing = 2.4
        start_x = -spacing * (n_sites - 1) / 2

        factories = VGroup()
        bonds = VGroup()
        legs = VGroup()
        phys_labels = VGroup()

        for i in range(n_sites):
            x = start_x + i * spacing + CONTENT_SHIFT[0]

            box = RoundedRectangle(width=1.2, height=1.2, corner_radius=0.12, fill_color=TENSOR_COLOR, fill_opacity=0.4, stroke_color=TENSOR_COLOR, stroke_width=2.5)
            box.move_to([x, 0.3, 0])
            label = MathTex(f"A^{{[{i + 1}]}}", font_size=22).move_to(box)
            factories.add(VGroup(box, label))

            leg = Line([x, -0.3, 0], [x, -1.0, 0], stroke_width=3, color=GRAY)
            legs.add(leg)

            phys_lab = MathTex(rf"x_{{{i+1}}}", font_size=20, color=GRAY)
            phys_lab.next_to(leg, DOWN, buff=0.15)
            phys_labels.add(phys_lab)

            if i < n_sites - 1:
                bond = Line([x + 0.6, 0.3, 0], [x + spacing - 0.6, 0.3, 0], stroke_width=8, color=BOND_COLOR)
                bonds.add(bond)

        # Factory analogy
        factory_hint = Text("Assembly line machines", font="Arial", font_size=14, color=GRAY)
        factory_hint.next_to(factories, UP, buff=0.3)

        self.speak(
            SCRIPT["mps"]["structure"],
            FadeIn(factory_hint),
            *[FadeIn(f, shift=UP * 0.1) for f in factories],
            Create(legs), FadeIn(phys_labels, lag_ratio=0.1),
            Create(bonds),
            wait_after=0.8,
        )

        phys_hint = Text("Input ports (variables)", font="Arial", font_size=14, color=GRAY)
        phys_hint.next_to(legs, DOWN, buff=0.45).align_to(factories, LEFT)  # Align left to avoid cut collision
        self.play(FadeIn(phys_hint), run_time=0.7)

        # Pulse
        pulse_dots = VGroup()
        for b in bonds:
            d = Dot(radius=0.06, color=WHITE, fill_opacity=0.95).move_to(b.get_start())
            pulse_dots.add(d)

        self.add(pulse_dots)

        middle_bond = bonds[1]
        D_label = MathTex("D", font_size=26, color=GOLD).next_to(middle_bond, UP, buff=0.15)
        D_hint = Text("Belt thickness = # channels", font="Arial", font_size=14, color=GOLD)
        D_hint.next_to(D_label, UP, buff=0.2)

        self.speak(
            SCRIPT["mps"]["pulse"],
            LaggedStart(*[MoveAlongPath(d, b) for d, b in zip(pulse_dots, bonds)], lag_ratio=0.15),
            FadeIn(D_label), FadeIn(D_hint),
            wait_after=0.4,
        )
        self.remove(pulse_dots)

        # === NEW: Visualize D channels as parallel threads on middle bond ===
        n_threads = 4  # Visual representation of D channels
        threads = VGroup()
        for i in range(n_threads):
            alpha = (i + 0.5) / n_threads
            # Create small perpendicular marks across the bond
            point = middle_bond.point_from_proportion(alpha)
            thread = Line(
                point + UP * 0.12,
                point + DOWN * 0.12,
                stroke_width=2, color=GOLD, stroke_opacity=0.9
            )
            threads.add(thread)

        self.play(LaggedStart(*[GrowFromCenter(t) for t in threads], lag_ratio=0.1), run_time=0.6)

        # Cut line sized to the actual chain (won't slice through captions)
        top_y = factories.get_top()[1] + 0.35
        bottom_y = legs.get_bottom()[1] - 0.15  # stops above any helper captions below legs

        cut_line = DashedLine(
            start=np.array([0, top_y, 0]),
            end=np.array([0, bottom_y, 0]),
            color=CUT_COLOR, stroke_width=3
        )
        cut_line.move_to(middle_bond.get_center())  # x-position aligns to the bond
        scissors = Text("✂", font_size=34).next_to(cut_line, UP, buff=0.1)

        # === NEW: Left/Right half highlighting ===
        left_group = VGroup(
            factories[0], factories[1],
            legs[0], legs[1],
            phys_labels[0], phys_labels[1],
            bonds[0],
        )
        right_group = VGroup(
            factories[2], factories[3],
            legs[2], legs[3],
            phys_labels[2], phys_labels[3],
            bonds[2],
        )

        left_glow = SurroundingRectangle(left_group, color=EASY_COLOR, buff=0.25, corner_radius=0.15, stroke_opacity=0.5, stroke_width=2)
        right_glow = SurroundingRectangle(right_group, color=HARD_COLOR, buff=0.25, corner_radius=0.15, stroke_opacity=0.5, stroke_width=2)

        left_text = Text("Left half", font="Arial", font_size=12, color=EASY_COLOR)
        right_text = Text("Right half", font="Arial", font_size=12, color=HARD_COLOR)
        left_text.next_to(left_glow, UP, buff=0.1)
        right_text.next_to(right_glow, UP, buff=0.1)

        self.speak(
            SCRIPT["mps"]["cut"],
            FadeIn(cut_line), FadeIn(scissors),
            middle_bond.animate.set_color(CUT_COLOR),
            threads.animate.set_color(CUT_COLOR),
            Create(left_glow), Create(right_glow),
            FadeIn(left_text), FadeIn(right_text),
            wait_after=0.6,
        )

        self.play(bonds[0].animate.set_opacity(0.4), bonds[2].animate.set_opacity(0.4), run_time=0.4)

        # Indicate the severed threads
        self.play(Indicate(threads, scale_factor=1.1, color=CUT_COLOR), run_time=0.6)

        # Entanglement bound
        ent_bound = MathTex(r"S_{\text{cut}} \;\le\; \log D", font_size=26, color=ENTROPY_COLOR)
        ent_bound.next_to(cut_line, DOWN, buff=0.3)

        channel_hint = Text("Cutting D threads → max log D entanglement", font="Arial", font_size=14, color=GRAY)
        channel_hint.next_to(ent_bound, DOWN, buff=0.2)

        self.speak(SCRIPT["mps"]["capacity"], FadeIn(ent_bound), FadeIn(channel_hint), wait_after=1.0)

        # Fade out left/right highlights before bridge
        self.play(FadeOut(left_glow), FadeOut(right_glow), FadeOut(left_text), FadeOut(right_text), run_time=0.5)

        # Bridge
        bridge = MathTex(r"\text{ABP width} \;=\; \text{MPS bond dimension } D", font_size=28)
        bridge.set_color_by_gradient(BOND_COLOR, TENSOR_COLOR)
        self.safe_bottom(bridge)

        connector = Arrow(start=D_label.get_bottom() + DOWN * 0.1, end=bridge.get_top() + UP * 0.1, stroke_width=2, buff=0.1, color=GOLD)

        # === NEW: Legend under the bridge ===
        legend = VGroup(
            Text("ABP: # lanes at narrowest layer", font="Arial", font_size=12, color=GRAY),
            Text("MPS: belt thickness = bond dimension D", font="Arial", font_size=12, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.05)
        legend.next_to(bridge, DOWN, buff=0.15)

        self.speak(SCRIPT["mps"]["bridge"], Write(bridge), Create(connector), FadeIn(legend), wait_after=1.2)

        self.scene_transition()

        act_card = self.create_act_card("Act II", "How to weigh a computation")
        self.speak(SCRIPT["act2"]["card"], FadeIn(act_card, scale=0.95), wait_after=1.5)

        recap = Text("ABP width ↔ Bond dimension D ↔ Entanglement across cuts", font="Arial", font_size=18, color=GRAY)
        recap.move_to(CONTENT_SHIFT)

        self.play(FadeOut(act_card))
        self.speak(SCRIPT["act2"]["recap"], FadeIn(recap), wait_after=1.2)
        self.play(FadeOut(recap))


# =============================================================================
# SCENE 04: ENTROPY (Weather + Dice Analogy)
# =============================================================================

class Scene04_Entropy(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """Entropy with weather forecast and animated rolling die."""

    def animate_die_roll(self, die_mobject, target_value, color=WHITE):
        """Helper to spin the die and land on a new face."""
        new_die = self.make_dice(value=target_value, color=color)
        new_die.move_to(die_mobject)
        # Match scale of existing die
        new_die.scale(die_mobject[0].width / 0.6)

        return AnimationGroup(
            Rotate(die_mobject, angle=PI, axis=UP),  # 3D spin effect
            Transform(die_mobject, new_die),
            run_time=0.25
        )

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=3)

        title = self.create_title("Entanglement Entropy")
        self.play(FadeIn(title))
        self.speak(SCRIPT["entropy"]["setup"])

        # Weather analogy
        analogy_box = self.create_analogy_box("Like weather forecast certainty", "🌤️")
        analogy_box.move_to(CONTENT_SHIFT + UP * 1.0)
        self.speak(SCRIPT["entropy"]["analogy"], FadeIn(analogy_box), wait_after=1.0)
        self.play(FadeOut(analogy_box))

        # --- THE GENERATOR (Single Die) ---
        main_die = self.make_dice(value=1)
        main_die.move_to(CONTENT_SHIFT + UP * 1.5)

        die_label = Text("The Generator", font="Arial", font_size=14, color=GRAY)
        die_label.next_to(main_die, UP, buff=0.2)

        self.play(FadeIn(main_die), FadeIn(die_label))
        self.speak(SCRIPT["entropy"]["bars_intro"], wait_after=0.5)

        # --- LOW ENTROPY (Loaded Die) ---
        # Bars spike at 6
        bars_low = self.make_eigenvalue_bars(
            [0.02, 0.02, 0.03, 0.03, 0.05, 0.85],
            bar_width=0.45, max_height=2.5, base_y=-1.5, color=EASY_COLOR
        )
        bars_low.shift(CONTENT_SHIFT)
        self.play(*[GrowFromEdge(b, DOWN) for b in bars_low])

        label_low = Text("PREDICTABLE", font="Arial", font_size=24, color=EASY_COLOR, weight=BOLD)
        label_low.next_to(bars_low, RIGHT, buff=0.5)
        loaded_hint = Text("Loaded die → always 6", font="Arial", font_size=12, color=GRAY)
        loaded_hint.next_to(label_low, DOWN, buff=0.15)

        # Animate the die rolling 6 repeatedly (Green)
        self.speak(
            SCRIPT["entropy"]["low"],
            Write(label_low), FadeIn(loaded_hint),
            LaggedStart(
                self.animate_die_roll(main_die, 6, color=EASY_COLOR),
                self.animate_die_roll(main_die, 6, color=EASY_COLOR),
                self.animate_die_roll(main_die, 6, color=EASY_COLOR),
                lag_ratio=0.8
            ),
            wait_after=0.5
        )

        # --- HIGH ENTROPY (Fair Die) ---
        # Transform bars to uniform
        bars_high = self.make_eigenvalue_bars(
            [1 / 6] * 6, bar_width=0.45, max_height=2.5, base_y=-1.5, color=ENTROPY_COLOR
        )
        bars_high.shift(CONTENT_SHIFT)

        self.speak(
            SCRIPT["entropy"]["transform"],
            *[Transform(b_old, b_new) for b_old, b_new in zip(bars_low, bars_high)],
            FadeOut(loaded_hint),
            wait_after=0.5
        )

        label_high = Text("MAXIMUM CHAOS", font="Arial", font_size=24, color=ENTROPY_COLOR, weight=BOLD)
        label_high.next_to(bars_high, RIGHT, buff=0.5)
        fair_hint = Text("Fair die → random output", font="Arial", font_size=12, color=GRAY)
        fair_hint.next_to(label_high, DOWN, buff=0.15)

        # Animate the die rolling randomly (Pink/Red)
        self.speak(
            SCRIPT["entropy"]["high"],
            Transform(label_low, label_high), FadeIn(fair_hint),
            # Roll random sequence
            LaggedStart(
                self.animate_die_roll(main_die, 1, color=ENTROPY_COLOR),
                self.animate_die_roll(main_die, 4, color=ENTROPY_COLOR),
                self.animate_die_roll(main_die, 2, color=ENTROPY_COLOR),
                self.animate_die_roll(main_die, 5, color=ENTROPY_COLOR),
                lag_ratio=0.5
            ),
            wait_after=0.5
        )

        # Formula
        formula = MathTex(r"S = -\sum p_i \log p_i", font_size=32)
        formula.move_to(CONTENT_SHIFT + DOWN * 3)
        formula_hint = Text("Peaked = low S, Flat = high S", font="Arial", font_size=12, color=GRAY)
        formula_hint.next_to(formula, DOWN, buff=0.1)

        self.speak(SCRIPT["entropy"]["formula"], Write(formula), FadeIn(formula_hint), wait_after=1.2)

        self.scene_transition()

# =============================================================================
# SCENE 05: CAPACITY (Highway Traffic + Pipe with Explicit Cut)
# =============================================================================

class Scene05_Capacity(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """
    Entropic Capacity via pipe/bottleneck metaphor.

    Visual story:
    - Pipe with varying radius = computation with varying local bandwidth
    - Vertical cut at narrowest section = capacity-limiting cut (mirrors MPS cut)
    - Water particles congest there = too much information, not enough bandwidth
    - Theorem: E_ABP(P) = log D_min(P)
    - Bridge: this narrowest section is the same bottleneck as ABP width / MPS D_min
    """

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=4)

        title = self.create_title("Entropic Capacity")
        self.play(FadeIn(title))
        self.speak(SCRIPT["capacity"]["intro"])

        # Multiple analogies
        analogies = VGroup(
            Text("Highway: 6 lanes to 2 lanes = traffic jam", font="Arial", font_size=14),
            Text("Internet: fast fiber to slow router = buffering", font="Arial", font_size=14),
            Text("Pipe: wide to narrow = pressure buildup", font="Arial", font_size=14),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15)
        analogies.move_to(CONTENT_SHIFT + UP * 1.5)

        self.speak(SCRIPT["capacity"]["analogy"], FadeIn(analogies, lag_ratio=0.2), wait_after=1.0)
        self.play(FadeOut(analogies))

        # Pipe geometry with clear bottleneck
        bottleneck_idx = 3
        pipe = self.make_pipe_with_bottleneck(n_segments=6, bottleneck_idx=bottleneck_idx)
        pipe.shift(DOWN * 0.3 + CONTENT_SHIFT)

        # Labels for input/output sides
        left_label = Text("input side", font="Arial", font_size=14, color=GRAY)
        left_label.next_to(pipe[0], UP, buff=0.2)
        right_label = Text("output side", font="Arial", font_size=14, color=GRAY)
        right_label.next_to(pipe[-1], UP, buff=0.2)

        self.speak(
            SCRIPT["capacity"]["pipe"],
            FadeIn(pipe, shift=UP * 0.1),
            FadeIn(left_label), FadeIn(right_label),
            wait_after=0.8
        )

        # Highlight bottleneck segment
        bottleneck = pipe[bottleneck_idx]
        highlight = SurroundingRectangle(bottleneck, color=GOLD, buff=0.08, corner_radius=0.08)
        self.play(Create(highlight), run_time=0.6)

        # Vertical cut line through bottleneck (mirrors MPS cut!)
        cut_line = DashedLine(
            bottleneck.get_top() + UP * 0.3,
            bottleneck.get_bottom() + DOWN * 0.3,
            color=CUT_COLOR, stroke_width=3
        )
        cut_line.move_to(bottleneck.get_center())
        cut_label = Text("capacity-limiting cut", font="Arial", font_size=14, color=CUT_COLOR)
        cut_label.next_to(cut_line, UP, buff=0.15)

        self.play(FadeIn(cut_line), FadeIn(cut_label), run_time=0.7)

        # Water particles approaching and congesting
        water = self.make_water_particles(20, BOND_COLOR)
        for i, p in enumerate(water):
            row, col = divmod(i, 5)
            x = pipe[0].get_left()[0] + 0.3 + col * 0.25
            y = pipe[0].get_center()[1] + (row - 1.5) * 0.15
            p.move_to([x, y, 0])

        self.add(water)

        # Target pile-up positions near bottleneck
        pile_targets = []
        for i in range(len(water)):
            tx = bottleneck.get_left()[0] + 0.1 + (i % 8) * 0.12
            ty = bottleneck.get_center()[1] + np.random.uniform(-0.08, 0.08)
            pile_targets.append([tx, ty, 0])

        # Flow animation
        self.speak(SCRIPT["capacity"]["flow"], *[p.animate.shift(RIGHT * 3) for p in water], wait_after=0.3)

        # Congestion at the cut
        self.play(*[p.animate.move_to(t).set_color(ENTROPY_COLOR) for p, t in zip(water, pile_targets)], run_time=1.0)

        # Some turn red: overloaded
        jam_label = Text("Traffic jam at the cut!", font="Arial", font_size=14, color=HARD_COLOR)
        jam_label.next_to(bottleneck, DOWN, buff=0.3)

        self.play(
            water[0].animate.set_color(HARD_COLOR),
            water[1].animate.set_color(HARD_COLOR),
            water[2].animate.set_color(HARD_COLOR),
            FadeIn(jam_label),
            run_time=0.3
        )

        self.play(FadeOut(water), FadeOut(jam_label))

        # Clear stage: fade labels before moving pipe and showing theorem
        self.play(
            FadeOut(left_label), FadeOut(right_label), FadeOut(cut_label),
            run_time=0.4
        )

        # Move pipe down to make room for theorem
        self.play(
            pipe.animate.shift(DOWN * 0.8).scale(0.65),
            highlight.animate.shift(DOWN * 0.8).scale(0.65),
            cut_line.animate.shift(DOWN * 0.8).scale(0.8),
        )

        # Theorem: E_ABP(P) = log D_min(P)
        theorem_box = RoundedRectangle(width=8, height=1.8, corner_radius=0.15, fill_color=ENTROPY_COLOR, fill_opacity=0.1, stroke_color=ENTROPY_COLOR, stroke_width=3)
        theorem_box.move_to(UP * 0.8 + CONTENT_SHIFT)

        theorem_eq = MathTex(r"E_{\text{ABP}}(P) = \log D_{\min}(P)", font_size=36)
        theorem_eq.move_to(theorem_box)

        self.speak(
            SCRIPT["capacity"]["theorem"],
            DrawBorderThenFill(theorem_box), Write(theorem_eq),
            wait_after=1.3
        )

        # Emphasis pulse
        self.play(theorem_box.animate.scale(1.04), run_time=0.2)
        self.play(theorem_box.animate.scale(1 / 1.04), run_time=0.2)

        # Bridge: connect the cut to the theorem
        bridge_arrow = Arrow(
            start=cut_line.get_top() + UP * 0.2,
            end=theorem_box.get_bottom() + DOWN * 0.1,
            stroke_width=2, color=GOLD, buff=0.1
        )

        bridge_text = Text(
            "Same bottleneck as:\n• min ABP width\n• min MPS bond D",
            font="Arial", font_size=12, color=GRAY, line_spacing=1.1
        )
        bridge_text.next_to(theorem_box, RIGHT, buff=0.3)

        self.play(Create(bridge_arrow), FadeIn(bridge_text), run_time=0.8)
        self.wait(0.8)

        self.scene_transition()

        # Act III card
        act_card = self.create_act_card("Act III", "How to compare computations")
        self.speak(SCRIPT["act3"]["card"], FadeIn(act_card, scale=0.95), wait_after=1.5)

        recap = Text("Width ↔ Bond dimension ↔ Pipe diameter — all the same bottleneck", font="Arial", font_size=16, color=GRAY)
        recap.move_to(CONTENT_SHIFT)

        # Add visual icons to support the text
        # Highway icon (lanes)
        highway_icon = VGroup(
            Rectangle(width=0.8, height=0.3, fill_color=BOND_COLOR, fill_opacity=0.3, stroke_color=BOND_COLOR, stroke_width=1),
            DashedLine(LEFT * 0.35, RIGHT * 0.35, color=WHITE, stroke_width=1),
        )
        highway_label = Text("Width", font="Arial", font_size=11, color=BOND_COLOR)
        highway_group = VGroup(highway_icon, highway_label).arrange(DOWN, buff=0.1)

        # Tensor icon (bond between squares)
        tensor_icon = VGroup(
            Square(side_length=0.3, fill_color=TENSOR_COLOR, fill_opacity=0.3, stroke_color=TENSOR_COLOR, stroke_width=1),
            Line(RIGHT * 0.15, RIGHT * 0.4, color=TENSOR_COLOR, stroke_width=3),
            Square(side_length=0.3, fill_color=TENSOR_COLOR, fill_opacity=0.3, stroke_color=TENSOR_COLOR, stroke_width=1).shift(RIGHT * 0.55),
        )
        tensor_label = Text("Bond D", font="Arial", font_size=11, color=TENSOR_COLOR)
        tensor_group = VGroup(tensor_icon, tensor_label).arrange(DOWN, buff=0.1)

        # Pipe icon
        pipe_icon = self.make_pipe_with_bottleneck(n_segments=3, bottleneck_idx=1, max_r=0.15, min_r=0.08, color=ENTROPY_COLOR)
        pipe_icon.scale(0.8)
        pipe_label = Text("Pipe", font="Arial", font_size=11, color=ENTROPY_COLOR)
        pipe_group = VGroup(pipe_icon, pipe_label).arrange(DOWN, buff=0.1)

        # Arrange all three icons
        equiv_icons = VGroup(highway_group, tensor_group, pipe_group).arrange(RIGHT, buff=1.0)
        equiv_icons.next_to(recap, UP, buff=0.6)

        # Equal signs between them
        eq1 = MathTex("=", font_size=28, color=GRAY).move_to((highway_group.get_right() + tensor_group.get_left()) / 2)
        eq2 = MathTex("=", font_size=28, color=GRAY).move_to((tensor_group.get_right() + pipe_group.get_left()) / 2)

        self.play(FadeOut(act_card))
        self.speak(
            SCRIPT["act3"]["recap"],
            FadeIn(equiv_icons), FadeIn(eq1), FadeIn(eq2), FadeIn(recap),
            wait_after=1.2
        )
        self.play(FadeOut(recap), FadeOut(equiv_icons), FadeOut(eq1), FadeOut(eq2))


# =============================================================================
# SCENE 06: MONOTONICITY (Blurring + Container)
# =============================================================================

class Scene06_Mono(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """Monotonicity with photo blurring and container metaphors."""

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=5)

        title = self.create_title("Monotonicity")
        self.play(FadeIn(title))
        self.speak(SCRIPT["mono"]["intro"])

        # Photo blurring analogy
        analogy_box = self.create_analogy_box("You can blur a photo, but never un-blur it", "📸")
        analogy_box.move_to(CONTENT_SHIFT + UP * 1.0)

        self.speak(SCRIPT["mono"]["analogy"], FadeIn(analogy_box), wait_after=1.0)

        # Sharp → Blurry visualization
        sharp_rect = Square(side_length=1.5, fill_color=EASY_COLOR, fill_opacity=0.8, stroke_color=WHITE, stroke_width=2)
        sharp_rect.shift(LEFT * 2 + CONTENT_SHIFT)
        sharp_label = Text("Sharp", font="Arial", font_size=14, color=EASY_COLOR)
        sharp_label.next_to(sharp_rect, DOWN, buff=0.1)

        blurry_rect = Square(side_length=1.5, fill_color=EASY_COLOR, fill_opacity=0.2, stroke_color=GRAY, stroke_width=1)
        blurry_rect.shift(RIGHT * 2 + CONTENT_SHIFT)
        blurry_label = Text("Blurry", font="Arial", font_size=14, color=GRAY)
        blurry_label.next_to(blurry_rect, DOWN, buff=0.1)

        arrow = Arrow(sharp_rect.get_right(), blurry_rect.get_left(), buff=0.3, color=GOLD)
        arrow_label = Text("✓ OK", font="Arial", font_size=12, color=GOLD)
        arrow_label.next_to(arrow, UP, buff=0.05)

        no_arrow = Arrow(blurry_rect.get_left() + DOWN * 0.5, sharp_rect.get_right() + DOWN * 0.5, buff=0.3, color=HARD_COLOR)
        no_label = Text("✗ Impossible", font="Arial", font_size=12, color=HARD_COLOR)
        no_label.next_to(no_arrow, DOWN, buff=0.05)

        self.play(FadeIn(sharp_rect), FadeIn(sharp_label), FadeIn(blurry_rect), FadeIn(blurry_label))
        self.play(GrowArrow(arrow), FadeIn(arrow_label))
        self.play(GrowArrow(no_arrow), FadeIn(no_label))

        self.wait(1)
        self.play(FadeOut(sharp_rect), FadeOut(sharp_label), FadeOut(blurry_rect), FadeOut(blurry_label), FadeOut(arrow), FadeOut(arrow_label), FadeOut(no_arrow), FadeOut(no_label), FadeOut(analogy_box))

        # Container
        container_P = Square(side_length=4.5, color=TENSOR_COLOR, fill_opacity=0.1, stroke_width=3)
        container_P.shift(CONTENT_SHIFT)
        label_P = Text("Container P", font="Arial", font_size=16, color=TENSOR_COLOR)
        label_P.next_to(container_P, UP, buff=0.2)

        self.speak(SCRIPT["mono"]["container"], Create(container_P), Write(label_P), wait_after=0.8)

        object_Q = self.make_trek_badge(size=2.5, color=HARD_COLOR)
        object_Q.shift(CONTENT_SHIFT)
        label_Q = Text("Spiky Q", font="Arial", font_size=14, color=WHITE)
        label_Q.move_to(object_Q)

        self.speak(SCRIPT["mono"]["overflow"], FadeIn(object_Q), Write(label_Q), wait_after=0.8)

        self.play(object_Q.animate.scale(1.1), run_time=0.5)
        self.play(object_Q.animate.shift(RIGHT * 2.6), label_Q.animate.shift(RIGHT * 2.6), run_time=0.6)

        overflow_alert = Text("DOESN'T FIT!", font="Arial", font_size=18, color=HARD_COLOR, weight=BOLD)
        overflow_alert.next_to(container_P, DOWN, buff=0.3)
        self.play(FadeIn(overflow_alert))

        self.play(FadeOut(container_P), FadeOut(object_Q), FadeOut(label_P), FadeOut(label_Q), FadeOut(overflow_alert))

        inequality = MathTex(r"E(Q) > E(P) \implies Q \notin \overline{\text{Orbit}(P)}", font_size=32)
        inequality.set_color_by_gradient(HARD_COLOR, TENSOR_COLOR)
        inequality.move_to(CONTENT_SHIFT)

        ineq_hint = Text("Bigger capacity can't fit in smaller container", font="Arial", font_size=14, color=GRAY)
        ineq_hint.next_to(inequality, DOWN, buff=0.2)

        self.speak(SCRIPT["mono"]["inequality"], Write(inequality), FadeIn(ineq_hint), wait_after=1.0)

        rule = Text("Blurring can't sharpen. Compression can't add detail.", font="Arial", font_size=18, color=GRAY)
        rule.next_to(ineq_hint, DOWN, buff=0.3)

        self.speak(SCRIPT["mono"]["mono_rule"], FadeIn(rule), wait_after=1.2)
        self.scene_transition()


# =============================================================================
# SCENE 07: FINDINGS (Ice Crystal vs Water Drop)
# =============================================================================

class Scene07_Findings(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """Findings with ice crystal vs water drop stability visualization."""

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=6)

        title = self.create_title("Experimental Findings", "The Stability Gap")
        self.play(FadeIn(title))
        self.speak(SCRIPT["findings"]["intro"])

        # Compression Wall - text replaced with drawn icon
        wall_title = Text("The Compression Wall", font="Arial", font_size=24, color=GOLD, weight=BOLD)
        wall_icon = VGroup(
            Rectangle(width=0.4, height=0.3, fill_color=GOLD, fill_opacity=0.7, stroke_width=0),
            Rectangle(width=0.4, height=0.3, fill_color=GOLD, fill_opacity=0.7, stroke_width=0).shift(RIGHT * 0.15 + UP * 0.15),
        )
        wall_icon.next_to(wall_title, LEFT, buff=0.2)
        wall_header = VGroup(wall_icon, wall_title)
        wall_header.move_to(CONTENT_SHIFT + UP * 2.5)

        # Bars positioned lower with more spacing
        det_bars = self.make_eigenvalue_bars([0.25, 0.25, 0.25, 0.25], bar_width=0.4, max_height=1.5, base_y=-1.8, color=EASY_COLOR)
        det_bars.shift(LEFT * 2.5 + CONTENT_SHIFT)
        det_label = Text("det₄", font="Arial", font_size=18, color=EASY_COLOR)
        det_label.next_to(det_bars, UP, buff=0.2)

        perm_bars = self.make_eigenvalue_bars([0.25, 0.25, 0.25, 0.25], bar_width=0.4, max_height=1.5, base_y=-1.8, color=HARD_COLOR)
        perm_bars.shift(RIGHT * 2.5 + CONTENT_SHIFT)
        perm_label = Text("perm₄", font="Arial", font_size=18, color=HARD_COLOR)
        perm_label.next_to(perm_bars, UP, buff=0.2)

        # "IDENTICAL TWINS" positioned ABOVE the bars, between labels
        equals = Text("IDENTICAL TWINS!", font="Arial", font_size=20, color=GOLD, weight=BOLD)
        equals.move_to(CONTENT_SHIFT + UP * 0.8)  # Above the bars
        # Add twin icon
        twin_icon = VGroup(
            Circle(radius=0.12, fill_color=GOLD, fill_opacity=0.6, stroke_width=1, stroke_color=GOLD),
            Circle(radius=0.12, fill_color=GOLD, fill_opacity=0.6, stroke_width=1, stroke_color=GOLD).shift(RIGHT * 0.3),
        )
        twin_icon.next_to(equals, LEFT, buff=0.2)

        self.speak(
            SCRIPT["findings"]["wall"],
            Write(wall_header),
            *[GrowFromEdge(b, DOWN) for b in det_bars],
            *[GrowFromEdge(b, DOWN) for b in perm_bars],
            FadeIn(det_label), FadeIn(perm_label), FadeIn(equals), FadeIn(twin_icon),
            wait_after=1.2
        )

        # Crossover text positioned below the TWINS text, not below the bars
        crossover = Text("Crossover at N ≈ 14 (asymptotic advantage)", font="Arial", font_size=16, color=GRAY)
        crossover.next_to(equals, DOWN, buff=0.2)

        self.speak(SCRIPT["findings"]["crossover"], FadeIn(crossover), wait_after=1.2)

        self.play(FadeOut(wall_header), FadeOut(det_bars), FadeOut(perm_bars), FadeOut(det_label), FadeOut(perm_label), FadeOut(equals), FadeOut(twin_icon), FadeOut(crossover))

        # Stability Gap with ice/water analogy - use drawn icons
        stability_title = Text("The Stability Gap", font="Arial", font_size=24, color=GOLD, weight=BOLD)
        # Ice crystal icon
        ice_icon = RegularPolygon(n=6, radius=0.2, color=FROZEN_COLOR, fill_opacity=0.5, stroke_width=2)
        # Water drop icon
        water_icon = Circle(radius=0.15, fill_color=FLUID_COLOR, fill_opacity=0.5, stroke_color=FLUID_COLOR, stroke_width=2)
        water_icon.stretch(1.3, 1)  # Make it drop-shaped
        vs_text = Text("vs", font="Arial", font_size=16, color=GRAY)
        stability_icons = VGroup(ice_icon, vs_text, water_icon).arrange(RIGHT, buff=0.15)
        stability_icons.next_to(stability_title, LEFT, buff=0.3)
        stability_header = VGroup(stability_icons, stability_title)
        stability_header.move_to(CONTENT_SHIFT + UP * 2.5)

        self.speak(SCRIPT["findings"]["stability_intro"], FadeIn(stability_header), wait_after=0.5)

        # Ice crystal vs water drop setup
        analogy_text = Text("Ice crystal vs Water droplet — same H₂O, different response to poking", font="Arial", font_size=14, color=GRAY)
        analogy_text.move_to(CONTENT_SHIFT + UP * 1.8)

        self.speak(SCRIPT["findings"]["stability_setup"], FadeIn(analogy_text), wait_after=0.8)

        # Create icons
        det_icon = self.make_ice_crystal(size=0.8)
        det_icon.shift(LEFT * 3 + CONTENT_SHIFT)
        det_label2 = MathTex(r"|\det_N\rangle", font_size=28, color=FROZEN_COLOR)
        det_label2.next_to(det_icon, UP, buff=0.3)
        # Use drawn snowflake icon instead of emoji
        frozen_icon = RegularPolygon(n=6, radius=0.12, color=FROZEN_COLOR, fill_opacity=0.6, stroke_width=1)
        frozen_text = Text("FROZEN", font="Arial", font_size=14, color=FROZEN_COLOR, weight=BOLD)
        det_state = VGroup(frozen_icon, frozen_text).arrange(RIGHT, buff=0.1)
        det_state.next_to(det_icon, DOWN, buff=0.2)

        perm_icon = self.make_water_drop(size=0.8)
        perm_icon.shift(RIGHT * 3 + CONTENT_SHIFT)
        perm_label2 = MathTex(r"|\mathrm{perm}_N\rangle", font_size=28, color=FLUID_COLOR)
        perm_label2.next_to(perm_icon, UP, buff=0.3)
        # Use drawn drop icon instead of emoji
        fluid_icon = Circle(radius=0.1, fill_color=FLUID_COLOR, fill_opacity=0.6, stroke_width=1, stroke_color=FLUID_COLOR)
        fluid_icon.stretch(1.3, 1)
        fluid_text = Text("FLUID", font="Arial", font_size=14, color=FLUID_COLOR, weight=BOLD)
        perm_state = VGroup(fluid_icon, fluid_text).arrange(RIGHT, buff=0.1)
        perm_state.next_to(perm_icon, DOWN, buff=0.2)

        self.play(
            FadeIn(det_icon), Write(det_label2), Write(det_state),
            FadeIn(perm_icon), Write(perm_label2), Write(perm_state),
        )

        # Entropy gauges
        det_entropy = ValueTracker(1.0)
        perm_entropy = ValueTracker(1.0)

        det_gauge_frame = Rectangle(height=2.0, width=0.35, stroke_color=WHITE, stroke_width=2, fill_opacity=0)
        det_gauge_frame.next_to(det_icon, RIGHT, buff=0.5)

        perm_gauge_frame = Rectangle(height=2.0, width=0.35, stroke_color=WHITE, stroke_width=2, fill_opacity=0)
        perm_gauge_frame.next_to(perm_icon, LEFT, buff=0.5)

        def get_det_fill():
            fill = Rectangle(height=2.0 * det_entropy.get_value(), width=0.31, fill_color=FROZEN_COLOR, fill_opacity=0.8, stroke_width=0)
            fill.move_to(det_gauge_frame.get_center())
            fill.align_to(det_gauge_frame, DOWN)
            return fill

        def get_perm_fill():
            fill = Rectangle(height=2.0 * perm_entropy.get_value(), width=0.31, fill_color=FLUID_COLOR, fill_opacity=0.8, stroke_width=0)
            fill.move_to(perm_gauge_frame.get_center())
            fill.align_to(perm_gauge_frame, DOWN)
            return fill

        det_gauge_fill = always_redraw(get_det_fill)
        perm_gauge_fill = always_redraw(get_perm_fill)

        self.play(FadeIn(det_gauge_frame), FadeIn(det_gauge_fill), FadeIn(perm_gauge_frame), FadeIn(perm_gauge_fill))

        self.speak(SCRIPT["findings"]["stability"], wait_after=0.5)

        command_text = Text("Applying heat / random GL(N) filters...", font="Arial", font_size=18, color=GLOW_BLUE)
        command_text.to_edge(DOWN, buff=0.8).shift(CONTENT_SHIFT)

        self.speak(SCRIPT["findings"]["simulation"], Write(command_text), wait_after=0.3)

        # Simulation
        for i in range(5):
            drop_val = np.random.uniform(0.3, 0.7)

            self.play(
                det_entropy.animate.set_value(np.random.uniform(0.95, 1.0)),
                perm_entropy.animate.set_value(drop_val),
                perm_icon.animate.scale(np.random.uniform(0.8, 1.2)),
                run_time=1.0,
                rate_func=smooth
            )
            self.play(perm_entropy.animate.set_value(drop_val + np.random.uniform(0.1, 0.2)), run_time=0.3)

        self.play(FadeOut(command_text))

        conclusion = Text("Different neighborhoods — topological separation!", font="Arial", font_size=20, color=GOLD)
        conclusion.move_to(CONTENT_SHIFT + DOWN * 2.8)

        self.speak(SCRIPT["findings"]["conclusion"], Write(conclusion), wait_after=1.5)

        self.scene_transition()


# =============================================================================
# SCENE 08: SPD (X-Ray Scanner)
# =============================================================================

class Scene08_SPD(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """SPD with X-ray scanner and shadow metaphor."""

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=7)

        title = self.create_title("Shifted Partial Derivatives")
        self.play(FadeIn(title))

        adv_badge = RoundedRectangle(width=2.5, height=0.6, corner_radius=0.15, fill_color=GLOW_BLUE, fill_opacity=0.2, stroke_color=GLOW_BLUE, stroke_width=1.5)
        adv_text = Text("Advanced", font="Arial", font_size=14, color=GLOW_BLUE)
        adv_text.move_to(adv_badge)
        adv = VGroup(adv_badge, adv_text)
        adv.to_corner(UR, buff=0.3).shift(LEFT * SIDEBAR_WIDTH / 2)

        self.speak(SCRIPT["spd"]["advanced"], FadeIn(adv), wait_after=0.5)
        self.speak(SCRIPT["spd"]["intro"])

        # X-ray analogy
        analogy = Text("Like airport X-ray showing luggage compartments", font="Arial", font_size=14, color=GRAY)
        analogy.move_to(CONTENT_SHIFT + UP * 1.5)

        self.play(FadeIn(analogy))

        # Setup - use spiky blob to show complex polynomial structure
        P_blob = self.make_spiky_blob(color=EASY_COLOR, seed=42)
        P_blob.scale(0.8).shift(LEFT * 2.5 + CONTENT_SHIFT)
        P_label = MathTex("P(x)", font_size=24, color=EASY_COLOR)
        P_label.move_to(P_blob)

        screen = self.make_shadow_screen(height=1.6)
        screen.next_to(P_blob, RIGHT, buff=1.5)
        screen_label = Text("Screen", font="Arial", font_size=12, color=GRAY)
        screen_label.next_to(screen, UP, buff=0.1)

        shelf = Line(LEFT, RIGHT, color=WHITE, stroke_width=2).set_length(3.5)
        shelf.move_to(RIGHT * 3.5 + CONTENT_SHIFT + DOWN * 0.5)
        shelf_label = Text("SPD Dimension", font="Arial", font_size=14, color=GRAY)
        shelf_label.next_to(shelf, DOWN, buff=0.15)

        self.play(FadeIn(P_blob), Write(P_label), FadeIn(screen), FadeIn(screen_label), FadeIn(shelf), FadeIn(shelf_label))

        beam_labels = [r"\partial^1", r"\partial^2", r"\partial^3"]
        blocks = VGroup()
        beams = VGroup()

        self.speak(SCRIPT["spd"]["scanner"], wait_after=0)

        for i, lab in enumerate(beam_labels):
            # Fix: anchor beams relative to blob's left edge, not center
            start_point = P_blob.get_left() + LEFT * 1.2 + UP * (0.6 - i * 0.5)
            beam_arrow = Arrow(start_point, P_blob.get_left(), color=GLOW_BLUE, buff=0)
            beam_lbl = MathTex(lab, font_size=20, color=GLOW_BLUE)
            beam_lbl.next_to(beam_arrow, UP, buff=0.05)

            shadow = self.make_shadow_shape(i, size=0.4)
            shadow.move_to(screen[0].get_center())

            block = Square(side_length=0.4, fill_color=ENTROPY_COLOR, fill_opacity=0.8, stroke_color=WHITE, stroke_width=1)
            block.move_to(shelf.get_left() + RIGHT * (0.4 + i * 0.6) + UP * 0.25)

            self.play(GrowArrow(beam_arrow), FadeIn(beam_lbl), run_time=0.4)
            self.play(FadeIn(shadow, shift=RIGHT * 0.2), run_time=0.3)
            # Fix: use ReplacementTransform so shadow becomes block (no lingering copies)
            self.play(ReplacementTransform(shadow, block), run_time=0.5)
            blocks.add(block)
            beams.add(beam_arrow, beam_lbl)

        block_hint = Text("3 compartments = SPD dim 3", font="Arial", font_size=12, color=GOLD)
        block_hint.next_to(shelf, RIGHT, buff=0.2)

        self.speak(SCRIPT["spd"]["dimension"], Indicate(blocks, scale_factor=1.1), FadeIn(block_hint), wait_after=0.8)

        # Clear everything before showing chain
        self.play(FadeOut(P_blob), FadeOut(P_label), FadeOut(beams), FadeOut(screen), FadeOut(screen_label), FadeOut(shelf), FadeOut(shelf_label), FadeOut(blocks), FadeOut(block_hint), FadeOut(analogy))

        chain = MathTex(r"\text{SPD} \Rightarrow \text{Capacity} \Rightarrow \text{Width}", font_size=32)
        chain.set_color_by_gradient(GLOW_BLUE, ENTROPY_COLOR, BOND_COLOR)
        chain.move_to(CONTENT_SHIFT)

        chain_hint = Text("Many compartments → Big capacity → Wide highway", font="Arial", font_size=14, color=GRAY)
        chain_hint.next_to(chain, DOWN, buff=0.2)

        self.speak(SCRIPT["spd"]["chain"], Write(chain), FadeIn(chain_hint), wait_after=1.0)
        self.speak(SCRIPT["spd"]["program"], wait_after=1.2)

        self.scene_transition()


# =============================================================================
# SCENE 09: TAKEAWAYS
# =============================================================================

class Scene09_Takeaways(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    """Takeaways with visual callbacks to metaphors."""

    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()
        self.setup_progress_tracker(current_chapter=8)

        title = Text("Key Takeaways", font="Arial", font_size=44, weight=BOLD)
        title.set_color_by_gradient(BOND_COLOR, TENSOR_COLOR, ENTROPY_COLOR)
        title.to_edge(UP, buff=0.5).shift(CONTENT_SHIFT)

        self.speak(SCRIPT["conclusion"]["recap"], Write(title))

        # Helper to create drawn icons for takeaway cards
        def make_takeaway_icon(icon_type, color):
            if icon_type == "pipe":  # 🚰
                return VGroup(
                    RoundedRectangle(width=0.4, height=0.18, corner_radius=0.03, fill_color=color, fill_opacity=0.6, stroke_width=1, stroke_color=color),
                    Circle(radius=0.06, fill_color=color, fill_opacity=0.8, stroke_width=0).shift(LEFT * 0.25),
                )
            elif icon_type == "camera":  # 📸
                body = RoundedRectangle(width=0.35, height=0.25, corner_radius=0.03, fill_color=color, fill_opacity=0.6, stroke_width=1, stroke_color=color)
                lens = Circle(radius=0.07, fill_color=SIDEBAR_BG, fill_opacity=0.9, stroke_color=color, stroke_width=1)
                return VGroup(body, lens)
            elif icon_type == "highway":  # 🛣️
                road = Rectangle(width=0.5, height=0.25, fill_color=color, fill_opacity=0.4, stroke_color=color, stroke_width=1)
                line = DashedLine(LEFT * 0.2, RIGHT * 0.2, color=WHITE, stroke_width=1)
                return VGroup(road, line)
            elif icon_type == "target":  # 🎯
                outer = Circle(radius=0.15, stroke_color=color, stroke_width=2, fill_opacity=0)
                inner = Circle(radius=0.08, stroke_color=color, stroke_width=1.5, fill_opacity=0)
                center = Dot(radius=0.03, color=color)
                return VGroup(outer, inner, center)
            else:
                return Dot(radius=0.1, color=color)

        takeaways = [
            {"num": "1", "title": "The Object", "desc": "Entropic Capacity E\n= narrowest pipe", "color": BOND_COLOR, "icon_type": "pipe"},
            {"num": "2", "title": "The Property", "desc": "Monotone: blur only,\nnever sharpen", "color": TENSOR_COLOR, "icon_type": "camera"},
            {"num": "3", "title": "The Connection", "desc": "Width = 2^E\n= bottleneck size", "color": ENTROPY_COLOR, "icon_type": "highway"},
            {"num": "4", "title": "The Goal", "desc": "Capacity gap or\nStability gap → proof", "color": HARD_COLOR, "icon_type": "target"}
        ]

        cards = VGroup()
        for t in takeaways:
            card = RoundedRectangle(width=4.2, height=2.0, corner_radius=0.15, fill_color=t["color"], fill_opacity=0.1, stroke_color=t["color"], stroke_width=2)

            # Top row: badge + drawn icon + title
            badge = Circle(radius=0.22, color=t["color"], fill_opacity=0.9, stroke_width=0)
            badge_num = Text(t["num"], font="Arial", font_size=18, color=WHITE, weight=BOLD)
            badge_num.move_to(badge)
            badge_group = VGroup(badge, badge_num)

            icon = make_takeaway_icon(t["icon_type"], t["color"])
            title_text = Text(t["title"], font="Arial", font_size=16, color=t["color"], weight=BOLD)

            # Arrange header row
            header_row = VGroup(badge_group, icon, title_text).arrange(RIGHT, buff=0.12)

            # Description below header
            desc_text = Text(t["desc"], font="Arial", font_size=12, color=WHITE, line_spacing=1.2)

            # Stack header and description vertically
            content = VGroup(header_row, desc_text).arrange(DOWN, buff=0.2, aligned_edge=LEFT)
            content.move_to(card.get_center())

            cards.add(VGroup(card, content))

        cards.arrange_in_grid(rows=2, cols=2, buff=0.3)
        cards.next_to(title, DOWN, buff=0.4).shift(CONTENT_SHIFT)

        voice_texts = [SCRIPT["conclusion"]["object"], SCRIPT["conclusion"]["property"], SCRIPT["conclusion"]["connection"], SCRIPT["conclusion"]["goal"]]

        for card, voice in zip(cards, voice_texts):
            self.speak(voice, FadeIn(card, shift=UP * 0.15, scale=0.95), wait_after=0.3)
            self.play(card.animate.scale(1.03), run_time=0.15)
            self.play(card.animate.scale(1 / 1.03), run_time=0.15)

        # Extended legend
        # Legend with drawn icons instead of emojis
        legend_title = Text("Metaphor Map", font="Arial", font_size=14, color=GOLD, weight=BOLD)
        legend_items = VGroup(
            Text("• Highway lanes → ABP width", font="Arial", font_size=11, color=GRAY),
            Text("• Conveyor belt → MPS bond D", font="Arial", font_size=11, color=GRAY),
            Text("• Fair/loaded die → Entropy", font="Arial", font_size=11, color=GRAY),
            Text("• Narrow pipe → Capacity", font="Arial", font_size=11, color=GRAY),
            Text("• Blur/sharpen → Monotonicity", font="Arial", font_size=11, color=GRAY),
            Text("• Ice/water → Stability", font="Arial", font_size=11, color=GRAY),
            Text("• X-ray scan → SPD dimension", font="Arial", font_size=11, color=GRAY),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.08)
        legend = VGroup(legend_title, legend_items).arrange(DOWN, buff=0.15)
        legend.to_corner(DR, buff=0.3).shift(LEFT * SIDEBAR_WIDTH / 2)

        self.play(FadeIn(legend))
        self.wait(2)

        final = Text("GCT + Tensors + Quantum Information", font="Arial", font_size=18, color=GOLD)
        self.safe_bottom(final)

        self.speak(SCRIPT["conclusion"]["invite"], Write(final), wait_after=2.0)

        self.play(FadeOut(cards), FadeOut(title), FadeOut(final), FadeOut(legend))

        # End card without emoji
        end = Text("Thank You", font="Arial", font_size=48, color=GRAY, weight=BOLD)
        end.shift(CONTENT_SHIFT)
        self.play(FadeIn(end, scale=0.85))
        self.wait(3)


# =============================================================================
# FULL PRESENTATION
# =============================================================================

class FullPresentation(BASE_SCENE, ProductionMixin, MetaphorMixin, ProgressTrackerMixin):
    def construct(self):
        if USE_VOICEOVER:
            self.setup_voice()

        self.setup_progress_tracker(current_chapter=0)

        Scene01_Intro.construct(self)
        self.play(self.update_chapter(1))

        Scene02_ABP.construct(self)
        self.play(self.update_chapter(2))

        Scene03_MPS.construct(self)
        self.play(self.update_chapter(3))

        Scene04_Entropy.construct(self)
        self.play(self.update_chapter(4))

        Scene05_Capacity.construct(self)
        self.play(self.update_chapter(5))

        Scene06_Mono.construct(self)
        self.play(self.update_chapter(6))

        Scene07_Findings.construct(self)
        self.play(self.update_chapter(7))

        Scene08_SPD.construct(self)
        self.play(self.update_chapter(8))

        Scene09_Takeaways.construct(self)


# =============================================================================
# MAIN
# =============================================================================

if __name__ == "__main__":
    print(\"\"\"
╔══════════════════════════════════════════════════════════════════════════════╗
║  ENTROPIC CAPACITY - EXTENDED EDITION                                        ║
╠══════════════════════════════════════════════════════════════════════════════╣
║                                                                              ║
║  EVERY SCENE NOW HAS RICH ASSOCIATIVE CONTEXT                                ║
║                                                                              ║
║  METAPHOR MAP:                                                               ║
║  ═════════════                                                               ║
║  🛣️  ABP      → Highway with toll plazas, packets traveling paths            ║
║  🏭  MPS      → Factory assembly line, conveyor belts, input ports           ║
║  🎲  Entropy  → Weather forecast certainty, loaded vs fair dice              ║
║  🚰  Capacity → Traffic jam, internet buffering, pipe bottleneck             ║
║  📸  Mono     → Photo blur (can't un-blur), container overflow               ║
║  ❄️💧 Findings → Ice crystal (rigid) vs water drop (fluid)                   ║
║  🩻  SPD      → X-ray scanner, luggage compartments, shadow patterns         ║
║                                                                              ║
║  RENDER:                                                                     ║
║  export ELEVENLABS_KEY="your-key"                                            ║
║  manim -pqh entropic_capacity_extended.py FullPresentation                   ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝
    \"\"\")

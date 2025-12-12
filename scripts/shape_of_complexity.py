from manim import *
import numpy as np

# Constants
EASY_COLOR = GREEN
HARD_COLOR = RED
TENSOR_COLOR = BLUE
ENTROPY_COLOR = TEAL
BOND_COLOR = YELLOW
GLOW_BLUE = BLUE_A
SIDEBAR_BG = "#222222"
CONTENT_SHIFT = UP * 0.5

class ShapeOfComplexity(Scene):
    def construct(self):
        self.intro_scene()
        self.abp_scene()
        self.mps_scene()
        self.entropy_scene()
        self.monotonicity_scene()
        self.spd_scene()

    def speak(self, text, anim=None, wait_after=1.0):
        # Subtitle helper
        subtitle = Text(text, font_size=24, color=WHITE).to_edge(DOWN)
        self.play(Write(subtitle), run_time=0.5)
        if anim:
            self.play(anim)
        self.wait(wait_after)
        self.play(FadeOut(subtitle), run_time=0.5)

    def make_pipe_with_bottleneck(self, n_segments=4, bottleneck_idx=1, color=WHITE):
        pipe = VGroup()
        prev = None
        for i in range(n_segments):
            height = 0.2 if i == bottleneck_idx else 0.6
            segment = Rectangle(width=0.8, height=height, color=color, fill_opacity=0.5, stroke_width=0)
            if prev is not None:
                segment.next_to(prev, RIGHT, buff=0)
            pipe.add(segment)
            prev = segment
        pipe.move_to(ORIGIN)
        return pipe

    def make_hook_quadrants(self):
        def make_frame():
            return RoundedRectangle(
                width=3.5, height=2.2, corner_radius=0.15,
                fill_color=SIDEBAR_BG, fill_opacity=0.8,
                stroke_color=GRAY, stroke_width=1
            )

        # Panel A: Speed
        p1 = make_frame()
        road = Line(LEFT * 1.2, RIGHT * 1.2, color=GRAY).move_to(p1).shift(DOWN * 0.3)
        runner = Dot(radius=0.15, color=GOLD).move_to(road.get_start())
        clock = VGroup(Circle(radius=0.3, color=WHITE), Line(ORIGIN, UP*0.2, color=WHITE))
        clock.move_to(p1).shift(UP * 0.4)
        label1 = Text("Speed", font_size=16, color=GRAY).next_to(p1, DOWN, buff=0.1)
        panel1 = VGroup(p1, road, runner, clock, label1)

        # Panel B: Wiring
        p2 = make_frame()
        nodes = VGroup(*[Dot(radius=0.08, color=TENSOR_COLOR) for _ in range(5)])
        nodes.arrange_in_grid(2, 3, buff=0.6).move_to(p2)
        edges = VGroup(
            Line(nodes[0], nodes[3]), Line(nodes[0], nodes[4]),
            Line(nodes[1], nodes[3]), Line(nodes[2], nodes[4])
        ).set_color(GRAY).set_stroke(width=1)
        label2 = Text("Wiring", font_size=16, color=GRAY).next_to(p2, DOWN, buff=0.1)
        panel2 = VGroup(p2, edges, nodes, label2)

        # Panel C: Flow
        p3 = make_frame()
        pipe = self.make_pipe_with_bottleneck(n_segments=4, bottleneck_idx=1, color=ENTROPY_COLOR)
        pipe.scale(0.5).move_to(p3)
        label3 = Text("Flow", font_size=16, color=GRAY).next_to(p3, DOWN, buff=0.1)
        panel3 = VGroup(p3, pipe, label3)

        # Panel D: Structure
        p4 = make_frame()
        blocks = VGroup(*[
            Rectangle(width=0.4, height=0.2, fill_color=HARD_COLOR, fill_opacity=0.8, stroke_width=0)
            for _ in range(6)
        ]).arrange(UP, buff=0)
        blocks.move_to(p4).shift(DOWN * 0.2)
        label4 = Text("Structure", font_size=16, color=GRAY).next_to(p4, DOWN, buff=0.1)
        panel4 = VGroup(p4, blocks, label4)

        panels = VGroup(panel1, panel2, panel3, panel4).arrange_in_grid(2, 2, buff=0.4)
        panels.shift(CONTENT_SHIFT)

        return panels, {"runner": runner, "road": road, "clock": clock}

    def make_shadow_screen(self):
        screen = Rectangle(width=0.1, height=1.5, fill_color=WHITE, fill_opacity=0.2, stroke_width=0)
        base = Line(UP, DOWN, color=WHITE, stroke_width=2).next_to(screen, RIGHT, buff=0)
        return VGroup(screen, base)

    def intro_scene(self):
        # 1. THE VISUAL HOOK
        panels, meta = self.make_hook_quadrants()
        
        self.speak(
            "Welcome to a story about the shape of computation...",
            LaggedStart(
                FadeIn(panels, lag_ratio=0.1),
                AnimationGroup(
                    meta["runner"].animate.move_to(meta["road"].get_end()),
                    Rotate(meta["clock"][1], angle=-2*PI, about_point=meta["clock"][0].get_center()),
                    run_time=2.0
                ),
                lag_ratio=0.5
            )
        )

        self.play(FadeOut(panels, scale=0.8), run_time=0.6)

        # 2. VP vs VNP
        title = Text("VP vs VNP", font_size=56, weight=BOLD)
        title.set_color_by_gradient(EASY_COLOR, HARD_COLOR)
        title.shift(CONTENT_SHIFT + UP * 2)
        
        self.speak("We categorize polynomials by complexity.", FadeIn(title, shift=UP * 0.3))
        
        # VP Box (Order)
        grid_group = VGroup()
        for i in range(5):
            for j in range(5):
                dot = Dot(color=EASY_COLOR, radius=0.08)
                dot.move_to(LEFT*3.5 + (i-2)*0.5*RIGHT + (j-2)*0.5*UP)
                grid_group.add(dot)
        vp_label = Text("Determinant (VP)", font_size=24, color=EASY_COLOR).next_to(grid_group, UP)
        
        self.play(FadeIn(grid_group), Write(vp_label))
        
        # VNP Box (Chaos)
        chaos_group = VGroup()
        for _ in range(25):
            dot = Dot(color=HARD_COLOR, radius=0.08)
            x = np.random.uniform(-1.5, 1.5)
            y = np.random.uniform(-1.5, 1.5)
            dot.move_to(RIGHT*3.5 + x*RIGHT + y*UP)
            chaos_group.add(dot)
        vnp_label = Text("Permanent (VNP)", font_size=24, color=HARD_COLOR).next_to(chaos_group, UP)
        
        self.play(FadeIn(chaos_group), Write(vnp_label))
        
        neq = MathTex(r"\neq", font_size=64).move_to(ORIGIN)
        self.play(Write(neq))
        self.wait(1)
        
        self.play(FadeOut(Group(title, grid_group, chaos_group, vp_label, vnp_label, neq)))

    def abp_scene(self):
        title = Text("Algebraic Branching Program", font_size=32).to_edge(UP)
        self.play(Write(title))
        
        layers = 4
        nodes_per_layer = [1, 3, 3, 1]
        layer_spacing = 3
        node_spacing = 1.5
        
        node_groups = []
        all_nodes = VGroup()
        
        for l in range(layers):
            layer_group = VGroup()
            n = nodes_per_layer[l]
            for i in range(n):
                x = (l - (layers-1)/2) * layer_spacing
                y = (i - (n-1)/2) * node_spacing
                node = Circle(radius=0.3, color=BLUE, fill_opacity=0.5).move_to([x, y, 0])
                layer_group.add(node)
                all_nodes.add(node)
            node_groups.append(layer_group)
            
        self.play(Create(all_nodes))
        
        edges = VGroup()
        for l in range(layers - 1):
            for n1 in node_groups[l]:
                for n2 in node_groups[l+1]:
                    edge = Line(n1.get_right(), n2.get_left(), color=GRAY, stroke_opacity=0.5)
                    edges.add(edge)
                    
        self.play(Create(edges))
        
        # Information Flow
        for _ in range(3):
            l_edges = []
            start = node_groups[0][0]
            next_idx = np.random.randint(0, nodes_per_layer[1])
            target = node_groups[1][next_idx]
            l_edges.append(Line(start.get_center(), target.get_center()))
            
            start = target
            next_idx = np.random.randint(0, nodes_per_layer[2])
            target = node_groups[2][next_idx]
            l_edges.append(Line(start.get_center(), target.get_center()))
            
            start = target
            target = node_groups[3][0]
            l_edges.append(Line(start.get_center(), target.get_center()))
            
            for edge in l_edges:
                self.play(ShowPassingFlash(edge.copy().set_color(YELLOW), time_width=0.5, run_time=0.3))
        
        self.play(FadeOut(Group(title, all_nodes, edges)))

    def mps_scene(self):
        title = Text("Matrix Product State (MPS)", font_size=32).to_edge(UP)
        self.play(Write(title))
        
        tensors = VGroup()
        bonds = VGroup()
        num_tensors = 4
        spacing = 2.5
        
        for i in range(num_tensors):
            x = (i - (num_tensors-1)/2) * spacing
            box = Square(side_length=1.2, color=BLUE, fill_opacity=0.8).move_to([x, 0, 0])
            label = MathTex(f"A_{i+1}").move_to(box.get_center())
            tensors.add(VGroup(box, label))
            
            leg = Line(box.get_bottom(), box.get_bottom() + DOWN*1, color=WHITE)
            tensors.add(leg)
            
            if i < num_tensors - 1:
                bond = Line(box.get_right(), box.get_right() + RIGHT*(spacing-1.2), color=TEAL, stroke_width=8)
                bonds.add(bond)
                
        self.play(Create(tensors), Create(bonds))
        self.mps_group = VGroup(tensors, bonds)
        self.play(FadeOut(title))

    def entropy_scene(self):
        self.play(self.mps_group.animate.shift(UP*1.5))
        
        cut_line = DashedLine(UP*2.5, UP*0.5, color=RED, stroke_width=6)
        cut_text = Text("Cut", color=RED, font_size=20).next_to(cut_line, UP)
        
        self.play(Create(cut_line), Write(cut_text))
        self.wait(1)
        
        self.play(FadeOut(Group(self.mps_group, cut_line, cut_text)))

    def monotonicity_scene(self):
        title = Text("Monotonicity of Capacity", font_size=32).to_edge(UP)
        self.play(Write(title))
        
        blob_p = Ellipse(width=6, height=4, color=RED, fill_opacity=0.2)
        label_p = MathTex("P").move_to(blob_p.get_top() + DOWN*0.5)
        
        blob_q = Ellipse(width=3, height=2, color=GREEN, fill_opacity=0.4).move_to(DOWN*0.5)
        label_q = MathTex("Q").move_to(blob_q.get_center())
        
        self.play(DrawBorderThenFill(blob_p), Write(label_p))
        self.play(DrawBorderThenFill(blob_q), Write(label_q))
        
        arrow = Arrow(label_p.get_bottom(), blob_q.get_top(), color=WHITE)
        deg_text = Text("Degeneration", font_size=16).next_to(arrow, RIGHT)
        self.play(Create(arrow), Write(deg_text))
        
        eq = MathTex(r"Q \in \overline{GL \cdot P} \implies E(Q) \le E(P)").to_edge(DOWN)
        self.play(Write(eq))
        self.wait(2)
        
        self.play(FadeOut(Group(title, blob_p, blob_q, label_p, label_q, arrow, deg_text, eq)))

    def spd_scene(self):
        title = Text("Shifted Partial Derivatives", font_size=32).to_edge(UP)
        self.play(Write(title))
        
        self.speak("Shining many different lights on the polynomial...")

        # 1. SETUP
        P_blob = Ellipse(width=2.5, height=1.8, fill_color=EASY_COLOR, fill_opacity=0.3, color=EASY_COLOR)
        P_blob.shift(LEFT * 2 + CONTENT_SHIFT)
        P_label = MathTex("P(x)").move_to(P_blob)

        screen = self.make_shadow_screen()
        screen.next_to(P_blob, RIGHT, buff=1.5)

        shelf = Line(LEFT, RIGHT, color=WHITE).set_length(3.5)
        shelf.move_to(RIGHT * 3.5 + CONTENT_SHIFT + DOWN * 0.5)
        shelf_label = Text("SPD Dimension", font_size=14, color=GRAY).next_to(shelf, DOWN)

        self.play(FadeIn(P_blob), Write(P_label), FadeIn(screen), FadeIn(shelf), FadeIn(shelf_label))

        # 2. SCANNING ANIMATION
        beams = VGroup()
        blocks = VGroup()
        beam_labels = [r"\partial^1", r"\partial^2", r"\partial^3"]
        
        self.speak("Each derivative is a different probe angle...")

        for i, lab in enumerate(beam_labels):
            start_point = P_blob.get_center() + LEFT * 3 + UP * (1 - i)
            beam_arrow = Arrow(start_point, P_blob.get_left(), color=GLOW_BLUE, buff=0)
            beam_lbl = MathTex(lab, font_size=20, color=GLOW_BLUE).next_to(beam_arrow, UP)
            
            shadow_shape = Polygon(
                [-0.1, 0.2, 0], [0.1, 0, 0], [-0.1, -0.2, 0], 
                color=ENTROPY_COLOR, fill_opacity=0.8, stroke_width=0
            ).scale(0.8 + i*0.2)
            shadow_shape.move_to(screen[0])

            block = Square(side_length=0.4, fill_color=ENTROPY_COLOR, fill_opacity=0.8, stroke_width=1)
            block.move_to(shelf.get_left() + RIGHT * (0.4 + i*0.6) + UP * 0.2)

            self.play(GrowArrow(beam_arrow), FadeIn(beam_lbl), run_time=0.4)
            self.play(FadeIn(shadow_shape, shift=RIGHT), run_time=0.3)
            self.play(Transform(shadow_shape, block), run_time=0.6)
            self.add(block)
            blocks.add(block)
            beams.add(beam_arrow, beam_lbl)

        # 3. CONCLUSION
        self.speak("High Dimension = High Capacity", Indicate(blocks))

        self.play(
            FadeOut(P_blob), FadeOut(P_label), FadeOut(beams), 
            FadeOut(screen), FadeOut(shelf), FadeOut(shelf_label), FadeOut(blocks)
        )

        chain = MathTex(
            r"\text{SPD} \Rightarrow \text{Capacity} \Rightarrow \text{Width}",
            font_size=32
        )
        chain.set_color_by_gradient(GLOW_BLUE, ENTROPY_COLOR, BOND_COLOR)
        chain.move_to(CONTENT_SHIFT)

        self.speak("The path to separation.", Write(chain))
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)))

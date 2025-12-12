from manim import *
import numpy as np

class EntropicCapacity(Scene):
    def construct(self):
        # --- TITLE SEQUENCE ---
        title = Text("Entropic Capacity: Geometry of Complexity", font_size=40).to_edge(UP)
        subtitle = Text("VP vs VNP in Algebraic Branching Programs", font_size=24, color=GRAY).next_to(title, DOWN)
        self.play(Write(title), FadeIn(subtitle))
        self.wait(1)

        # --- PART 1: THE ABP CHAIN (THE "PIPE") ---
        # We visualize the polynomial as a 3-layer tensor network
        
        # Define layer positions
        layer_1 = LEFT * 4
        layer_2 = LEFT * 0
        layer_3 = RIGHT * 4
        
        # Create nodes (tensors)
        t1 = Square(side_length=1.5, color=BLUE, fill_opacity=0.5).move_to(layer_1)
        t2 = Square(side_length=1.5, color=BLUE, fill_opacity=0.5).move_to(layer_2)
        t3 = Square(side_length=1.5, color=BLUE, fill_opacity=0.5).move_to(layer_3)
        
        t1_label = MathTex("\mathcal{H}_1").move_to(t1.get_center())
        t2_label = MathTex("\mathcal{H}_2").move_to(t2.get_center())
        t3_label = MathTex("\mathcal{H}_3").move_to(t3.get_center())
        
        abp_group = VGroup(t1, t2, t3, t1_label, t2_label, t3_label)
        
        self.play(DrawBorderThenFill(t1), DrawBorderThenFill(t2), DrawBorderThenFill(t3))
        self.play(Write(t1_label), Write(t2_label), Write(t3_label))
        
        # Draw the "Pipes" (Bonds/Edges)
        # We use thick lines to represent the "Width" (Bond Dimension)
        bond_12 = Line(t1.get_right(), t2.get_left(), stroke_width=15, color=TEAL)
        bond_23 = Line(t2.get_right(), t3.get_left(), stroke_width=15, color=TEAL)
        
        self.play(Create(bond_12), Create(bond_23))
        
        caption = Text("Algebraic Branching Program (ABP)", font_size=24).to_edge(DOWN)
        self.play(Write(caption))
        self.wait(1)

        # --- PART 2: THE CUT (MEASURING ENTROPY) ---
        
        # Visualize the "Cut"
        cut_line = DashedLine(UP*2 + LEFT*2, DOWN*2 + LEFT*2, color=RED, stroke_width=5)
        cut_label = Text("Cut 1|23", color=RED, font_size=20).next_to(cut_line, UP)
        
        self.play(Create(cut_line), Write(cut_label))
        
        # Animate the cut moving
        self.play(
            cut_line.animate.shift(RIGHT * 4),
            cut_label.animate.become(Text("Cut 12|3", color=RED, font_size=20).move_to(UP*2.3 + RIGHT*2)),
            run_time=2
        )
        self.wait(1)
        
        # Clean up for the comparison
        self.play(FadeOut(cut_line), FadeOut(cut_label), FadeOut(caption), FadeOut(abp_group), FadeOut(bond_12), FadeOut(bond_23))

        # --- PART 3: THE SHOWDOWN (EASY VS HARD) ---
        
        # Setup Split Screen
        left_title = Text("Easy (IMM)", font_size=30, color=GREEN).move_to(UP * 2.5 + LEFT * 3.5)
        right_title = Text("Hard (Generic)", font_size=30, color=RED).move_to(UP * 2.5 + RIGHT * 3.5)
        self.play(Write(left_title), Write(right_title))
        
        # Helper to create a "network" of singular values
        def create_singular_spectrum(center_point, num_vals, color):
            lines = VGroup()
            dots = VGroup()
            for i in range(num_vals):
                y_off = (i - (num_vals-1)/2) * 0.5
                start = center_point + LEFT * 1 + UP * y_off
                end = center_point + RIGHT * 1 + UP * y_off
                
                # Connection line
                l = Line(start, end, stroke_width=4, color=color)
                lines.add(l)
                
                # Singular value "dots"
                d1 = Dot(start, radius=0.08, color=color)
                d2 = Dot(end, radius=0.08, color=color)
                dots.add(d1, d2)
            return VGroup(lines, dots)

        # LEFT SIDE: IMM (Rank 2)
        imm_spectrum = create_singular_spectrum(LEFT * 3.5, 2, GREEN)
        imm_label = MathTex("r = 2").next_to(imm_spectrum, DOWN)
        imm_cap = MathTex("E_{ABP} \\approx 1").next_to(imm_label, DOWN)
        
        # RIGHT SIDE: Generic (Rank 4 - Full)
        gen_spectrum = create_singular_spectrum(RIGHT * 3.5, 4, RED)
        gen_label = MathTex("r = 4").next_to(gen_spectrum, DOWN)
        gen_cap = MathTex("E_{ABP} \\approx 2").next_to(gen_label, DOWN)

        self.play(Create(imm_spectrum), Create(gen_spectrum))
        self.play(Write(imm_label), Write(gen_label))
        
        # Animate the Calculation
        self.play(
            TransformFromCopy(imm_label, imm_cap),
            TransformFromCopy(gen_label, gen_cap)
        )
        self.wait(2)

        # --- PART 4: THE GAP & CONCLUSION ---
        
        # Show the "Gap" arrow
        gap_arrow = DoubleArrow(imm_cap.get_right(), gen_cap.get_left(), color=YELLOW)
        gap_text = Text("Capacity Gap", font_size=24, color=YELLOW).next_to(gap_arrow, UP)
        
        self.play(Create(gap_arrow), Write(gap_text))
        self.wait(1)
        
        # Final Statement
        conclusion = Tex(r"High Capacity $\implies$ High Complexity", font_size=40).to_edge(DOWN)
        self.play(Write(conclusion))
        self.wait(3)
        
        # Fade Out
        self.play(FadeOut(Group(*self.mobjects)))

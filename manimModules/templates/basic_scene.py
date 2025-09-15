from manim import *

class ConceptScene(Scene):
    def construct(self):
        title = Text("AI-Generated Concept Animation", font_size=48).to_edge(UP)
        self.play(Write(title))

        points = [
            "Definition & Explanation",
            "Key Points",
            "Examples"
        ]

        for i, point in enumerate(points, start=1):
            text = Text(f"{i}. {point}", font_size=36).shift(DOWN * i)
            self.play(FadeIn(text, shift=UP))
            self.wait(1)
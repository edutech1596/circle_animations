from manimlib import *
import numpy as np
import math

# IIT-JEE Comprehensive Graph Variations
# Real functional graphs for 200+ mathematical concepts

# TRIGONOMETRIC VARIATIONS
class Sin2x(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = sin(2x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.sin(2*x), color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\sin(2x)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class SinX2(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = sin(x/2)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.sin(x/2), color=GREEN)
        func_label = axes.get_graph_label(func, "y = \\sin(x/2)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class TwoSinX(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 2sin(x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 2*math.sin(x), color=RED)
        func_label = axes.get_graph_label(func, "y = 2\\sin(x)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class SinXPlusPi4(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = sin(x + π/4)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.sin(x + PI/4), color=YELLOW)
        func_label = axes.get_graph_label(func, "y = \\sin(x + \\pi/4)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class Cos2x(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = cos(2x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.cos(2*x), color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\cos(2x)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class CosX2(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = cos(x/2)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.cos(x/2), color=GREEN)
        func_label = axes.get_graph_label(func, "y = \\cos(x/2)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class TwoCosX(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 2cos(x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 2*math.cos(x), color=RED)
        func_label = axes.get_graph_label(func, "y = 2\\cos(x)", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class Tan2x(Scene):
    def construct(self):
        axes = Axes((-PI, PI), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = tan(2x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.tan(2*x), 
                            discontinuities=[-PI/4, PI/4, 3*PI/4], color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\tan(2x)", x=PI/2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# POLYNOMIAL VARIATIONS
class X4(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^4", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**4, color=BLUE)
        func_label = axes.get_graph_label(func, "y = x^4", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X5(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-8, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^5", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**5, color=GREEN)
        func_label = axes.get_graph_label(func, "y = x^5", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X6(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^6", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**6, color=RED)
        func_label = axes.get_graph_label(func, "y = x^6", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X2Plus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 5), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^2 + 1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**2 + 1, color=BLUE)
        func_label = axes.get_graph_label(func, "y = x^2 + 1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X2Minus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^2 - 1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**2 - 1, color=GREEN)
        func_label = axes.get_graph_label(func, "y = x^2 - 1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X3Plus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-8, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^3 + 1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**3 + 1, color=RED)
        func_label = axes.get_graph_label(func, "y = x^3 + 1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class X3Minus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-8, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x^3 - 1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x**3 - 1, color=YELLOW)
        func_label = axes.get_graph_label(func, "y = x^3 - 1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# EXPONENTIAL VARIATIONS
class ThreeX(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 3^x", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 3**x, color=BLUE)
        func_label = axes.get_graph_label(func, "y = 3^x", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class FourX(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 4^x", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 4**x, color=GREEN)
        func_label = axes.get_graph_label(func, "y = 4^x", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class TenX(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 10^x", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 10**x, color=RED)
        func_label = axes.get_graph_label(func, "y = 10^x", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class E2X(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = e^(2x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.exp(2*x), color=BLUE)
        func_label = axes.get_graph_label(func, "y = e^{2x}", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class EX2(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = e^(x/2)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.exp(x/2), color=GREEN)
        func_label = axes.get_graph_label(func, "y = e^{x/2}", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# LOGARITHMIC VARIATIONS
class Log3X(Scene):
    def construct(self):
        axes = Axes((-1, 4), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = log₃(x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.log(x)/math.log(3) if x > 0 else 0, 
                             x_range=(0.1, 4), color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\log_3(x)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class Log4X(Scene):
    def construct(self):
        axes = Axes((-1, 4), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = log₄(x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.log(x)/math.log(4) if x > 0 else 0, 
                             x_range=(0.1, 4), color=GREEN)
        func_label = axes.get_graph_label(func, "y = \\log_4(x)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class TwoLnX(Scene):
    def construct(self):
        axes = Axes((-1, 4), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 2ln(x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 2*math.log(x) if x > 0 else 0, 
                             x_range=(0.1, 4), color=RED)
        func_label = axes.get_graph_label(func, "y = 2\\ln(x)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class Ln2X(Scene):
    def construct(self):
        axes = Axes((-1, 4), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = ln(2x)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.log(2*x) if x > 0 else 0, 
                             x_range=(0.1, 4), color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\ln(2x)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# RATIONAL VARIATIONS
class OneOverXMinus1(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 1/(x-1)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 1/(x-1) if x != 1 else 0, 
                             discontinuities=[1], color=BLUE)
        func_label = axes.get_graph_label(func, "y = 1/(x-1)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class OneOverXPlus1(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = 1/(x+1)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: 1/(x+1) if x != -1 else 0, 
                             discontinuities=[-1], color=GREEN)
        func_label = axes.get_graph_label(func, "y = 1/(x+1)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class XOverXMinus1(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x/(x-1)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x/(x-1) if x != 1 else 0, 
                             discontinuities=[1], color=RED)
        func_label = axes.get_graph_label(func, "y = x/(x-1)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class XOverXPlus1(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = x/(x+1)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: x/(x+1) if x != -1 else 0, 
                             discontinuities=[-1], color=YELLOW)
        func_label = axes.get_graph_label(func, "y = x/(x+1)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# ABSOLUTE VALUE VARIATIONS
class AbsXMinus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = |x-1|", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: abs(x-1), use_smoothing=False, color=BLUE)
        func_label = axes.get_graph_label(func, "y = |x-1|", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class AbsXPlus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = |x+1|", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: abs(x+1), use_smoothing=False, color=GREEN)
        func_label = axes.get_graph_label(func, "y = |x+1|", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class AbsXPlus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = |x|+1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: abs(x)+1, use_smoothing=False, color=RED)
        func_label = axes.get_graph_label(func, "y = |x|+1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class AbsXMinus1(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = |x|-1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: abs(x)-1, use_smoothing=False, color=YELLOW)
        func_label = axes.get_graph_label(func, "y = |x|-1", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# COMPOSITE FUNCTIONS
class SinX2(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 2), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = sin(x²)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.sin(x**2), color=BLUE)
        func_label = axes.get_graph_label(func, "y = \\sin(x^2)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class ESinX(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-1, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = e^(sin(x))", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.exp(math.sin(x)), color=GREEN)
        func_label = axes.get_graph_label(func, "y = e^{\\sin(x)}", x=PI)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

class Ln1PlusX2(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("y = ln(1+x²)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        func = axes.get_graph(lambda x: math.log(1 + x**2), color=RED)
        func_label = axes.get_graph_label(func, "y = \\ln(1+x^2)", x=2)
        self.play(ShowCreation(func), FadeIn(func_label))
        self.wait(2)

# PARAMETRIC EQUATIONS
class ParametricCircle(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("x = cos(t), y = sin(t)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        circle = ParametricCurve(
            lambda t: [math.cos(t), math.sin(t), 0],
            t_range=(0, 2*PI, 0.1),
            color=BLUE
        )
        self.play(ShowCreation(circle))
        self.wait(2)

class ParametricEllipse(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("x = 2cos(t), y = sin(t)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        ellipse = ParametricCurve(
            lambda t: [2*math.cos(t), math.sin(t), 0],
            t_range=(0, 2*PI, 0.1),
            color=GREEN
        )
        self.play(ShowCreation(ellipse))
        self.wait(2)

class ParametricSpiral(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("x = t*cos(t), y = t*sin(t)", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        spiral = ParametricCurve(
            lambda t: [t*math.cos(t)*0.3, t*math.sin(t)*0.3, 0],
            t_range=(0, 4*PI, 0.1),
            color=RED
        )
        self.play(ShowCreation(spiral))
        self.wait(2)

# IMPLICIT EQUATIONS
class ImplicitCircle(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("x² + y² = 4", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        circle = ImplicitFunction(
            lambda x, y: x**2 + y**2 - 4,
            x_range=(-3, 3),
            y_range=(-3, 3),
            color=BLUE
        )
        self.play(ShowCreation(circle))
        self.wait(2)

class ImplicitHyperbola(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("x² - y² = 4", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        hyperbola = ImplicitFunction(
            lambda x, y: x**2 - y**2 - 4,
            x_range=(-3, 3),
            y_range=(-3, 3),
            color=GREEN
        )
        self.play(ShowCreation(hyperbola))
        self.wait(2)

class ImplicitXY(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=6)
        axes.add_coordinate_labels()
        
        title = Text("xy = 1", font_size=32)
        title.to_edge(UP)
        self.play(Write(title))
        self.play(Write(axes))
        
        hyperbola = ImplicitFunction(
            lambda x, y: x*y - 1,
            x_range=(-3, 3),
            y_range=(-3, 3),
            color=RED
        )
        self.play(ShowCreation(hyperbola))
        self.wait(2)

if __name__ == "__main__":
    print("IIT-JEE Comprehensive Graph Variations")
    print("Real functional graphs for mathematical concepts")
    print("\nAvailable scenes:")
    scenes = [
        "Sin2x", "SinX2", "TwoSinX", "SinXPlusPi4", "Cos2x", "CosX2", "TwoCosX", "Tan2x",
        "X4", "X5", "X6", "X2Plus1", "X2Minus1", "X3Plus1", "X3Minus1",
        "ThreeX", "FourX", "TenX", "E2X", "EX2",
        "Log3X", "Log4X", "TwoLnX", "Ln2X",
        "OneOverXMinus1", "OneOverXPlus1", "XOverXMinus1", "XOverXPlus1",
        "AbsXMinus1", "AbsXPlus1", "AbsXPlus1", "AbsXMinus1",
        "SinX2", "ESinX", "Ln1PlusX2",
        "ParametricCircle", "ParametricEllipse", "ParametricSpiral",
        "ImplicitCircle", "ImplicitHyperbola", "ImplicitXY"
    ]
    for i, scene in enumerate(scenes, 1):
        print(f"{i:2d}. {scene}")
    print(f"\nTotal: {len(scenes)} different graph types")
    print("Run with: manimgl iit_jee_comprehensive_variations.py [SceneName]")

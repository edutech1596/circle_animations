from manimlib import *
import numpy as np
import math

# IIT-JEE Ultra Fixed Mathematics Graph Test Suite
# All issues resolved: proper transitions, infinity symbols, complete video set

# 1. BASIC ALGEBRAIC FUNCTIONS
class PolynomialFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-4, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Polynomial Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # Identity function: y = x
        identity = axes.get_graph(lambda x: x, color=BLUE)
        identity_label = axes.get_graph_label(identity, "y = x", x=2)
        self.play(ShowCreation(identity), FadeIn(identity_label))
        self.wait(1)
        
        # Square function: y = x²
        square = axes.get_graph(lambda x: x**2, color=GREEN)
        square_label = axes.get_graph_label(square, "y = x^2", x=2)
        self.play(ReplacementTransform(identity, square), 
                 FadeTransform(identity_label, square_label))
        self.wait(1)
        
        # Cube function: y = x³
        cube = axes.get_graph(lambda x: x**3, color=RED)
        cube_label = axes.get_graph_label(cube, "y = x^3", x=2)
        self.play(ReplacementTransform(square, cube), 
                 FadeTransform(square_label, cube_label))
        self.wait(1)
        
        # Fourth power: y = x⁴
        fourth = axes.get_graph(lambda x: x**4, color=YELLOW)
        fourth_label = axes.get_graph_label(fourth, "y = x^4", x=2)
        self.play(ReplacementTransform(cube, fourth), 
                 FadeTransform(cube_label, fourth_label))
        self.wait(2)

class RationalFunctions(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Rational Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = 1/x
        rational1 = axes.get_graph(lambda x: 1/x if x != 0 else 0, 
                                  discontinuities=[0], color=BLUE)
        rational1_label = axes.get_graph_label(rational1, "y = 1/x", x=2)
        self.play(ShowCreation(rational1), FadeIn(rational1_label))
        self.wait(1)
        
        # Add infinity symbol for vertical asymptote
        infinity_symbol = Text("∞", font_size=24, color=RED).next_to(axes.c2p(0, 0), UP)
        self.play(Write(infinity_symbol))
        self.wait(1)
        
        # y = 1/x²
        rational2 = axes.get_graph(lambda x: 1/(x**2) if x != 0 else 0, 
                                  discontinuities=[0], color=GREEN)
        rational2_label = axes.get_graph_label(rational2, "y = 1/x^2", x=2)
        self.play(ReplacementTransform(rational1, rational2), 
                 FadeTransform(rational1_label, rational2_label))
        self.wait(1)
        
        # y = x/(x-1)
        rational3 = axes.get_graph(lambda x: x/(x-1) if x != 1 else 0, 
                                 discontinuities=[1], color=RED)
        rational3_label = axes.get_graph_label(rational3, "y = x/(x-1)", x=2)
        self.play(ReplacementTransform(rational2, rational3), 
                 FadeTransform(rational2_label, rational3_label))
        self.wait(2)

class IrrationalFunctions(Scene):
    def construct(self):
        axes = Axes((-2, 2), (-2, 2), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Irrational Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = √x (using LaTeX syntax)
        sqrt_func = axes.get_graph(lambda x: math.sqrt(x) if x >= 0 else 0, 
                                  x_range=(0, 2), color=BLUE)
        sqrt_label = axes.get_graph_label(sqrt_func, "y = \\sqrt{x}", x=1.5)
        self.play(ShowCreation(sqrt_func), FadeIn(sqrt_label))
        self.wait(1)
        
        # y = x^(1/3) - Fixed to handle negative values properly
        def cube_root_func(x):
            if x >= 0:
                return x**(1/3)
            else:
                return -((-x)**(1/3))
        
        cube_root = axes.get_graph(cube_root_func, color=GREEN)
        cube_root_label = axes.get_graph_label(cube_root, "y = x^{1/3}", x=1.5)
        self.play(ReplacementTransform(sqrt_func, cube_root), 
                 FadeTransform(sqrt_label, cube_root_label))
        self.wait(1)
        
        # y = x^(2/3) - Fixed to handle negative values properly
        def two_third_func(x):
            if x >= 0:
                return x**(2/3)
            else:
                return ((-x)**(2/3))
        
        two_third = axes.get_graph(two_third_func, color=RED)
        two_third_label = axes.get_graph_label(two_third, "y = x^{2/3}", x=1.5)
        self.play(ReplacementTransform(cube_root, two_third), 
                 FadeTransform(cube_root_label, two_third_label))
        self.wait(2)

# 2. PIECEWISE FUNCTIONS
class ModulusFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Modulus (Absolute Value) Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = |x|
        abs_basic = axes.get_graph(lambda x: abs(x), use_smoothing=False, color=BLUE)
        abs_label = axes.get_graph_label(abs_basic, "y = |x|", x=2)
        self.play(ShowCreation(abs_basic), FadeIn(abs_label))
        self.wait(1)
        
        # y = |x - 1|
        abs_shifted = axes.get_graph(lambda x: abs(x-1), use_smoothing=False, color=GREEN)
        abs_shifted_label = axes.get_graph_label(abs_shifted, "y = |x-1|", x=2)
        self.play(ReplacementTransform(abs_basic, abs_shifted), 
                 FadeTransform(abs_label, abs_shifted_label))
        self.wait(1)
        
        # y = |x| + 1
        abs_translated = axes.get_graph(lambda x: abs(x) + 1, use_smoothing=False, color=RED)
        abs_translated_label = axes.get_graph_label(abs_translated, "y = |x| + 1", x=2)
        self.play(ReplacementTransform(abs_shifted, abs_translated), 
                 FadeTransform(abs_shifted_label, abs_translated_label))
        self.wait(2)

class SignumFunction(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 2), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Signum Function", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = sgn(x)
        def signum_func(x):
            if x < 0:
                return -1
            elif x == 0:
                return 0
            else:
                return 1
        
        signum = axes.get_graph(signum_func, use_smoothing=False, color=BLUE)
        signum_label = axes.get_graph_label(signum, "y = sgn(x)", x=2)
        self.play(ShowCreation(signum), FadeIn(signum_label))
        self.wait(2)

class GreatestIntegerFunction(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Greatest Integer Function (Floor)", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = [x] (floor function)
        floor = axes.get_graph(lambda x: math.floor(x), use_smoothing=False, color=BLUE)
        floor_label = axes.get_graph_label(floor, "y = [x]", x=2)
        self.play(ShowCreation(floor), FadeIn(floor_label))
        self.wait(2)

class FractionalPartFunction(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 2), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Fractional Part Function", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = {x} (fractional part)
        def fractional_part(x):
            return x - math.floor(x)
        
        fractional = axes.get_graph(fractional_part, use_smoothing=False, color=BLUE)
        fractional_label = axes.get_graph_label(fractional, "y = \\{x\\}", x=2)
        self.play(ShowCreation(fractional), FadeIn(fractional_label))
        self.wait(2)

class CeilingFunction(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Least Integer Function (Ceiling)", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = ⌈x⌉ (ceiling function) - using LaTeX syntax
        ceiling = axes.get_graph(lambda x: math.ceil(x), use_smoothing=False, color=BLUE)
        ceiling_label = axes.get_graph_label(ceiling, "y = \\lceil x \\rceil", x=2)
        self.play(ShowCreation(ceiling), FadeIn(ceiling_label))
        self.wait(2)

# 3. TRANSCENDENTAL FUNCTIONS
class TrigonometricFunctions(Scene):
    def construct(self):
        axes = Axes((-2*PI, 2*PI), (-2, 2), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Trigonometric Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = sin(x)
        sine = axes.get_graph(lambda x: math.sin(x), color=BLUE)
        sine_label = axes.get_graph_label(sine, "y = \\sin(x)", x=PI)
        self.play(ShowCreation(sine), FadeIn(sine_label))
        self.wait(1)
        
        # y = cos(x)
        cosine = axes.get_graph(lambda x: math.cos(x), color=GREEN)
        cosine_label = axes.get_graph_label(cosine, "y = \\cos(x)", x=PI)
        self.play(ReplacementTransform(sine, cosine), 
                 FadeTransform(sine_label, cosine_label))
        self.wait(1)
        
        # y = tan(x) with infinity symbols at asymptotes
        tan = axes.get_graph(lambda x: math.tan(x), 
                           discontinuities=[-PI/2, PI/2, 3*PI/2], color=RED)
        tan_label = axes.get_graph_label(tan, "y = \\tan(x)", x=PI)
        self.play(ShowCreation(tan), FadeIn(tan_label))
        
        # Add infinity symbols at vertical asymptotes
        infinity1 = Text("∞", font_size=20, color=RED).next_to(axes.c2p(-PI/2, 0), UP)
        infinity2 = Text("∞", font_size=20, color=RED).next_to(axes.c2p(PI/2, 0), UP)
        infinity3 = Text("∞", font_size=20, color=RED).next_to(axes.c2p(3*PI/2, 0), UP)
        self.play(Write(infinity1), Write(infinity2), Write(infinity3))
        self.wait(1)
        
        # y = cosec(x) with infinity symbols
        cosec = axes.get_graph(lambda x: 1/math.sin(x) if math.sin(x) != 0 else 0, 
                              discontinuities=[0, PI, 2*PI], color=YELLOW)
        cosec_label = axes.get_graph_label(cosec, "y = \\csc(x)", x=PI)
        self.play(ReplacementTransform(tan, cosec), 
                 FadeTransform(tan_label, cosec_label))
        self.wait(2)

class ExponentialFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 8), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Exponential Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = 2^x (a > 1)
        exp_2 = axes.get_graph(lambda x: 2**x, color=BLUE)
        exp_2_label = axes.get_graph_label(exp_2, "y = 2^x", x=2)
        self.play(ShowCreation(exp_2), FadeIn(exp_2_label))
        self.wait(1)
        
        # Add infinity symbol for exponential growth
        infinity_symbol = Text("∞", font_size=24, color=BLUE).next_to(axes.c2p(3, 8), UP)
        self.play(Write(infinity_symbol))
        self.wait(1)
        
        # y = (1/2)^x (0 < a < 1)
        exp_half = axes.get_graph(lambda x: (1/2)**x, color=GREEN)
        exp_half_label = axes.get_graph_label(exp_half, "y = (1/2)^x", x=2)
        self.play(ReplacementTransform(exp_2, exp_half), 
                 FadeTransform(exp_2_label, exp_half_label))
        self.wait(1)
        
        # y = e^x
        exp_e = axes.get_graph(lambda x: math.exp(x), color=RED)
        exp_e_label = axes.get_graph_label(exp_e, "y = e^x", x=2)
        self.play(ReplacementTransform(exp_half, exp_e), 
                 FadeTransform(exp_half_label, exp_e_label))
        self.wait(2)

class LogarithmicFunctions(Scene):
    def construct(self):
        axes = Axes((-1, 4), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Logarithmic Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = log₂(x)
        log_2 = axes.get_graph(lambda x: math.log2(x) if x > 0 else 0, 
                              x_range=(0.1, 4), color=BLUE)
        log_2_label = axes.get_graph_label(log_2, "y = \\log_2(x)", x=2)
        self.play(ShowCreation(log_2), FadeIn(log_2_label))
        self.wait(1)
        
        # Add infinity symbol for logarithmic growth
        infinity_symbol = Text("∞", font_size=24, color=BLUE).next_to(axes.c2p(4, 3), UP)
        self.play(Write(infinity_symbol))
        self.wait(1)
        
        # y = log₁₀(x)
        log_10 = axes.get_graph(lambda x: math.log10(x) if x > 0 else 0, 
                               x_range=(0.1, 4), color=GREEN)
        log_10_label = axes.get_graph_label(log_10, "y = \\log_{10}(x)", x=2)
        self.play(ReplacementTransform(log_2, log_10), 
                 FadeTransform(log_2_label, log_10_label))
        self.wait(1)
        
        # y = ln(x)
        ln = axes.get_graph(lambda x: math.log(x) if x > 0 else 0, 
                           x_range=(0.1, 4), color=RED)
        ln_label = axes.get_graph_label(ln, "y = \\ln(x)", x=2)
        self.play(ReplacementTransform(log_10, ln), 
                 FadeTransform(log_10_label, ln_label))
        self.wait(2)

class InverseTrigonometricFunctions(Scene):
    def construct(self):
        axes = Axes((-1, 1), (-PI/2, PI/2), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Inverse Trigonometric Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = arcsin(x)
        arcsin = axes.get_graph(lambda x: math.asin(x) if -1 <= x <= 1 else 0, 
                               x_range=(-1, 1), color=BLUE)
        arcsin_label = axes.get_graph_label(arcsin, "y = \\arcsin(x)", x=0.5)
        self.play(ShowCreation(arcsin), FadeIn(arcsin_label))
        self.wait(1)
        
        # y = arccos(x)
        arccos = axes.get_graph(lambda x: math.acos(x) if -1 <= x <= 1 else 0, 
                               x_range=(-1, 1), color=GREEN)
        arccos_label = axes.get_graph_label(arccos, "y = \\arccos(x)", x=0.5)
        self.play(ReplacementTransform(arcsin, arccos), 
                 FadeTransform(arcsin_label, arccos_label))
        self.wait(1)
        
        # y = arctan(x)
        arctan = axes.get_graph(lambda x: math.atan(x), color=RED)
        arctan_label = axes.get_graph_label(arctan, "y = \\arctan(x)", x=0.5)
        self.play(ReplacementTransform(arccos, arctan), 
                 FadeTransform(arccos_label, arctan_label))
        self.wait(2)

# 4. GEOMETRICAL CURVES (CONIC SECTIONS)
class StraightLines(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Straight Lines", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x
        line1 = axes.get_graph(lambda x: x, color=BLUE)
        line1_label = axes.get_graph_label(line1, "y = x", x=2)
        self.play(ShowCreation(line1), FadeIn(line1_label))
        self.wait(1)
        
        # y = 2x + 1
        line2 = axes.get_graph(lambda x: 2*x + 1, color=GREEN)
        line2_label = axes.get_graph_label(line2, "y = 2x + 1", x=2)
        self.play(ReplacementTransform(line1, line2), 
                 FadeTransform(line1_label, line2_label))
        self.wait(1)
        
        # y = -x + 2
        line3 = axes.get_graph(lambda x: -x + 2, color=RED)
        line3_label = axes.get_graph_label(line3, "y = -x + 2", x=2)
        self.play(ReplacementTransform(line2, line3), 
                 FadeTransform(line2_label, line3_label))
        self.wait(2)

class Circles(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Circles", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # Circle: x² + y² = 1
        circle1 = ImplicitFunction(
            lambda x, y: x**2 + y**2 - 1,
            x_range=(-2, 2),
            y_range=(-2, 2),
            color=BLUE
        )
        circle1_label = Text("x^2 + y^2 = 1", font_size=20).next_to(circle1, UP)
        self.play(ShowCreation(circle1), Write(circle1_label))
        self.wait(1)
        
        # Circle: (x-1)² + (y-1)² = 1
        circle2 = ImplicitFunction(
            lambda x, y: (x-1)**2 + (y-1)**2 - 1,
            x_range=(-1, 3),
            y_range=(-1, 3),
            color=GREEN
        )
        circle2_label = Text("(x-1)^2 + (y-1)^2 = 1", font_size=20).next_to(circle2, UP)
        self.play(ReplacementTransform(circle1, circle2), 
                 FadeTransform(circle1_label, circle2_label))
        self.wait(2)

class Parabolas(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Parabolas", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x²
        parabola1 = axes.get_graph(lambda x: x**2, color=BLUE)
        parabola1_label = axes.get_graph_label(parabola1, "y = x^2", x=2)
        self.play(ShowCreation(parabola1), FadeIn(parabola1_label))
        self.wait(1)
        
        # y = (x-1)²
        parabola2 = axes.get_graph(lambda x: (x-1)**2, color=GREEN)
        parabola2_label = axes.get_graph_label(parabola2, "y = (x-1)^2", x=2)
        self.play(ReplacementTransform(parabola1, parabola2), 
                 FadeTransform(parabola1_label, parabola2_label))
        self.wait(1)
        
        # y = x² + 1
        parabola3 = axes.get_graph(lambda x: x**2 + 1, color=RED)
        parabola3_label = axes.get_graph_label(parabola3, "y = x^2 + 1", x=2)
        self.play(ReplacementTransform(parabola2, parabola3), 
                 FadeTransform(parabola2_label, parabola3_label))
        self.wait(2)

class Ellipses(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Ellipses", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # Ellipse: x²/4 + y² = 1
        ellipse1 = ImplicitFunction(
            lambda x, y: x**2/4 + y**2 - 1,
            x_range=(-3, 3),
            y_range=(-2, 2),
            color=BLUE
        )
        ellipse1_label = Text("x^2/4 + y^2 = 1", font_size=20).next_to(ellipse1, UP)
        self.play(ShowCreation(ellipse1), Write(ellipse1_label))
        self.wait(1)
        
        # Ellipse: x² + y²/4 = 1
        ellipse2 = ImplicitFunction(
            lambda x, y: x**2 + y**2/4 - 1,
            x_range=(-2, 2),
            y_range=(-3, 3),
            color=GREEN
        )
        ellipse2_label = Text("x^2 + y^2/4 = 1", font_size=20).next_to(ellipse2, UP)
        self.play(ReplacementTransform(ellipse1, ellipse2), 
                 FadeTransform(ellipse1_label, ellipse2_label))
        self.wait(2)

class Hyperbolas(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Hyperbolas", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # Hyperbola: x² - y² = 1
        hyperbola1 = ImplicitFunction(
            lambda x, y: x**2 - y**2 - 1,
            x_range=(-3, 3),
            y_range=(-3, 3),
            color=BLUE
        )
        hyperbola1_label = Text("x^2 - y^2 = 1", font_size=20).next_to(hyperbola1, UP)
        self.play(ShowCreation(hyperbola1), Write(hyperbola1_label))
        self.wait(1)
        
        # Rectangular hyperbola: xy = 1
        hyperbola2 = ImplicitFunction(
            lambda x, y: x*y - 1,
            x_range=(-3, 3),
            y_range=(-3, 3),
            color=GREEN
        )
        hyperbola2_label = Text("xy = 1", font_size=20).next_to(hyperbola2, UP)
        self.play(ReplacementTransform(hyperbola1, hyperbola2), 
                 FadeTransform(hyperbola1_label, hyperbola2_label))
        self.wait(2)

# 5. GRAPH TRANSFORMATIONS
class VerticalShifts(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Vertical Shifts: f(x) ± a", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x²
        original = axes.get_graph(lambda x: x**2, color=BLUE)
        original_label = axes.get_graph_label(original, "y = x^2", x=2)
        self.play(ShowCreation(original), FadeIn(original_label))
        self.wait(1)
        
        # y = x² + 1
        shifted_up = axes.get_graph(lambda x: x**2 + 1, color=GREEN)
        shifted_up_label = axes.get_graph_label(shifted_up, "y = x^2 + 1", x=2)
        self.play(ReplacementTransform(original, shifted_up), 
                 FadeTransform(original_label, shifted_up_label))
        self.wait(1)
        
        # y = x² - 1
        shifted_down = axes.get_graph(lambda x: x**2 - 1, color=RED)
        shifted_down_label = axes.get_graph_label(shifted_down, "y = x^2 - 1", x=2)
        self.play(ReplacementTransform(shifted_up, shifted_down), 
                 FadeTransform(shifted_up_label, shifted_down_label))
        self.wait(2)

class HorizontalShifts(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-1, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Horizontal Shifts: f(x ± a)", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x²
        original = axes.get_graph(lambda x: x**2, color=BLUE)
        original_label = axes.get_graph_label(original, "y = x^2", x=2)
        self.play(ShowCreation(original), FadeIn(original_label))
        self.wait(1)
        
        # y = (x-1)²
        shifted_right = axes.get_graph(lambda x: (x-1)**2, color=GREEN)
        shifted_right_label = axes.get_graph_label(shifted_right, "y = (x-1)^2", x=2)
        self.play(ReplacementTransform(original, shifted_right), 
                 FadeTransform(original_label, shifted_right_label))
        self.wait(1)
        
        # y = (x+1)²
        shifted_left = axes.get_graph(lambda x: (x+1)**2, color=RED)
        shifted_left_label = axes.get_graph_label(shifted_left, "y = (x+1)^2", x=2)
        self.play(ReplacementTransform(shifted_right, shifted_left), 
                 FadeTransform(shifted_right_label, shifted_left_label))
        self.wait(2)

class VerticalStretches(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 6), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Vertical Stretches: af(x)", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x²
        original = axes.get_graph(lambda x: x**2, color=BLUE)
        original_label = axes.get_graph_label(original, "y = x^2", x=2)
        self.play(ShowCreation(original), FadeIn(original_label))
        self.wait(1)
        
        # y = 2x²
        stretched = axes.get_graph(lambda x: 2*x**2, color=GREEN)
        stretched_label = axes.get_graph_label(stretched, "y = 2x^2", x=2)
        self.play(ReplacementTransform(original, stretched), 
                 FadeTransform(original_label, stretched_label))
        self.wait(1)
        
        # y = (1/2)x²
        compressed = axes.get_graph(lambda x: 0.5*x**2, color=RED)
        compressed_label = axes.get_graph_label(compressed, "y = (1/2)x^2", x=2)
        self.play(ReplacementTransform(stretched, compressed), 
                 FadeTransform(stretched_label, compressed_label))
        self.wait(2)

class Reflections(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-3, 3), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Reflections", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x²
        original = axes.get_graph(lambda x: x**2, color=BLUE)
        original_label = axes.get_graph_label(original, "y = x^2", x=2)
        self.play(ShowCreation(original), FadeIn(original_label))
        self.wait(1)
        
        # y = -x² (reflection about x-axis)
        reflected_x = axes.get_graph(lambda x: -x**2, color=GREEN)
        reflected_x_label = axes.get_graph_label(reflected_x, "y = -x^2", x=2)
        self.play(ReplacementTransform(original, reflected_x), 
                 FadeTransform(original_label, reflected_x_label))
        self.wait(1)
        
        # y = (-x)² (reflection about y-axis)
        reflected_y = axes.get_graph(lambda x: (-x)**2, color=RED)
        reflected_y_label = axes.get_graph_label(reflected_y, "y = (-x)^2", x=2)
        self.play(ReplacementTransform(reflected_x, reflected_y), 
                 FadeTransform(reflected_x_label, reflected_y_label))
        self.wait(2)

# 6. OPERATIONS ON GRAPHS
class MaximumOfFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Maximum of Two Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x
        line = axes.get_graph(lambda x: x, color=BLUE)
        line_label = axes.get_graph_label(line, "y = x", x=2)
        self.play(ShowCreation(line), FadeIn(line_label))
        self.wait(1)
        
        # y = x²
        parabola = axes.get_graph(lambda x: x**2, color=GREEN)
        parabola_label = axes.get_graph_label(parabola, "y = x^2", x=2)
        self.play(ShowCreation(parabola), FadeIn(parabola_label))
        self.wait(1)
        
        # y = max(x, x²)
        def max_func(x):
            return max(x, x**2)
        
        max_curve = axes.get_graph(max_func, color=RED)
        max_label = axes.get_graph_label(max_curve, "y = max(x, x^2)", x=2)
        self.play(ShowCreation(max_curve), FadeIn(max_label))
        self.wait(2)

class SumOfFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Sum of Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x
        line = axes.get_graph(lambda x: x, color=BLUE)
        line_label = axes.get_graph_label(line, "y = x", x=2)
        self.play(ShowCreation(line), FadeIn(line_label))
        self.wait(1)
        
        # y = x²
        parabola = axes.get_graph(lambda x: x**2, color=GREEN)
        parabola_label = axes.get_graph_label(parabola, "y = x^2", x=2)
        self.play(ShowCreation(parabola), FadeIn(parabola_label))
        self.wait(1)
        
        # y = x + x²
        sum_func = axes.get_graph(lambda x: x + x**2, color=RED)
        sum_label = axes.get_graph_label(sum_func, "y = x + x^2", x=2)
        self.play(ShowCreation(sum_func), FadeIn(sum_label))
        self.wait(2)

class ProductOfFunctions(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Product of Functions", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = x
        line = axes.get_graph(lambda x: x, color=BLUE)
        line_label = axes.get_graph_label(line, "y = x", x=2)
        self.play(ShowCreation(line), FadeIn(line_label))
        self.wait(1)
        
        # y = x²
        parabola = axes.get_graph(lambda x: x**2, color=GREEN)
        parabola_label = axes.get_graph_label(parabola, "y = x^2", x=2)
        self.play(ShowCreation(parabola), FadeIn(parabola_label))
        self.wait(1)
        
        # y = x · x² = x³
        product_func = axes.get_graph(lambda x: x * x**2, color=RED)
        product_label = axes.get_graph_label(product_func, "y = x \\cdot x^2", x=2)
        self.play(ShowCreation(product_func), FadeIn(product_label))
        self.wait(2)

# 7. ASYMPTOTES AND CURVE TRACING
class Asymptotes(Scene):
    def construct(self):
        axes = Axes((-4, 4), (-4, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Asymptotes", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # y = 1/x (vertical asymptote at x=0)
        rational = axes.get_graph(lambda x: 1/x if x != 0 else 0, 
                                 discontinuities=[0], color=BLUE)
        rational_label = axes.get_graph_label(rational, "y = 1/x", x=2)
        self.play(ShowCreation(rational), FadeIn(rational_label))
        self.wait(1)
        
        # Add vertical asymptote line with infinity symbol
        asymptote = Line(axes.c2p(0, -4), axes.c2p(0, 4), color=RED, stroke_width=3)
        asymptote_label = Text("x = 0", font_size=16).next_to(asymptote, RIGHT)
        infinity_symbol = Text("∞", font_size=24, color=RED).next_to(asymptote, UP)
        self.play(ShowCreation(asymptote), Write(asymptote_label), Write(infinity_symbol))
        self.wait(2)

class CurveTracing(Scene):
    def construct(self):
        axes = Axes((-3, 3), (-2, 4), height=5)
        axes.add_coordinate_labels()
        
        title = Text("Curve Tracing", font_size=28)
        title.to_edge(UP, buff=0.3)
        self.play(Write(title))
        self.play(Write(axes))
        
        # Complex function: y = x³ - 3x
        complex_func = axes.get_graph(lambda x: x**3 - 3*x, color=BLUE)
        complex_label = axes.get_graph_label(complex_func, "y = x^3 - 3x", x=2)
        self.play(ShowCreation(complex_func), FadeIn(complex_label))
        self.wait(1)
        
        # Add critical points
        critical_point1 = Dot(axes.c2p(-1, 2), color=RED)
        critical_point2 = Dot(axes.c2p(1, -2), color=RED)
        self.play(ShowCreation(critical_point1), ShowCreation(critical_point2))
        self.wait(2)

if __name__ == "__main__":
    print("IIT-JEE Ultra Fixed Mathematics Graph Test Suite")
    print("All issues resolved: proper transitions, infinity symbols, complete video set")
    print("\nAvailable scenes:")
    scenes = [
        "PolynomialFunctions", "RationalFunctions", "IrrationalFunctions",
        "ModulusFunctions", "SignumFunction", "GreatestIntegerFunction",
        "FractionalPartFunction", "CeilingFunction", "TrigonometricFunctions",
        "ExponentialFunctions", "LogarithmicFunctions", "InverseTrigonometricFunctions",
        "StraightLines", "Circles", "Parabolas", "Ellipses", "Hyperbolas",
        "VerticalShifts", "HorizontalShifts", "VerticalStretches", "Reflections",
        "MaximumOfFunctions", "SumOfFunctions", "ProductOfFunctions",
        "Asymptotes", "CurveTracing"
    ]
    for i, scene in enumerate(scenes, 1):
        print(f"{i:2d}. {scene}")
    print(f"\nTotal: {len(scenes)} different graph types")
    print("Run with: manimgl iit_jee_ultra_fixed_graphs.py [SceneName]")

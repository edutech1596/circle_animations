"""
Professional Circle Theorem Animations for IIT-JEE Students
Proper geometric representations with correct angles and complete line connections
"""

from manimlib import *
import numpy as np

class ProfessionalCircleTheoremBase(Scene):
    """Base class for professional circle theorem animations with proper geometry"""
    
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.camera.background_color = "#1e1e1e"
        
    def create_circle(self, center, radius, color=BLUE):
        """Create a professional circle"""
        return Circle(radius=radius, color=color, stroke_width=4).shift(center)
    
    def create_point_with_label(self, position, label, color=WHITE):
        """Create a point with proper label positioning"""
        dot = Dot(position, color=color, radius=0.12)
        label_text = Text(label, font_size=28, color=WHITE, weight=BOLD)
        # Position label outside the point
        if position[0] > 0:
            label_text.next_to(position, RIGHT, buff=0.3)
        else:
            label_text.next_to(position, LEFT, buff=0.3)
        if position[1] > 0:
            label_text.shift(UP * 0.1)
        else:
            label_text.shift(DOWN * 0.1)
        return VGroup(dot, label_text)
    
    def create_line_segment(self, start, end, color=YELLOW, stroke_width=4):
        """Create a line segment with proper styling"""
        return Line(start, end, color=color, stroke_width=stroke_width)
    
    def create_angle_arc(self, vertex, start_point, end_point, radius=0.6, color=RED):
        """Create a proper angle arc between two lines"""
        # Calculate angle from vertex to start and end points
        start_vec = start_point - vertex
        end_vec = end_point - vertex
        
        start_angle = np.arctan2(start_vec[1], start_vec[0])
        end_angle = np.arctan2(end_vec[1], end_vec[0])
        
        # Ensure we get the smaller angle
        angle_diff = end_angle - start_angle
        if angle_diff > np.pi:
            angle_diff -= 2 * np.pi
        elif angle_diff < -np.pi:
            angle_diff += 2 * np.pi
            
        # Create arc
        arc = Arc(
            start_angle=start_angle,
            angle=angle_diff,
            radius=radius,
            color=color,
            stroke_width=4
        ).shift(vertex)
        
        return arc
    
    def create_right_angle_mark(self, vertex, side1, side2, size=0.4, color=RED):
        """Create a proper right angle mark"""
        # Create a square at the vertex
        square = Square(side_length=size, color=color, fill_opacity=0.8)
        square.move_to(vertex)
        return square
    
    def create_theorem_title(self, title_text):
        """Create a professional theorem title"""
        title = Text(title_text, font_size=36, color=WHITE, weight=BOLD)
        title.to_edge(UP, buff=0.8)
        return title
    
    def create_formula(self, formula_text, position):
        """Create a mathematical formula"""
        formula = Tex(formula_text, font_size=32, color=WHITE)
        formula.move_to(position)
        return formula
    
    def create_explanation(self, explanation_text):
        """Create explanation text"""
        explanation = Text(
            explanation_text,
            font_size=24,
            color="#CCCCCC"
        ).to_edge(DOWN, buff=0.8)
        return explanation

# Theorem 1: Equal Chords ⇔ Equal Central Angles
class ProfessionalEqualChordsTheorem(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create points
        A = 3 * np.array([np.cos(np.radians(-40)), np.sin(np.radians(-40)), 0])
        B = 3 * np.array([np.cos(np.radians(40)), np.sin(np.radians(40)), 0])
        C = 3 * np.array([np.cos(np.radians(140)), np.sin(np.radians(140)), 0])
        D = 3 * np.array([np.cos(np.radians(220)), np.sin(np.radians(220)), 0])
        
        # Create chords
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        chord_CD = self.create_line_segment(C, D, YELLOW, 5)
        
        # Create radii
        radius_OA = self.create_line_segment(ORIGIN, A, GREEN, 4)
        radius_OB = self.create_line_segment(ORIGIN, B, GREEN, 4)
        radius_OC = self.create_line_segment(ORIGIN, C, GREEN, 4)
        radius_OD = self.create_line_segment(ORIGIN, D, GREEN, 4)
        
        # Create proper angle arcs
        arc_AOB = self.create_angle_arc(ORIGIN, A, B, 0.8, RED)
        arc_COD = self.create_angle_arc(ORIGIN, C, D, 0.8, RED)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        point_D = self.create_point_with_label(D, "D")
        point_O = self.create_point_with_label(ORIGIN, "O")
        
        # Create title and formula
        title = self.create_theorem_title("Equal Chords ⇔ Equal Central Angles")
        formula = self.create_formula(r"|AB| = |CD| \Leftrightarrow \angle AOB = \angle COD", [5, 2, 0])
        explanation = self.create_explanation("In the same circle, equal chords subtend equal central angles")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        self.play(ShowCreation(point_O))
        
        # Animate first chord
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(chord_AB))
        self.play(ShowCreation(radius_OA), ShowCreation(radius_OB))
        self.play(ShowCreation(arc_AOB))
        
        # Animate second chord
        self.play(ShowCreation(point_C), ShowCreation(point_D))
        self.play(ShowCreation(chord_CD))
        self.play(ShowCreation(radius_OC), ShowCreation(radius_OD))
        self.play(ShowCreation(arc_COD))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight equality
        self.play(Indicate(chord_AB), Indicate(chord_CD))
        self.play(Indicate(arc_AOB), Indicate(arc_COD))
        
        self.wait(2)

# Theorem 2: Perpendicular from Center Bisects a Chord
class ProfessionalPerpendicularBisectsChord(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create chord points
        A = 3 * np.array([np.cos(np.radians(-35)), np.sin(np.radians(-35)), 0])
        B = 3 * np.array([np.cos(np.radians(35)), np.sin(np.radians(35)), 0])
        midpoint = (A + B) / 2
        
        # Create chord
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        
        # Create perpendicular from center
        perp_start = ORIGIN + 4 * UP
        perp_end = ORIGIN + 4 * DOWN
        perp_line = self.create_line_segment(perp_start, perp_end, GREEN, 4)
        
        # Create right angle mark
        right_angle = self.create_right_angle_mark(midpoint, A, B, 0.5, RED)
        
        # Create measurement lines
        measure_AM = self.create_line_segment(A, midpoint, WHITE, 3)
        measure_MB = self.create_line_segment(midpoint, B, WHITE, 3)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_O = self.create_point_with_label(ORIGIN, "O")
        point_M = self.create_point_with_label(midpoint, "M")
        
        # Create title and formula
        title = self.create_theorem_title("Perpendicular from Center Bisects a Chord")
        formula = self.create_formula(r"|AM| = |MB|", [5, 2, 0])
        explanation = self.create_explanation("The line through the center perpendicular to a chord bisects the chord")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        self.play(ShowCreation(point_O))
        
        # Animate chord
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(chord_AB))
        
        # Animate perpendicular
        self.play(ShowCreation(perp_line))
        self.play(ShowCreation(point_M))
        
        # Show right angle and measurements
        self.play(ShowCreation(right_angle))
        self.play(ShowCreation(measure_AM), ShowCreation(measure_MB))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the bisection
        self.play(Indicate(measure_AM), Indicate(measure_MB))
        
        self.wait(2)

# Theorem 3: Inscribed Angle Theorem
class ProfessionalInscribedAngleTheorem(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create points
        A = 3 * np.array([np.cos(np.radians(-40)), np.sin(np.radians(-40)), 0])
        C = 3 * np.array([np.cos(np.radians(40)), np.sin(np.radians(40)), 0])
        B = 3 * np.array([np.cos(np.radians(120)), np.sin(np.radians(120)), 0])
        
        # Create radii
        radius_OA = self.create_line_segment(ORIGIN, A, GREEN, 4)
        radius_OC = self.create_line_segment(ORIGIN, C, GREEN, 4)
        
        # Create chords
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        chord_BC = self.create_line_segment(B, C, YELLOW, 5)
        
        # Create proper angle arcs
        arc_AOC = self.create_angle_arc(ORIGIN, A, C, 0.8, RED)
        arc_ABC = self.create_angle_arc(B, A, C, 0.6, ORANGE)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        point_O = self.create_point_with_label(ORIGIN, "O")
        
        # Create title and formula
        title = self.create_theorem_title("Inscribed Angle Theorem")
        formula = self.create_formula(r"\angle AOC = 2 \cdot \angle ABC", [5, 2, 0])
        explanation = self.create_explanation("An angle subtended by an arc at the center is twice the angle subtended at the circumference")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        self.play(ShowCreation(point_O))
        
        # Animate points and chords
        self.play(ShowCreation(point_A), ShowCreation(point_B), ShowCreation(point_C))
        self.play(ShowCreation(chord_AB), ShowCreation(chord_BC))
        
        # Animate radii and angles
        self.play(ShowCreation(radius_OA), ShowCreation(radius_OC))
        self.play(ShowCreation(arc_AOC))
        self.play(ShowCreation(arc_ABC))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the relationship
        self.play(Indicate(arc_AOC), Indicate(arc_ABC))
        
        self.wait(2)

# Theorem 4: Angles in the Same Segment are Equal
class ProfessionalAnglesSameSegment(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create points
        A = 3 * np.array([np.cos(np.radians(-30)), np.sin(np.radians(-30)), 0])
        B = 3 * np.array([np.cos(np.radians(30)), np.sin(np.radians(30)), 0])
        C = 3 * np.array([np.cos(np.radians(110)), np.sin(np.radians(110)), 0])
        D = 3 * np.array([np.cos(np.radians(160)), np.sin(np.radians(160)), 0])
        
        # Create chord
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        
        # Create lines for angles
        line_AC = self.create_line_segment(A, C, YELLOW, 4)
        line_BC = self.create_line_segment(B, C, YELLOW, 4)
        line_AD = self.create_line_segment(A, D, YELLOW, 4)
        line_BD = self.create_line_segment(B, D, YELLOW, 4)
        
        # Create proper angle arcs
        arc_ACB = self.create_angle_arc(C, A, B, 0.6, RED)
        arc_ADB = self.create_angle_arc(D, A, B, 0.6, ORANGE)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        point_D = self.create_point_with_label(D, "D")
        
        # Create title and formula
        title = self.create_theorem_title("Angles in the Same Segment are Equal")
        formula = self.create_formula(r"\angle ACB = \angle ADB", [5, 2, 0])
        explanation = self.create_explanation("Angles subtended by the same chord in the same segment are equal")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate chord and points
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(chord_AB))
        
        # Animate first angle
        self.play(ShowCreation(point_C))
        self.play(ShowCreation(line_AC), ShowCreation(line_BC))
        self.play(ShowCreation(arc_ACB))
        
        # Animate second angle
        self.play(ShowCreation(point_D))
        self.play(ShowCreation(line_AD), ShowCreation(line_BD))
        self.play(ShowCreation(arc_ADB))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight equality
        self.play(Indicate(arc_ACB), Indicate(arc_ADB))
        
        self.wait(2)

# Theorem 5: Angle in a Semicircle (Thales)
class ProfessionalThalesTheorem(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create diameter points
        A = 3 * np.array([np.cos(np.radians(0)), np.sin(np.radians(0)), 0])
        B = 3 * np.array([np.cos(np.radians(180)), np.sin(np.radians(180)), 0])
        C = 3 * np.array([np.cos(np.radians(110)), np.sin(np.radians(110)), 0])
        
        # Create diameter
        diameter_AB = self.create_line_segment(A, B, YELLOW, 6)
        
        # Create lines for the angle
        line_AC = self.create_line_segment(A, C, YELLOW, 4)
        line_BC = self.create_line_segment(B, C, YELLOW, 4)
        
        # Create right angle mark
        right_angle = self.create_right_angle_mark(C, A, B, 0.6, RED)
        
        # Create angle arc
        arc_ACB = self.create_angle_arc(C, A, B, 0.7, RED)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        
        # Create title and formula
        title = self.create_theorem_title("Angle in a Semicircle (Thales' Theorem)")
        formula = self.create_formula(r"\angle ACB = 90°", [5, 2, 0])
        explanation = self.create_explanation("An angle subtended by a diameter at the circumference is a right angle")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate diameter
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(diameter_AB))
        
        # Animate point on circumference
        self.play(ShowCreation(point_C))
        self.play(ShowCreation(line_AC), ShowCreation(line_BC))
        
        # Show right angle
        self.play(ShowCreation(arc_ACB))
        self.play(ShowCreation(right_angle))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the right angle
        self.play(Indicate(arc_ACB), Indicate(right_angle))
        
        self.wait(2)

# Theorem 6: Cyclic Quadrilateral - Opposite Angles are Supplementary
class ProfessionalCyclicQuadrilateralOpposite(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create quadrilateral points
        A = 3 * np.array([np.cos(np.radians(20)), np.sin(np.radians(20)), 0])
        B = 3 * np.array([np.cos(np.radians(110)), np.sin(np.radians(110)), 0])
        C = 3 * np.array([np.cos(np.radians(200)), np.sin(np.radians(200)), 0])
        D = 3 * np.array([np.cos(np.radians(290)), np.sin(np.radians(290)), 0])
        
        # Create quadrilateral sides
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        chord_BC = self.create_line_segment(B, C, YELLOW, 5)
        chord_CD = self.create_line_segment(C, D, YELLOW, 5)
        chord_DA = self.create_line_segment(D, A, YELLOW, 5)
        
        # Create angle arcs
        arc_A = self.create_angle_arc(A, D, B, 0.5, RED)
        arc_C = self.create_angle_arc(C, B, D, 0.5, ORANGE)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        point_D = self.create_point_with_label(D, "D")
        
        # Create title and formula
        title = self.create_theorem_title("Cyclic Quadrilateral - Opposite Angles are Supplementary")
        formula = self.create_formula(r"\angle A + \angle C = 180°", [5, 2, 0])
        explanation = self.create_explanation("In a cyclic quadrilateral, opposite angles are supplementary")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate quadrilateral
        self.play(ShowCreation(point_A), ShowCreation(point_B), 
                 ShowCreation(point_C), ShowCreation(point_D))
        self.play(ShowCreation(chord_AB), ShowCreation(chord_BC),
                 ShowCreation(chord_CD), ShowCreation(chord_DA))
        
        # Show angles
        self.play(ShowCreation(arc_A))
        self.play(ShowCreation(arc_C))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the supplementary relationship
        self.play(Indicate(arc_A), Indicate(arc_C))
        
        self.wait(2)

# Theorem 7: Tangent ⟂ Radius
class ProfessionalTangentPerpendicularRadius(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create tangent point
        T = 3 * np.array([np.cos(np.radians(40)), np.sin(np.radians(40)), 0])
        
        # Create radius
        radius_OT = self.create_line_segment(ORIGIN, T, GREEN, 5)
        
        # Create tangent
        tangent_direction = np.array([-np.sin(np.radians(40)), np.cos(np.radians(40)), 0])
        tangent_start = T - 4 * tangent_direction
        tangent_end = T + 4 * tangent_direction
        tangent = self.create_line_segment(tangent_start, tangent_end, ORANGE, 5)
        
        # Create right angle mark
        right_angle = self.create_right_angle_mark(T, ORIGIN, tangent_start, 0.6, RED)
        
        # Create points with labels
        point_T = self.create_point_with_label(T, "T")
        point_O = self.create_point_with_label(ORIGIN, "O")
        
        # Create title and formula
        title = self.create_theorem_title("Tangent ⟂ Radius")
        formula = self.create_formula(r"OT \perp \text{Tangent}", [5, 2, 0])
        explanation = self.create_explanation("The tangent to a circle is perpendicular to the radius at the point of contact")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        self.play(ShowCreation(point_O))
        
        # Animate tangent point and radius
        self.play(ShowCreation(point_T))
        self.play(ShowCreation(radius_OT))
        
        # Animate tangent
        self.play(ShowCreation(tangent))
        
        # Show right angle
        self.play(ShowCreation(right_angle))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the perpendicularity
        self.play(Indicate(radius_OT), Indicate(tangent), Indicate(right_angle))
        
        self.wait(2)

# Theorem 8: Equal Tangents from External Point
class ProfessionalEqualTangentsExternal(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle([-1, 0, 0], 2.5, BLUE)
        
        # Create external point
        P = np.array([4.5, 1.2, 0])
        
        # Create tangent points
        A = np.array([-1 + 2.5 * np.cos(np.radians(20)), 2.5 * np.sin(np.radians(20)), 0])
        B = np.array([-1 + 2.5 * np.cos(np.radians(200)), 2.5 * np.sin(np.radians(200)), 0])
        
        # Create tangent segments
        segment_PA = self.create_line_segment(P, A, ORANGE, 5)
        segment_PB = self.create_line_segment(P, B, ORANGE, 5)
        
        # Create measurement indicators
        measure_PA = self.create_line_segment(P, A, WHITE, 3)
        measure_PB = self.create_line_segment(P, B, WHITE, 3)
        
        # Create points with labels
        point_P = self.create_point_with_label(P, "P")
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        
        # Create title and formula
        title = self.create_theorem_title("Equal Tangents from External Point")
        formula = self.create_formula(r"|PA| = |PB|", [5, -2, 0])
        explanation = self.create_explanation("From an external point, the tangent segments to a circle are equal in length")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate external point
        self.play(ShowCreation(point_P))
        
        # Animate tangent points and segments
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(segment_PA), ShowCreation(segment_PB))
        
        # Show measurements
        self.play(ShowCreation(measure_PA), ShowCreation(measure_PB))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight equality
        self.play(Indicate(measure_PA), Indicate(measure_PB))
        
        self.wait(2)

# Theorem 9: Alternate Segment Theorem
class ProfessionalAlternateSegmentTheorem(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 2.8, BLUE)
        
        # Create points
        A = 2.8 * np.array([np.cos(np.radians(-20)), np.sin(np.radians(-20)), 0])
        B = 2.8 * np.array([np.cos(np.radians(80)), np.sin(np.radians(80)), 0])
        C = 2.8 * np.array([np.cos(np.radians(150)), np.sin(np.radians(150)), 0])
        
        # Create chord
        chord_AB = self.create_line_segment(A, B, YELLOW, 5)
        
        # Create tangent
        tangent_direction = np.array([-np.sin(np.radians(-20)), np.cos(np.radians(-20)), 0])
        tangent_start = A - 4 * tangent_direction
        tangent_end = A + 4 * tangent_direction
        tangent = self.create_line_segment(tangent_start, tangent_end, ORANGE, 5)
        
        # Create lines for angles
        line_AC = self.create_line_segment(A, C, YELLOW, 4)
        line_BC = self.create_line_segment(B, C, YELLOW, 4)
        
        # Create proper angle arcs
        arc_tAB = self.create_angle_arc(A, tangent_start, B, 0.6, RED)
        arc_ACB = self.create_angle_arc(C, A, B, 0.6, ORANGE)
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        
        # Create title and formula
        title = self.create_theorem_title("Alternate Segment Theorem")
        formula = self.create_formula(r"\angle tAB = \angle ACB", [5, 2, 0])
        explanation = self.create_explanation("The angle between a tangent and a chord equals the angle in the opposite arc")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate chord and points
        self.play(ShowCreation(point_A), ShowCreation(point_B))
        self.play(ShowCreation(chord_AB))
        
        # Animate tangent
        self.play(ShowCreation(tangent))
        
        # Animate point C and lines
        self.play(ShowCreation(point_C))
        self.play(ShowCreation(line_AC), ShowCreation(line_BC))
        
        # Show angles
        self.play(ShowCreation(arc_tAB))
        self.play(ShowCreation(arc_ACB))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the equality
        self.play(Indicate(arc_tAB), Indicate(arc_ACB))
        
        self.wait(2)

# Theorem 10: Power of a Point - Intersecting Chords
class ProfessionalPowerOfPointIntersecting(ProfessionalCircleTheoremBase):
    def construct(self):
        # Create circle
        circle = self.create_circle(ORIGIN, 3, BLUE)
        
        # Create points
        A = 3 * np.array([np.cos(np.radians(-35)), np.sin(np.radians(-35)), 0])
        B = 3 * np.array([np.cos(np.radians(145)), np.sin(np.radians(145)), 0])
        C = 3 * np.array([np.cos(np.radians(40)), np.sin(np.radians(40)), 0])
        D = 3 * np.array([np.cos(np.radians(220)), np.sin(np.radians(220)), 0])
        
        # Create intersecting chords
        chord_AC = self.create_line_segment(A, C, YELLOW, 5)
        chord_BD = self.create_line_segment(B, D, YELLOW, 5)
        
        # Create intersection point
        P = np.array([0.2, -0.1, 0])
        point_P = self.create_point_with_label(P, "P")
        
        # Create points with labels
        point_A = self.create_point_with_label(A, "A")
        point_B = self.create_point_with_label(B, "B")
        point_C = self.create_point_with_label(C, "C")
        point_D = self.create_point_with_label(D, "D")
        
        # Create title and formula
        title = self.create_theorem_title("Power of a Point - Intersecting Chords")
        formula = self.create_formula(r"PA \cdot PB = PC \cdot PD", [5, 2, 0])
        explanation = self.create_explanation("If two chords intersect at P, then PA·PB = PC·PD")
        
        # Animation sequence
        self.play(Write(title))
        self.play(ShowCreation(circle))
        
        # Animate points
        self.play(ShowCreation(point_A), ShowCreation(point_B),
                 ShowCreation(point_C), ShowCreation(point_D))
        
        # Animate chords
        self.play(ShowCreation(chord_AC), ShowCreation(chord_BD))
        
        # Show intersection point
        self.play(ShowCreation(point_P))
        
        # Show formula and explanation
        self.play(Write(formula))
        self.play(Write(explanation))
        
        # Highlight the power relationship
        self.play(Indicate(chord_AC), Indicate(chord_BD))
        
        self.wait(2)


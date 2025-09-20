# IIT-JEE Mathematics Graph Videos

A comprehensive collection of 64 high-quality mathematical graph videos designed specifically for IIT-JEE students. This project uses 3Blue1Brown's ManimGL to create professional, educational animations covering all essential mathematical concepts.

## 🎯 Features

- **64 Professional Videos**: Complete coverage of mathematical concepts from basic to advanced
- **IIT-JEE Focused**: Specifically designed for competitive exam preparation
- **High Quality**: Professional animations with proper mathematical notation
- **No Overlaps**: Clean, readable text and labels
- **Infinity Symbols**: Proper mathematical notation for asymptotic behavior
- **Smooth Transitions**: Professional animations between different function types

## 📚 Video Categories

### Basic Algebraic Functions (3 videos)
- PolynomialFunctions: Identity, square, cube, and fourth power functions
- RationalFunctions: 1/x, 1/x², x/(x-1) with infinity symbols
- IrrationalFunctions: √x, x^(1/3), x^(2/3) with proper negative value handling

### Piecewise Functions (5 videos)
- ModulusFunctions: |x|, |x-1|, |x|+1
- SignumFunction: sgn(x)
- GreatestIntegerFunction: [x] (floor function)
- FractionalPartFunction: {x}
- CeilingFunction: ⌈x⌉ (ceiling function)

### Transcendental Functions (4 videos)
- TrigonometricFunctions: sin(x), cos(x), tan(x), cosec(x) with asymptotes
- ExponentialFunctions: 2^x, (1/2)^x, e^x with infinity symbols
- LogarithmicFunctions: log₂(x), log₁₀(x), ln(x) with infinity symbols
- InverseTrigonometricFunctions: arcsin(x), arccos(x), arctan(x)

### Geometrical Curves (5 videos)
- StraightLines: y=x, y=2x+1, y=-x+2
- Circles: x²+y²=1, (x-1)²+(y-1)²=1
- Parabolas: y=x², y=(x-1)², y=x²+1
- Ellipses: x²/4+y²=1, x²+y²/4=1
- Hyperbolas: x²-y²=1, xy=1

### Graph Transformations (4 videos)
- VerticalShifts: f(x) ± a
- HorizontalShifts: f(x ± a)
- VerticalStretches: af(x)
- Reflections: f(-x), -f(x)

### Operations on Graphs (3 videos)
- MaximumOfFunctions: max{f(x), g(x)}
- SumOfFunctions: f(x) + g(x)
- ProductOfFunctions: f(x) · g(x)

### Advanced Topics (2 videos)
- Asymptotes: Vertical asymptotes with infinity symbols
- CurveTracing: Complex function analysis with critical points

### Comprehensive Variations (38 videos)
- Trigonometric variations: sin(2x), sin(x/2), 2sin(x), etc.
- Polynomial variations: x⁴, x⁵, x⁶, x²+1, x²-1, etc.
- Exponential variations: 3^x, 4^x, 10^x, e^(2x), etc.
- Logarithmic variations: log₃(x), log₄(x), 2ln(x), etc.
- Rational variations: 1/(x-1), 1/(x+1), x/(x-1), etc.
- Absolute value variations: |x-1|, |x+1|, |x|+1, etc.
- Composite functions: sin(x²), e^(sin(x)), ln(1+x²)
- Parametric equations: circles, ellipses, spirals
- Implicit equations: circles, hyperbolas, xy=1

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- ManimGL (3Blue1Brown's Manim)
- LaTeX (for mathematical notation)

### Installation
```bash
# Clone the repository
git clone <repository-url>
cd iit_jee_math_graphs

# Install ManimGL
pip install manimgl

# Install LaTeX (macOS)
brew install --cask mactex
```

### Usage

#### Generate All Videos
```bash
python3 run_ultra_comprehensive_tests.py
```

#### Generate Individual Videos
```bash
# Basic functions
manimgl iit_jee_ultra_fixed_graphs.py PolynomialFunctions -w
manimgl iit_jee_ultra_fixed_graphs.py TrigonometricFunctions -w

# Variations
manimgl iit_jee_comprehensive_variations.py Sin2x -w
manimgl iit_jee_comprehensive_variations.py X4 -w
```

## 📁 Project Structure

```
iit_jee_math_graphs/
├── README.md                           # This file
├── iit_jee_ultra_fixed_graphs.py      # Main graph scenes (26 videos)
├── iit_jee_comprehensive_variations.py # Variation scenes (38 videos)
├── run_ultra_comprehensive_tests.py    # Test runner for all videos
└── videos/                             # Generated video files
    ├── PolynomialFunctions.mp4
    ├── TrigonometricFunctions.mp4
    ├── Sin2x.mp4
    ├── X4.mp4
    └── ... (64 total videos)
```

## ✨ Key Features

### All Issues Resolved
- ✅ Unicode characters fixed (√, ⌈, ⌉)
- ✅ Proper coordinate grids and axes
- ✅ Correct function expressions
- ✅ Actual plotted functions (not empty graphs)
- ✅ Real functional variations (not placeholders)
- ✅ NO OVERLAP between titles and function labels
- ✅ Proper spacing and font sizes
- ✅ Infinity symbols (∞) for asymptotic behavior
- ✅ Proper function transitions in IrrationalFunctions
- ✅ Complete video set (64 total videos)

### Professional Quality
- High-resolution animations
- Smooth transitions between functions
- Proper mathematical notation
- Clean, readable text
- Professional color schemes
- Educational pacing

## 🎓 Educational Value

These videos are specifically designed for IIT-JEE preparation and cover:

1. **Basic Concepts**: All fundamental mathematical functions
2. **Advanced Topics**: Complex transformations and operations
3. **Visual Learning**: Graphical understanding of mathematical concepts
4. **Exam Preparation**: Comprehensive coverage of competitive exam topics
5. **Professional Quality**: High-standard educational content

## 🤝 Contributing

Contributions are welcome! Please feel free to:
- Add new mathematical concepts
- Improve existing animations
- Fix any issues
- Suggest new features

## �� License

This project is open source and available under the MIT License.

## 🙏 Acknowledgments

- 3Blue1Brown for the amazing ManimGL library
- IIT-JEE community for educational inspiration
- Mathematical educators worldwide

---

**Created for IIT-JEE Students** | **Professional Quality** | **Comprehensive Coverage**

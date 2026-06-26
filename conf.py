project = 'vncrypt-net'
copyright = '2025-2026, Lê Quốc Dũng'
author = 'Lê Quốc Dũng'
version = "1.3"

extensions = [
    'sphinx_togglebutton', 
    'sphinx_design', 
    # 'sphinx_book_theme', 
    'sphinx_proof', 
    'sphinxcontrib.bibtex',
    'sphinx.ext.graphviz'
]

disqus_shortname = "math-book"

language = "vi"

proof_minimal_theme = True

bibtex_bibfiles = [
    "myrefs.bib", 
    "crypto.bib"
]

templates_path = ['_templates']

html_logo = "rhine_lab.jpg"
html_title = "vncrypt-net"
html_theme = 'furo'
html_static_path = ['_static']
html_css_files = ['mystyles.css']

only_build_toc_files = True

graphviz_output_format = "svg"

mathjax3_config = {                  
    "tex": {                        
        "macros": {                     
            "bm": ['{\\boldsymbol{#1}}', 1],
            "wt": r'\operatorname{wt}',
            "tr": r'\operatorname{tr}',
            "rank": r'\operatorname{rank}',
            "lcm": r"\mathrm{lcm}",
            "GL": r"\mathrm{GL}",
            "lex": r"\text{lex}",
            "grlex": r"\text{grlex}",
            "grevlex": r"\text{grevlex}",
            "CC": r"\mathbb{C}",
            "RR": r"\mathbb{R}",
            "QQ": r"\mathbb{Q}",
            "ZZ": r"\mathbb{Z}",
            "NN": r"\mathbb{N}",
            "FF": r"\mathbb{F}",
            "KK": r"\mathbb{K}"
            }                       
        },
    "chtml": {
        "mtextInheritFont": "true"
    }
}

numfig_format = {
    "figure": 'Hình %s',
    "table": 'Bảng %s'
}

numfig = True
pygments_style = "default"

latex_engine = 'lualatex'
latex_elements = {
    'passoptionstopackages': r'''
\PassOptionsToPackage{svgnames}{xcolor}
''',
    'fontpkg': r'''
\setmainfont{CMU Serif}
\setsansfont{CMU Sans Serif}
''',
    'preamble': r'''
\usepackage[titles]{tocloft}
\usepackage{amsmath, amsfonts, amssymb}
\usepackage{bm}
\usepackage{cancel}
\usepackage{float}
\cftsetpnumwidth {1.25cm}\cftsetrmarg{1.5cm}
\setlength{\cftchapnumwidth}{0.75cm}
\setlength{\cftsecindent}{\cftchapnumwidth}
\setlength{\cftsecnumwidth}{1.25cm}
\DeclareMathOperator{\rank}{rank}
\DeclareMathOperator{\tr}{tr}
''',
    'sphinxsetup': 'TitleColor=DarkGoldenrod',
    'fncychap': r'\usepackage[Bjornstrup]{fncychap}',
    'makeindex': '',
    'printindex': '',
    'figure_align': r'H',
}

exclude_patterns = [
    '_build', 'Thumbs.db', '.DS_Store', # default
]

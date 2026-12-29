"""Simple public-facing SEACAPT dashboard.

Run with:
    streamlit run dashboard_simple.py
"""

from __future__ import annotations

from pathlib import Path

import streamlit as st

from research_programme import render_research_programme


ROOT = Path(__file__).resolve().parent
LOGO_PATH = ROOT / "assets" / "seacapt_logo.jpg"
SIMPLE_OVERVIEW_PATH = ROOT / "assets" / "simple_overview.png"


def apply_styles() -> None:
    """Apply light styling for a calm public-facing page."""
    st.markdown(
        """
        <style>
        :root {
            --seacapt-green: #0d6657;
            --seacapt-blue: #14324a;
            --seacapt-soft: #f3f8f7;
            --seacapt-page: #f7fbfa;
            --seacapt-line: #d9e5e2;
            --seacapt-muted: #4f6670;
            --seacapt-text: #203036;
            --seacapt-card: #ffffff;
            --seacapt-card-soft: #eef7f4;
        }
        .stApp {
            background: var(--seacapt-page);
            color: var(--seacapt-text);
        }
        .block-container {
            max-width: 1060px;
            padding-top: 2rem;
            padding-bottom: 3rem;
            color: var(--seacapt-text);
        }
        .stMarkdown,
        .stMarkdown p,
        .stMarkdown li,
        .stMarkdown span,
        .stText,
        p,
        li {
            color: var(--seacapt-text);
        }
        .stMarkdown h1,
        .stMarkdown h2,
        .stMarkdown h3,
        .stMarkdown h4 {
            color: var(--seacapt-blue);
        }
        [data-testid="stCaptionContainer"],
        [data-testid="stCaptionContainer"] p,
        [data-testid="stCaptionContainer"] div {
            color: var(--seacapt-muted);
            opacity: 1;
        }
        [data-testid="stAlert"],
        [data-testid="stAlert"] [data-testid="stAlertContainer"] {
            background: #edf7f4;
            color: var(--seacapt-text);
            border-color: var(--seacapt-line);
        }
        [data-testid="stAlert"] p,
        [data-testid="stAlert"] div {
            color: var(--seacapt-text);
        }
        [data-testid="stExpander"] details {
            border-color: #9abbb3;
        }
        [data-testid="stExpander"] summary {
            background: #e0f0eb;
            color: #14324a;
            border-radius: 8px;
        }
        [data-testid="stExpander"] summary p,
        [data-testid="stExpander"] summary span {
            color: #14324a;
            font-weight: 650;
        }
        [data-testid="stExpander"] summary:focus-visible {
            outline: 2px solid #0d6657;
            outline-offset: -2px;
        }
        .simple-hero {
            padding: 1.3rem 1.5rem;
            border: 1px solid var(--seacapt-line);
            border-radius: 18px;
            background: linear-gradient(135deg, #f7fbfa 0%, #eef7f4 100%);
            margin-bottom: 1.4rem;
        }
        .simple-hero h1 {
            color: var(--seacapt-blue);
            margin-bottom: 0.35rem;
            line-height: 1.12;
            font-size: 3rem;
            letter-spacing: 0.02em;
        }
        .simple-hero .slogan {
            color: var(--seacapt-green);
            font-size: 1.75rem;
            font-weight: 750;
            line-height: 1.2;
            margin: 0 0 0.35rem 0;
        }
        .simple-hero .tagline {
            color: var(--seacapt-blue);
            font-size: 1.18rem;
            font-weight: 600;
            margin: 0 0 0.85rem 0;
        }
        .simple-hero p {
            color: var(--seacapt-muted);
            font-size: 1.05rem;
            max-width: 850px;
        }
        .note-card {
            border: 1px solid var(--seacapt-line);
            border-radius: 14px;
            padding: 1rem 1.1rem;
            background: var(--seacapt-card);
            color: var(--seacapt-text);
            height: 100%;
            box-shadow: 0 1px 4px rgba(20, 50, 74, 0.06);
        }
        .note-card h3 {
            color: var(--seacapt-blue);
            margin-top: 0;
            font-size: 1.05rem;
        }
        .note-card p {
            color: var(--seacapt-text);
            margin-bottom: 0;
        }
        .flow-step {
            text-align: center;
            border: 1px solid var(--seacapt-line);
            border-radius: 14px;
            padding: 0.8rem 0.55rem;
            background: var(--seacapt-card-soft);
            font-weight: 650;
            color: var(--seacapt-blue);
            min-height: 4.6rem;
            display: flex;
            align-items: center;
            justify-content: center;
        }
        .flow-arrow {
            text-align: center;
            color: var(--seacapt-green);
            font-size: 1.4rem;
            font-weight: 700;
            padding-top: 1.35rem;
        }
        .small-muted {
            color: var(--seacapt-muted);
            font-size: 0.92rem;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_header() -> None:
    """Render the public-facing page header."""
    logo_col, text_col = st.columns([1, 5], vertical_alignment="center")
    with logo_col:
        if LOGO_PATH.exists():
            st.image(str(LOGO_PATH), width=95)
    with text_col:
        st.markdown(
            """
            <div class="simple-hero">
                <h1>SEACAPT</h1>
                <p class="slogan">We do nature, only quicker</p>
                <p class="tagline">Working with the ocean to explore a new route for carbon removal.</p>
                <p class="hero-intro">
                    SEACAPT is an early-stage R&D project. The goal is to test whether a carefully
                    controlled land-based process could help remove CO₂ from seawater and store part
                    of that carbon in solid carbonate minerals.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_simple_flow() -> None:
    """Render a compact non-technical process flow."""
    st.markdown("### The SEACAPT idea in one simple flow")
    labels = [
        "Air CO₂",
        "Ocean",
        "Seawater intake",
        "Controlled reactor",
        "Carbonate minerals",
        "Safe water return",
    ]
    columns = st.columns([1, 0.22, 1, 0.22, 1, 0.22, 1, 0.22, 1, 0.22, 1])
    for index, label in enumerate(labels):
        with columns[index * 2]:
            st.markdown(f'<div class="flow-step">{label}</div>', unsafe_allow_html=True)
        if index < len(labels) - 1:
            with columns[index * 2 + 1]:
                st.markdown('<div class="flow-arrow">→</div>', unsafe_allow_html=True)
    st.caption(
        "This is a simplified explanation. The real validation work must measure the carbon balance, "
        "water chemistry and environmental effects carefully."
    )


def render_process_illustration() -> None:
    """Render the public-safe simple process illustration when available."""
    st.markdown("### A simple visual overview")
    caption = "Conceptual overview of the SEACAPT process."
    if SIMPLE_OVERVIEW_PATH.exists():
        _, image_col, _ = st.columns([1, 8, 1])
        with image_col:
            st.image(
                str(SIMPLE_OVERVIEW_PATH),
                caption=caption,
                width=650,
            )
    else:
        st.info(
            "A simple public process illustration can be shown here once "
            "`assets/simple_overview.png` is available in the repository."
        )
        st.caption(caption)


def render_five_steps() -> None:
    """Explain the process in five plain-language steps."""
    st.markdown("### How the process works in 5 steps")
    steps = [
        (
            "1. Take in seawater",
            "A controlled stream of seawater is brought into a land-based test setup.",
        ),
        (
            "2. Adjust the water chemistry",
            "The pH is deliberately raised and actively maintained during crystallisation. "
            "NaOH is the reference base for the first experiments; biological replacement is "
            "a separate follow-up research question.",
        ),
        (
            "3. Form mineral particles",
            "Inside the reactor, SEACAPT aims to test whether carbonate minerals can form in a "
            "measurable and controlled way. These are solid particles that can contain carbon.",
        ),
        (
            "4. Measure what happened",
            "The water, solids and process inputs must be measured. SEACAPT cannot count any climate "
            "benefit unless the carbon balance is proven.",
        ),
        (
            "5. Return safe water",
            "Before water could go back to the sea, its quality would need to be checked carefully.",
        ),
    ]
    for row_start in range(0, len(steps), 2):
        columns = st.columns(2)
        for column, (title, body) in zip(columns, steps[row_start : row_start + 2]):
            with column:
                st.markdown(
                    f"""
                    <div class="note-card">
                        <h3>{title}</h3>
                        <p>{body}</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


def render_proof_points() -> None:
    """Show what still needs to be proven."""
    st.markdown("### What we still need to prove")
    st.write(
        "SEACAPT is not yet a proven commercial carbon removal process. The next work is about "
        "evidence: what works, what does not, what it costs, and what can be measured reliably."
    )
    columns = st.columns(3)
    proof_points = [
        (
            "Carbon balance",
            "Could the process remove more CO₂ than it causes through energy, materials and operation?",
        ),
        (
            "Water safety",
            "Could treated water be returned without harmful changes to seawater quality or marine conditions?",
        ),
        (
            "Solid minerals",
            "Can carbonate particles be formed, collected and analysed in a controlled way?",
        ),
        (
            "Energy and cost",
            "Can the process be improved enough to become practical beyond lab scale?",
        ),
        (
            "Measurement",
            "Could independent reviewers check the main inputs, outputs and carbon accounting?",
        ),
        (
            "Scale-up",
            "Could a small test grow into a pilot while still staying controlled and measurable?",
        ),
    ]
    for index, (title, body) in enumerate(proof_points):
        with columns[index % 3]:
            st.markdown(
                f"""
                <div class="note-card">
                    <h3>{title}</h3>
                    <p>{body}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )


def render_status_and_support() -> None:
    """Explain current status, next step and partner need."""
    status_col, support_col = st.columns(2)
    with status_col:
        st.markdown("### Current status and next step")
        st.write(
            "SEACAPT is currently in the concept and validation-planning stage. The priority is a "
            "controlled lab setup that can answer basic scientific and engineering questions before "
            "larger tests are considered."
        )
        st.write(
            "First test crystallisation and subsequent air-CO₂ uptake with NaOH. Then test "
            "whether a biological route can replace that base. A modest pilot depends on "
            "reproducible chemistry, balances and environmental assessment."
        )
    with support_col:
        st.markdown("### Why partners and R&D support are needed")
        st.write(
            "This work needs more than a good idea. It needs laboratory testing, marine chemistry "
            "expertise, equipment support, environmental review, measurement design and funding."
        )
        st.write(
            "SEACAPT is looking for potential R&D partners who can help turn an early concept into "
            "testable evidence, without pretending that the hard questions are already solved."
        )


def render_carbonate_equilibrium() -> None:
    """Make the existing interactive carbonate equilibrium visible to all readers."""
    import pandas as pd
    import altair as alt

    st.markdown("### The chemical principle: carbonate equilibrium (Bjerrum diagram)")
    st.write(
        "Increasing pH shifts dissolved inorganic carbon from dissolved CO₂ and bicarbonate "
        "towards carbonate ions, which can react with calcium to form solid CaCO₃."
    )

    pka1 = 5.94
    pka2 = 9.13

    def carbonate_fractions(ph):
        a = 10 ** (ph - pka1)
        b = 10 ** (ph - pka2)
        total = 1 + a + a * b
        return (
            100 / total,
            100 * a / total,
            100 * a * b / total
        )

    ph = st.slider(
        "Explore the effect of pH",
        min_value=6.0,
        max_value=12.0,
        value=8.1,
        step=0.1,
        key="carbonate_equilibrium_ph"
    )

    ph_values = [i / 20 for i in range(281)]

    species = [
        "CO2 + H2CO3",
        "HCO3-",
        "CO3 2-"
    ]

    records = []

    for p in ph_values:
        for name, value in zip(
            species, carbonate_fractions(p)
        ):
            records.append({
                "pH": p,
                "Species": name,
                "Fraction": value
            })

    data = pd.DataFrame(records)

    colours = alt.Scale(
        domain=species,
        range=["#3978c5", "#e49a32", "#bc459e"]
    )

    normal_zone = alt.Chart(
        pd.DataFrame({
            "start": [7.8],
            "end": [8.3]
        })
    ).mark_rect(
        color="#0d6657",
        opacity=0.12
    ).encode(
        x=alt.X(
            "start:Q",
            scale=alt.Scale(domain=[0, 14])
        ),
        x2="end:Q"
    )

    curves = alt.Chart(data).mark_line(
        strokeWidth=3
    ).encode(
        x=alt.X(
            "pH:Q",
            title="pH",
            scale=alt.Scale(domain=[0, 14])
        ),
        y=alt.Y(
            "Fraction:Q",
            title="Fraction of dissolved inorganic carbon (%)",
            scale=alt.Scale(domain=[0, 100])
        ),
        color=alt.Color(
            "Species:N",
            scale=colours,
            legend=alt.Legend(
                orient="bottom",
                title=None
            )
        ),
        tooltip=[
            alt.Tooltip("pH:Q", format=".2f"),
            "Species:N",
            alt.Tooltip("Fraction:Q", format=".2f")
        ]
    )

    selected = alt.Chart(
        pd.DataFrame({"pH": [ph]})
    ).mark_rule(
        color="#203036",
        strokeDash=[5, 4],
        strokeWidth=2
    ).encode(x="pH:Q")

    points = alt.Chart(
        pd.DataFrame({
            "pH": [ph] * 3,
            "Species": species,
            "Fraction": carbonate_fractions(ph)
        })
    ).mark_circle(
        size=90,
        filled=True
    ).encode(
        x="pH:Q",
        y="Fraction:Q",
        color=alt.Color(
            "Species:N",
            scale=colours,
            legend=None
        )
    )

    chart = (
        normal_zone + curves + selected + points
    ).properties(
        height=360
    ).configure(
        background="#f7fbfa"
    ).configure_view(
        stroke=None
    ).configure_axis(
        labelColor="#203036",
        titleColor="#203036",
        gridColor="#d9e5e2"
    ).configure_legend(
        labelColor="#203036"
    )

    st.altair_chart(
        chart,
        use_container_width=True,
        theme=None
    )

    co2, bicarbonate, carbonate = carbonate_fractions(ph)

    c1, c2, c3 = st.columns(3)
    c1.metric("CO2 + H2CO3", f"{co2:.2f}%")
    c2.metric("HCO3-", f"{bicarbonate:.2f}%")
    c3.metric("CO3 2-", f"{carbonate:.2f}%")

    st.caption(
        "Green shading indicates an illustrative "
        "seawater pH range of 7.8-8.3. "
        "The dashed line indicates the selected pH."
    )

    st.markdown(
        "**By maintaining an elevated pH while removing dissolved inorganic carbon as CaCO₃, "
        "the equilibrium pCO₂ falls at constant pH, temperature and salinity, provided "
        "there is no net additional carbon input. This increases the potential for atmospheric "
        "CO₂ uptake.** The amount of alkalinity required and actual gas exchange must be measured."
    )
    st.caption(
        "Illustrative seawater equilibrium at approximately "
        "15 degrees C and salinity 35, using apparent "
        "pKa values of 5.94 and 9.13. Fractions assume "
        "fixed dissolved inorganic carbon and exclude "
        "precipitation and gas exchange. This is not "
        "a validated reactor simulation."
    )


def render_technical_expander() -> None:
    """Explain SEACAPT process chemistry and R&D."""

    with st.expander("For technical readers - Process chemistry and R&D"):

        st.markdown("### 1. The underlying chemical principle")

        st.markdown("""
        SEACAPT explores the controlled use of the
        pH-dependent carbonate equilibrium in seawater.

        By adding alkalinity and adjusting pH in stages,
        we aim to shift dissolved inorganic carbon from
        bicarbonate towards carbonate, creating favourable
        conditions for controlled calcium carbonate
        crystallisation.
        """)

        st.markdown("### 2. Controlled alkalinity addition")

        st.markdown("""
        In the proposed laboratory configuration, NaOH
        is metered into the seawater feed upstream of
        the crystallisation reactor.

        Active pH regulation during crystallisation, with every base addition measured,
        allows us to investigate
        the transition from bicarbonate towards carbonate
        and the conditions required for mineral formation.
        """)

        st.latex(
            r"HCO_3^- + OH^- \rightarrow CO_3^{2-} + H_2O"
        )

        st.latex(
            r"Ca^{2+} + CO_3^{2-} \rightarrow CaCO_3(s)"
        )

        st.markdown("""
        Seeded crystallisation is intended to improve
        control of crystal growth, residence time and
        particle size.

        Exact dosing points, pH setpoints and operating
        conditions remain subject to experimental validation.
        """)

        st.markdown("### 3. Proposed process configuration")

        st.graphviz_chart("""
        digraph SEACAPT {

            graph [
                rankdir=TB,
                bgcolor="#f7fbfa",
                pad=0.25,
                nodesep=0.35,
                ranksep=0.45
            ];

            node [
                shape=box,
                style="rounded,filled",
                fillcolor="#eef7f4",
                color="#0d6657",
                fontcolor="#203036",
                fontname="Arial",
                fontsize=13,
                margin="0.22,0.15"
            ];

            edge [
                color="#4f6670",
                fontcolor="#203036",
                fontname="Arial",
                fontsize=11,
                arrowsize=0.8
            ];

            intake [
                label="SEAWATER INTAKE\\nDIC | Calcium | Natural alkalinity"
            ];

            ph [
                label="CONTROLLED pH ADJUSTMENT\\nBicarbonate to carbonate",
                fillcolor="#d5eee5"
            ];

            reactor [
                label="SEEDED CRYSTALLISATION\\nControlled mineral formation"
            ];

            separator [
                label="SOLIDS SEPARATION"
            ];

            condition [
                label="TREATED-WATER CONDITIONING\\npH | TA | DIC | pCO2"
            ];

            equilibration [
                label="AIR-WATER EQUILIBRATION TEST\\nPotential atmospheric CO2 uptake",
                fillcolor="#d5eee5"
            ];

            assessment [
                label="RETURN-WATER ASSESSMENT\\nEnvironmental compatibility"
            ];

            naoh [
                label="NaOH",
                fillcolor="#fff1d6",
                color="#c38a32"
            ];

            external [
                label="External CO2\\nOptional test variant",
                fillcolor="#fff1d6",
                color="#c38a32"
            ];

            seeds [
                label="Seed material",
                fillcolor="#fff1d6",
                color="#c38a32"
            ];

            minerals [
                label="Recovered\\ncarbonate solids",
                fillcolor="#dce8f4",
                color="#3978c5"
            ];

            gas [
                label="Process gas exchange\\nMeasure uptake or release",
                fillcolor="#f0f0f0",
                color="#89969c"
            ];

            air [
                label="Atmospheric CO2",
                fillcolor="#dce8f4",
                color="#3978c5"
            ];

            intake -> ph;
            ph -> reactor;
            reactor -> separator;
            separator -> condition;
            condition -> equilibration;
            equilibration -> assessment;

            naoh -> ph;
            seeds -> reactor;

            external -> reactor [
                style=dashed,
                label="Test"
            ];

            reactor -> gas [
                dir=both,
                style=dashed
            ];

            separator -> minerals;

            air -> equilibration [
                dir=both,
                style=dashed
            ];

            {rank=same; naoh; ph;}
            {rank=same; external; reactor; gas;}
            {rank=same; separator; minerals;}
            {rank=same; air; equilibration;}
        }
        """, use_container_width=True)

        st.caption(
            "Conceptual laboratory configuration, not a "
            "final engineering design. Dashed connections "
            "indicate optional dosing or gas exchange. "
            "Exact CO2 dosing location and water-conditioning "
            "requirements remain research variables."
        )

        st.markdown("""
        The proposed land-based configuration allows
        the critical chemical reactions to be investigated
        under controlled conditions.

        Optional external CO2 dosing is investigated
        separately. External CO2 supplies carbon,
        not alkalinity.
        """)

        st.markdown("### 4. Process inputs and outputs")

        st.markdown("""
        | Stream | Seawater-only configuration | External CO2 configuration |
        |---|---|---|
        | Inputs | Seawater, NaOH, seed material, electricity and consumables | Same, plus metered external CO2 |
        | Outputs | Carbonate solids, treated seawater, off-gas and residual waste | Same, with external carbon tracked separately |

        The source and fate of all carbon inputs must
        be accounted for independently.
        """)

        st.markdown("### 5. Carbon and alkalinity balance")

        st.markdown("""
        Calcium carbonate precipitation consumes two
        equivalents of total alkalinity per mole of
        CaCO3 formed.

        For a simplified steady-state control volume:
        """)

        st.latex(
            r"\dot{TA}_{out} = \dot{TA}_{in}"
            r" + \dot{TA}_{added}"
            r" - 2\dot{n}_{CaCO_3}"
        )

        st.caption(
            "Alkalinity flows are expressed in equivalents "
            "per unit time. Other alkalinity-changing "
            "reactions and additional streams must be "
            "included in the complete balance."
        )

        st.markdown("""
        Seeded crystallisation and internal recycling do
        not change this fundamental stoichiometry.

        The objective is not simply to maximise carbonate
        production, but to identify an operating window
        that balances:

        - Controlled mineral formation.
        - Alkalinity consumption.
        - Residual alkalinity and dissolved carbon.
        - Treated-water chemistry.
        - Subsequent atmospheric CO2 uptake.
        - Energy and lifecycle emissions.

        Mineral production alone does not demonstrate
        net atmospheric carbon removal.
        """)

        st.markdown("### 6. Proposed experimental validation")

        st.markdown("""
        Initial small batch comparisons precede the proposed
        continuous laboratory installation of approximately
        100 litres per hour, subject to balance closure.

        The comparative programme includes:
        """)

        st.markdown("""
        | Experiment | Research objective |
        |---|---|
        | A - Untreated seawater | Establish reference conditions |
        | B - Alkalinity addition | Determine the effect of NaOH without deliberate seeded crystallisation |
        | C - Seeded crystallisation | Investigate controlled mineral formation and residual alkalinity |
        | D - External CO2 addition | Investigate the effect of additional carbon input |
        """)

        st.markdown("""
        Measurements would include:

        - Seawater flow, temperature and salinity.
        - pH, total alkalinity and dissolved inorganic carbon.
        - Calcium and magnesium concentrations.
        - CO2 partial pressure and gas exchange.
        - Mineral composition and recovered dry solids.
        - NaOH consumption and electricity demand.
        - Unintended precipitation and residual waste.
        - Treated-water quality and environmental compatibility.

        Treated and untreated seawater would be compared
        under controlled air-water equilibration conditions.

        Net removal accounting must include process gas
        exchange, external carbon origin, seed carbon,
        mineral durability and lifecycle emissions,
        without double counting.
        """)

        st.markdown("### 7. Development roadmap")

        st.markdown("""
        | Stage | Proposed scale | Objective |
        |---|---|---|
        | Laboratory validation | 100 L/h | Establish chemical and experimental evidence |
        | Integrated pilot | 1 m3/h | Validate process integration and operating conditions |
        | Modular scale-up | 1,000+ m3/h | Longer-term industrial development concept |

        The proposed initial R&D programme covers
        approximately 12-18 months.

        Progression to the next stage would depend on
        experimentally demonstrated carbon and alkalinity
        balance closure, credible net atmospheric removal,
        acceptable water chemistry and process feasibility.
        """)

        st.markdown("""
        **The central research question**

        Can controlled use of the carbonate equilibrium
        establish a scientifically credible, environmentally
        responsible and economically viable carbon
        removal pathway?
        """)

        st.caption(
            "SEACAPT is an early-stage R&D project. "
            "The configurations and experiments described "
            "here are proposals, not validated results."
        )


def render_contact() -> None:
    """Render the contact section."""
    st.markdown("### Contact")
    st.write(
        "SEACAPT is founder-led and looking for R&D partners, technical reviewers and "
        "organisations interested in careful early-stage marine carbon removal validation."
    )
    st.write(
        "For questions, technical review or potential collaboration, please contact:"
    )
    st.markdown(
        """
        **Peter Krabbendam**  
        Co-founder, SEACAPT B.V. i.o.  
        Industrial gases and decarbonisation applications  
        Email: [pkrabbendam@gmail.com](mailto:pkrabbendam@gmail.com)

        **Fred Bergwerff**  
        Co-founder, SEACAPT B.V. i.o.  
        Experimental validation and process development  
        Email: [FB@dutchgcc.com](mailto:FB@dutchgcc.com)
        """
    )
    st.write(
        "SEACAPT welcomes conversations with marine chemistry experts, laboratory partners, "
        "equipment suppliers, environmental reviewers, industrial host sites and organisations "
        "interested in responsible carbon removal innovation."
    )


def main() -> None:
    """Run the simple SEACAPT public dashboard."""
    st.set_page_config(
        page_title="SEACAPT simple dashboard",
        page_icon="🌊",
        layout="wide",
    )
    apply_styles()
    render_header()
    render_research_programme()
    render_carbonate_equilibrium()

    st.markdown("### The problem")
    st.write(
        "The ocean and the air constantly exchange CO₂. As humans add more CO₂ to the atmosphere, "
        "the ocean absorbs part of it. This helps slow warming, but it also changes seawater chemistry."
    )
    st.write(
        "SEACAPT explores whether some of the carbon already present in seawater could be converted into "
        "solid mineral form in a controlled land-based process."
    )

    render_process_illustration()
    render_simple_flow()

    import pandas as pd
    import altair as alt

    st.markdown("### Why site selection matters")

    st.write(
        "SEACAPT optimises both the process and the location. "
        "We prioritise host sites with favourable water chemistry, "
        "natural alkalinity, dissolved carbon, temperature "
        "and existing industrial infrastructure."
    )

    site_data = pd.DataFrame({
        "Scenario": [
            "Standard seawater",
            "Optimised host"
        ],
        "CaCO₃ ceiling (kg/h)": [33.8, 428.7]
    })

    site_order = [
        "Standard seawater",
        "Optimised host"
    ]

    site_chart = alt.Chart(site_data).encode(
        x=alt.X(
            "CaCO₃ ceiling (kg/h):Q",
            scale=alt.Scale(domain=[0, 540])
        ),
        y=alt.Y(
            "Scenario:N",
            sort=site_order,
            axis=alt.Axis(title=None, labelLimit=250)
        )
    )

    site_bars = site_chart.mark_bar(size=24).encode(
        color=alt.Color(
            "Scenario:N",
            scale=alt.Scale(
                domain=site_order,
                range=["#94a3b8", "#26978b"]
            ),
            legend=None
        )
    )

    site_labels = site_chart.mark_text(
        align="left", dx=6
    ).encode(
        text=alt.Text(
            "CaCO₃ ceiling (kg/h):Q",
            format=".1f"
        )
    )
    st.altair_chart(
        (site_bars + site_labels)
        .properties(height=alt.Step(48))
        .configure(background="#f3f8f7")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor="#183548",
            titleColor="#183548",
            gridColor="#dce6e8"
        )
        .configure_text(color="#183548"),
        use_container_width=True,
        theme=None
    )

    st.caption(
        "Illustrative mass-balance ceilings, not measured "
        "production. Both scenarios assume 1,000 m³/h, "
        "27 kg/h NaOH and the same outlet constraints. "
        "The optimised host chemistry is hypothetical."
    )

    st.write(
        "Identifying and experimentally validating favourable "
        "host conditions is an integral part of our "
        "proposed R&D programme."
    )

    render_five_steps()
    render_proof_points()
    render_status_and_support()
    render_technical_expander()
    render_contact()

    st.caption(
        "Important note: SEACAPT outputs are preliminary R&D assumptions. They should not be read as "
        "verified carbon removal, carbon credit eligibility or a claim of commercial readiness."
    )


if __name__ == "__main__":
    main()

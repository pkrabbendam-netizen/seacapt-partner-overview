"""Public-safe CCM-001 research framing aligned with handbook 1.3 concept.

This module describes proposed experiments. It neither predicts biological
performance nor changes the historical Excel/TEA calculations.
"""

PROGRAMME_VERSION = "CCM-001 · handbook 1.3 concept · 29 December 2026"

ROUTE_ROWS = (
    ("Purpose", "Test controlled crystallisation and subsequent air-CO₂ uptake",
     "Test partial or complete replacement of industrial NaOH"),
    ("Alkalinity source", "Measured NaOH dose plus characterised feedwater TA",
     "Net biological contribution to be measured; account for nutrients and all added salts"),
    ("Carbon balance", "DIC, mineral carbon and measured gas exchange; external CO₂ separate",
     "Same, plus biomass, organic carbon, feed carbon and later respiration"),
    ("Alkalinity balance", "TA in + measured base − 2 equivalents per mole CaCO₃",
     "TA in + explained biological/reagent contribution − mineral and other losses"),
    ("Energy boundary", "Dosing, mixing, gas contact, separation and upstream base production",
     "Also light, cultivation, aeration, nutrient supply and biomass handling"),
    ("Cost basis", "Historical TEA scenarios remain available below; not measured removal costs",
     "Not yet quantified: no assumed free base, yield, savings or cost per net tonne"),
    ("SEACAPT evidence", "Proposed validation; no new experimental result reported here",
     "Research hypothesis; sustained biological NaOH replacement not demonstrated"),
)

GATE_ROWS = (
    ("K0 · Measurement", "Accept blanks, recovery and an uncertainty budget. Target C/Ca/TA residuals within 5% of relevant conversion and combined 95% uncertainty; never hide errors behind the background inventory."),
    ("K1 · Crystallisation", "Net new identified mineral above seed/blanks and quantification limits in at least 3 independent trials. Proposed pH control: ±0.05 for ≥95% of the preselected stable period. Set a meaningful rate target before confirmation trials."),
    ("K2 · Atmospheric uptake", "Positive additional measured air-CO₂ uptake versus untreated water through treatment and post-treatment, with its lower 95% uncertainty bound above zero; reconcile gas and DIC balances."),
    ("K3 · Biological replacement", "Explain TA supply above medium-only controls across at least 3 cycles, including nutrient, biomass and return-stream fate. Full replacement requires no added base and no hidden depletion of feed TA."),
    ("K4 · Whole-chain value", "Positive durable net removal after chain emissions and later losses; acceptable water/product impacts; compare with alkalinity addition without deliberate crystallisation on matched inputs."),
)


def _table(headers, rows):
    """Build a small Markdown table from fixed, public-safe programme text."""
    return "\n".join([
        "| " + " | ".join(headers) + " |",
        "| " + " | ".join("---" for _ in headers) + " |",
        *("| " + " | ".join(row) + " |" for row in rows),
    ])


def render_research_programme(*, technical=False):
    """Show both research phases without implying a new validated model."""
    import streamlit as st

    st.subheader("Two-phase research programme")
    st.caption(PROGRAMME_VERSION)
    st.write(
        "SEACAPT studies controlled crystallisation at an elevated and actively regulated pH. "
        "First test the principle with NaOH as a controllable reference; then test whether a "
        "sunlight-driven marine algal system can supply enough lasting alkalinity to replace it."
    )
    first, second = st.columns(2)
    with first:
        st.markdown("#### Phase I · NaOH reference")
        st.write(
            "Measure crystal growth, all base use, water chemistry and actual gas exchange. "
            "Separate solids, then test whether treated water takes up additional atmospheric "
            "CO₂ compared with untreated water. NaOH is an experimental reference, not a "
            "committed commercial supply route."
        )
    with second:
        st.markdown("#### Phase II · Biological alternative")
        st.write(
            "Distinguish a photosynthetic pH rise from net alkalinity supply. Test nutrients, "
            "light/dark behaviour, biomass fate and repeated cycles before coupling the culture "
            "to crystallisation. Partial or complete NaOH replacement remains a hypothesis."
        )
    st.info(
        "Higher pH is not proof of new alkalinity. Mineral formation, additional atmospheric "
        "uptake and durable net removal are separate outcomes, each requiring evidence."
    )
    with st.expander("Evidence, chemistry and proposed success criteria", expanded=technical):
        st.markdown("#### Evidence status")
        st.markdown(_table(
            ("Statement", "Status"),
            (
                ("CaCO₃ formation consumes 1 mole DIC and 2 equivalents TA per mole", "Established stoichiometry"),
                ("Removing DIC lowers pCO₂ at fixed pH, temperature and salinity with no net carbon input", "Equilibrium result, not a gas-flux measurement"),
                ("Carbonate formation in fed algal cultures", "Published external observation; not SEACAPT validation"),
                ("Sustained biological base supply and scalable net removal by SEACAPT", "Untested hypotheses"),
            ),
        ))
        st.markdown("#### Why pH regulation matters")
        st.latex(r"Ca^{2+}+CO_3^{2-}\rightarrow CaCO_3(s)")
        st.write(
            "This direct precipitation reaction has no CO₂ as a direct product. At fixed pH "
            "and other equilibrium conditions, pCO₂ is proportional to DIC. Maintaining that "
            "pH requires an explicit alkalinity balance. Low pCO₂ shows uptake potential; "
            "the whole process may still release CO₂ or consume base, which must be measured."
        )
        st.markdown("#### Scientific starting points")
        st.markdown(
            "[Schulz et al. (2023)](https://doi.org/10.5194/sp-2-oae2023-2-2023) "
            "provides the carbonate-chemistry framework. "
            "[Lee et al. (2024)](https://doi.org/10.1016/j.jcou.2024.102669) reports "
            "high pH, a temporary measured alkalinity increase and carbonate formation in "
            "fed Nannochloropsis cultures. Its culture inputs and lighting matter; it does "
            "not establish sustained base production from sunlight and untreated seawater alone. "
            "[Middelburg et al. (2020)](https://doi.org/10.1029/2019RG000681) discusses "
            "biogeochemical alkalinity sources, sinks and buffering."
        )
        st.markdown("#### Proposed decision criteria")
        st.caption(
            "Research proposals from handbook 1.3, to agree with the laboratory before trials. "
            "These are not achieved results, universal standards or agreed discharge limits."
        )
        st.markdown(_table(("Criterion", "Evidence required"), GATE_ROWS))
    if technical:
        render_technical_balances()


def render_technical_balances():
    """Explain what each research route must account for; no invented outputs."""
    import streamlit as st

    with st.expander("CCM-001 · Route comparison, balances and experiments", expanded=False):
        st.markdown(_table(("Boundary", "Phase I · NaOH reference", "Phase II · Biological candidate"), ROUTE_ROWS))
        st.markdown("#### Consistent batch balances")
        st.latex(r"\Delta C_{DIC}=C_{in}-C_{out}+G_{air}+C_{ext}-P+D-C_{fix}+C_{resp}+C_{other}")
        st.latex(r"\Delta A=A_{in}-A_{out}+B_{NaOH}+A_{reagents}+A_{bio}-2P+2D-A_{other\ losses}")
        st.latex(r"\Delta n_{Ca}=n_{Ca,in}-n_{Ca,out}-P+D-n_{Ca,other}")
        st.write(
            "Use mol C, mol Ca and mol equivalents per batch, or integrate measured flows over "
            "a stated duration. P and D are CaCO₃ precipitation and dissolution. G_air is net "
            "transfer from atmospheric air, positive for uptake; C_ext is metered external gas "
            "carbon entering the water. Fixation and respiration transfer carbon between DIC "
            "and organics; they cancel in the total carbon balance. A_bio must be explained "
            "by measured chemistry, not fitted as a free residual. Include water and sampling "
            "losses, nutrients, seeds, organic carbon, other mineral phases and inventory changes."
        )
        st.latex(r"U_{additional}=\int (J_{treated}-J_{untreated})\,dt")
        st.write(
            "Use matched water quantities, duration and gas conditions. Also compare with "
            "NaOH addition without deliberate crystallisation. Account for post-treatment "
            "outgassing, mineral stability, biomass fate, later alkalinity reversal, chain "
            "emissions and acid/coproduct fate. Do not add mineral carbon again to a gas-uptake "
            "total that already contains the same carbon. External carbon stays separate."
        )
        st.markdown("#### Proposed comparisons")
        st.markdown(
            "- **Phase I:** untreated water (A), NaOH without deliberate crystallisation (B), "
            "regulated-pH crystallisation and separation (C), separately metered external CO₂ (D), "
            "unregulated-pH comparison (E) and seed/procedure blanks. Compare B/C both at matched "
            "base input and at matched pH profiles, reporting any dose differences.\n"
            "- **Phase II:** medium-only blank, live light/dark culture without added base or "
            "alkaline minerals, temporary dark control, separated culture-water crystallisation, "
            "measured NaOH supplementation and a clearly labelled external-alkalinity positive control.\n"
            "- Start with characterised small batches and independent replicates; assess continuous "
            "operation only after chemistry, gas and material balances close."
        )
        st.markdown("#### Interpretation of the existing TEA")
        st.write(
            "The historical Excel reference and its sensitivity scenarios are retained below. "
            "They do not calculate the biological route. Cultivation energy, nutrients, footprint, "
            "biomass handling, yield and cost are not yet quantified. Missing biological values "
            "are not zero. No biological saving, removal factor or cost ranking is claimed. "
            "Report cost per net tonne only after positive durable net removal is demonstrated."
        )

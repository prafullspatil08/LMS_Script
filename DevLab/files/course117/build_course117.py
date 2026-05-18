"""
Generator script for Course 117 — US Healthcare Market Overview.

Produces a Canvas-compatible JSON content file split into 12 modules,
each containing a single richly-styled wiki page. Inline styles are used
throughout because Canvas wiki pages strip <script> and frequently sanitize
<style> blocks. Layout uses CSS grid with auto-fit so pages stay responsive
across desktop, tablet, and mobile without media queries.
"""

import json
import os

OUT_PATH = os.path.join(os.path.dirname(__file__), "course117_content.json")

# --------------------------------------------------------------------------- #
# Shared style snippets
# --------------------------------------------------------------------------- #

PAGE_WRAPPER_OPEN = (
    '<div style="font-family: \'Inter\', -apple-system, BlinkMacSystemFont, '
    'sans-serif; color: #0f172a; max-width: 1100px; margin: 0 auto; '
    'padding: 8px 4px; line-height: 1.6;">'
)
PAGE_WRAPPER_CLOSE = "</div>"

H2 = (
    'style="font-family: \'Outfit\', sans-serif; font-size: 21px; '
    'font-weight: 600; color: #1a1a2e; margin: 28px 0 14px 0;"'
)
H3 = (
    'style="font-family: \'Outfit\', sans-serif; font-size: 17px; '
    'font-weight: 600; color: #1a1a2e; margin: 18px 0 10px 0;"'
)

# All container styles use transparent backgrounds with colored borders.
BOX_DARK = (
    'style="background: transparent; color: #0f172a; '
    'border: 2px solid #38b8b3; border-radius: 12px; '
    'padding: 24px; margin: 16px 0;"'
)
BOX_LIGHT = (
    'style="background: transparent; color: #0f172a; '
    'border: 2px solid #7133AE; border-radius: 12px; '
    'padding: 24px; margin: 16px 0;"'
)
BOX_ACCENT = (
    'style="background: transparent; color: #0f172a; '
    'border: 2px solid #7133AE; border-radius: 12px; '
    'padding: 24px; margin: 16px 0;"'
)
BOX_INFO = (
    'style="background: transparent; color: #1a1a2e; '
    'border: 2px solid #f59e0b; border-radius: 10px; '
    'padding: 18px 22px; margin: 16px 0;"'
)
BOX_DANGER = (
    'style="background: transparent; color: #1a1a2e; '
    'border: 2px solid #e11d48; border-radius: 10px; '
    'padding: 18px 22px; margin: 16px 0;"'
)

GRID_2 = (
    'style="display: grid; grid-template-columns: repeat(auto-fit, '
    'minmax(280px, 1fr)); gap: 18px; margin: 16px 0;"'
)
GRID_3 = (
    'style="display: grid; grid-template-columns: repeat(auto-fit, '
    'minmax(240px, 1fr)); gap: 18px; margin: 16px 0;"'
)

CARD = (
    'style="background: transparent; border: 2px solid #cbd5e1; '
    'border-radius: 10px; padding: 20px;"'
)
CARD_PURPLE = (
    'style="background: transparent; color: #7133AE; '
    'border: 2px solid #7133AE; border-radius: 10px; padding: 20px;"'
)
CARD_TEAL = (
    'style="background: transparent; color: #2a9491; '
    'border: 2px solid #38b8b3; border-radius: 10px; padding: 20px;"'
)

TABLE = (
    'style="width: 100%; border-collapse: collapse; margin: 16px 0; '
    'background: transparent; border: 2px solid #7133AE; border-radius: 10px; '
    'overflow: hidden;"'
)
TH = (
    'style="background: transparent; color: #7133AE; '
    'padding: 14px 16px; text-align: left; '
    'border-bottom: 2px solid #7133AE; '
    'font-family: \'Outfit\', sans-serif; font-weight: 700; font-size: 14px; '
    'text-transform: uppercase; letter-spacing: 0.5px;"'
)
TD = 'style="padding: 12px 16px; border-bottom: 1px solid #e2e8f0; vertical-align: top;"'
TD_ALT = TD

VIDEO_LINK_STYLE = (
    'style="display: inline-block; background: transparent; color: #7133AE; '
    'padding: 14px 26px; border: 2px solid #7133AE; border-radius: 8px; '
    'text-decoration: none; font-weight: 600; font-size: 15px; '
    'margin-top: 12px;"'
)


def page_header(emoji, title, subtitle=None):
    # Canvas auto-renders the page title at the top, so we no longer emit an
    # in-content H1. Keep an optional subtitle for context.
    sub = (
        f'<p style="font-size: 15px; color: #475569; margin: 0 0 24px 0;">{subtitle}</p>'
        if subtitle else ""
    )
    return f"{PAGE_WRAPPER_OPEN}{sub}"


# --------------------------------------------------------------------------- #
# Module 1 — Introduction
# --------------------------------------------------------------------------- #

intro_content = (
    page_header("🌍", "Introduction to US Healthcare",
                "Foundational definitions, system goals, and a brief history of how US healthcare evolved.")
    +
    f'<div {BOX_ACCENT}>'
    f'  <h2 {H3} style="margin-top:0;">📌 What is Healthcare?</h2>'
    '  <p style="margin:0 0 10px 0;"><em>"Healthcare is the maintenance or improvement of '
    'health via the prevention, diagnosis, and treatment of illness, injury, disease, and other '
    'physical or mental impairments"</em> — <strong>WHO</strong>.</p>'
    '  <p style="margin:0;">A well-functioning healthcare sector is a prerequisite for a '
    'well-functioning economy.</p>'
    '</div>'
    +
    f'<h2 {H2}>🎯 Healthcare Goals</h2>'
    '<p>The World Health Report defines <strong>three intrinsic goals</strong> of a health system:</p>'
    f'<div {GRID_3}>'
    f'  <div {CARD_PURPLE}>'
    '    <div style="font-size: 32px; margin-bottom: 8px;">📈</div>'
    '    <h3 style="margin:0 0 6px 0; font-size:17px;">Effectiveness</h3>'
    '    <p style="margin:0; font-size:13px; opacity:0.9;">Improving population health outcomes.</p>'
    '  </div>'
    f'  <div {CARD_TEAL}>'
    '    <div style="font-size: 32px; margin-bottom: 8px;">⚡</div>'
    '    <h3 style="margin:0 0 6px 0; font-size:17px;">Responsiveness</h3>'
    '    <p style="margin:0; font-size:13px; opacity:0.9;">Meeting expectations of the population served.</p>'
    '  </div>'
    f'  <div {CARD_PURPLE}>'
    '    <div style="font-size: 32px; margin-bottom: 8px;">🛡️</div>'
    '    <h3 style="margin:0 0 6px 0; font-size:17px;">No Financial Risk</h3>'
    '    <p style="margin:0; font-size:13px; opacity:0.9;">Fair financing without catastrophic costs.</p>'
    '  </div>'
    '</div>'
    +
    f'<h2 {H2}>🎥 History of the US Healthcare System</h2>'
    f'<div {BOX_LIGHT}>'
    f'  <h3 {H3} style="margin-top:0;">📋 Key Takeaways</h3>'
    '  <ul style="padding-left:20px; line-height:1.8;">'
    '    <li>How healthcare evolved and grew in the US.</li>'
    '    <li>Health insurance was used as a tool to attract new employees.</li>'
    '    <li>Medicaid, Medicare, and similar programs were introduced later to help the poor '
    'and combat rising elderly care costs.</li>'
    '    <li>Group insurance by employers is much cheaper. The self-employed and unemployed face '
    'much higher healthcare-related costs.</li>'
    '  </ul>'
    '  <div style="text-align:center; margin-top: 20px;">'
    '    <a href="https://drive.google.com/file/d/14IHtvnHyR69TVoxrBQlIndHsZg4o5qs4/view?usp=drive_link" '
    f'target="_blank" rel="noopener" {VIDEO_LINK_STYLE}>🎬 Watch: History of US Healthcare</a>'
    '  </div>'
    '</div>'
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 2 — Interesting Facts
# --------------------------------------------------------------------------- #

facts = [
    ("⚠️", "Highest Spending, Poorer Outcomes",
     "The US spends the most but lags behind in basic health outcomes."),
    ("🧬", "Chronic Conditions Drive Costs",
     "The majority of spending is on long-term chronic disease management."),
    ("💊", "Skyrocketing Drug Spending",
     "$600 billion is spent on prescription drugs alone."),
    ("🗑️", "Huge Waste & Administrative Inefficiencies",
     "Complexity drives up non-care costs."),
    ("🏥", "Hospitals & Infrastructure",
     "6,093 hospitals, 900,000 staffed beds, and 34 million hospital admissions annually."),
    ("🚧", "Access Barriers Persist",
     "7.3% of US adults skipped needed medical care in 2024 due to cost."),
]

facts_cards = "".join(
    f'<div {CARD}>'
    f'  <div style="font-size:28px; margin-bottom:8px;">{emo}</div>'
    f'  <h3 style="margin:0 0 6px 0; font-size:16px; color:#7133AE;">{title}</h3>'
    f'  <p style="margin:0; font-size:14px; color:#475569;">{desc}</p>'
    "</div>"
    for emo, title, desc in facts
)

facts_content = (
    page_header("💡", "Interesting Facts about US Healthcare",
                "Six headline realities that frame the rest of this course.")
    + f'<div {GRID_3}>' + facts_cards + "</div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 3 — Players in Healthcare
# --------------------------------------------------------------------------- #

players_content = (
    page_header("🤝", "Players in US Healthcare",
                "The entire ecosystem revolves around the liability of the patient population.")
    + f'<div {GRID_3}>'
    f'  <div {BOX_LIGHT} style="margin:0; border-left:4px solid #7133AE;">'
    f'    <h3 {H3} style="margin-top:0; color:#7133AE;">🏥 Providers (Services)</h3>'
    '    <ul style="padding-left:18px; margin:0;">'
    '      <li>Physician Practice</li>'
    '      <li>Hospitals</li>'
    '      <li>Long Term Care</li>'
    '    </ul>'
    '  </div>'
    f'  <div {BOX_LIGHT} style="margin:0; border-left:4px solid #38b8b3;">'
    f'    <h3 {H3} style="margin-top:0; color:#2a9491;">💳 Payers</h3>'
    '    <ul style="padding-left:18px; margin:0;">'
    '      <li>Insurance Companies</li>'
    '      <li>Self-Insured (Employers)</li>'
    '      <li>Government</li>'
    '    </ul>'
    '  </div>'
    f'  <div {BOX_LIGHT} style="margin:0; border-left:4px solid #e11d48;">'
    f'    <h3 {H3} style="margin-top:0; color:#e11d48;">🔬 Life Sciences</h3>'
    '    <ul style="padding-left:18px; margin:0;">'
    '      <li>Pharma &amp; Biotech (Drug Discovery, Manufacturing)</li>'
    '      <li>Medical Devices</li>'
    '      <li>Clinical Research Organization (CRO)</li>'
    '    </ul>'
    '  </div>'
    "</div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 4 — Characteristics
# --------------------------------------------------------------------------- #

characteristics = [
    "One of the largest healthcare systems in the world and arguably the most complex — largely owned and operated by private business.",
    "Has <strong>No Universal Health Program</strong>, unlike most developed nations.",
    "Healthcare spend has outpaced the growth rate in Gross Domestic Product (GDP).",
    "Predominance of private insurance: coverage provided primarily by employers.",
    "Mixed healthcare system: public and private, for-profit and non-profit insurers and providers.",
    "Benefit packages and cost-sharing structures offered by public and private insurers are governed by federal and state regulations.",
    "The 2019 WHO survey found the US healthcare system to be the most expensive and worst-performing among developed nations.",
    "Extremely complex adaptive system where each independent agent acts in their own perceived interest with no charge.",
]

characteristics_content = (
    page_header("📊", "Characteristics of US Healthcare",
                "Eight defining features that make the US system unique.")
    + f'<div {BOX_LIGHT}>'
    + '<ol style="padding-left:24px; line-height:1.9; margin:0;">'
    + "".join(f"<li style=\"margin-bottom:10px;\">{c}</li>" for c in characteristics)
    + "</ol></div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 5 — Federal Government
# --------------------------------------------------------------------------- #

fed_points = [
    "The Department of Health and Human Services (HHS) is responsible for public health in the US.",
    "Government provides national insurance coverage via <strong>Medicare</strong> (for 65+, and for those under 65 with disabilities or ESRD).",
    "Medicare dominates and sets the benchmark for other payers on healthcare payments.",
    "<strong>Medicaid</strong> is a state-based insurance coverage program — jointly adopted by state and federal (federal sets standards) — for children and low-income citizens.",
    "Federal govt also: surveys health status &amp; needs, sets policies &amp; standards, passes laws &amp; regulations, and supports research.",
    "<strong>18%</strong> of the US population is covered under Medicare and <strong>21%</strong> under Medicaid + CHIP.",
]

federal_content = (
    page_header("🏛️", "Role of the Federal Government",
                "How the federal government shapes coverage, standards, and policy.")
    + f'<div {BOX_LIGHT}>'
    + '<ul style="padding-left:22px; line-height:1.9; margin:0;">'
    + "".join(f'<li style="margin-bottom:10px;">{p}</li>' for p in fed_points)
    + "</ul></div>"
    + f'<div {GRID_2}>'
    f'  <div {CARD_PURPLE}>'
    '    <div style="font-size:30px; margin-bottom:6px;">👴</div>'
    '    <h3 style="margin:0;">Medicare</h3>'
    '    <p style="margin:6px 0 0 0; font-size:14px;">Federal program — 65+ and qualifying disabilities/ESRD. Covers ~18% of population.</p>'
    '  </div>'
    f'  <div {CARD_TEAL}>'
    '    <div style="font-size:30px; margin-bottom:6px;">👨‍👩‍👧</div>'
    '    <h3 style="margin:0;">Medicaid + CHIP</h3>'
    '    <p style="margin:6px 0 0 0; font-size:14px;">State + Federal — low-income citizens &amp; children. Covers ~21% of population.</p>'
    '  </div>'
    "</div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 6 — Why is it Expensive?
# --------------------------------------------------------------------------- #

# Static SVG pie chart for spending breakdown (Canvas-safe)
pie_svg = '''
<svg viewBox="0 0 400 320" xmlns="http://www.w3.org/2000/svg" style="width:100%; max-width:480px; height:auto; display:block; margin:0 auto;" role="img" aria-label="US Healthcare Spendings by Payer">
  <g transform="translate(160 160)">
    <path d="M0,0 L150,0 A150,150 0 0,1 46.4,142.6 Z" fill="#3b82f6"/>
    <path d="M0,0 L46.4,142.6 A150,150 0 0,1 -121.4,88.2 Z" fill="#0ea5e9"/>
    <path d="M0,0 L-121.4,88.2 A150,150 0 0,1 -150,18.4 Z" fill="#6366f1"/>
    <path d="M0,0 L-150,18.4 A150,150 0 0,1 -100,-111.8 Z" fill="#22c55e"/>
    <path d="M0,0 L-100,-111.8 A150,150 0 0,1 150,0 Z" fill="#a855f7"/>
  </g>
  <g font-family="Inter, sans-serif" font-size="13" fill="#0f172a">
    <rect x="280" y="40" width="14" height="14" fill="#3b82f6"/><text x="300" y="52">Federal Govt — 32%</text>
    <rect x="280" y="70" width="14" height="14" fill="#0ea5e9"/><text x="300" y="82">Out-of-Pocket — 27%</text>
    <rect x="280" y="100" width="14" height="14" fill="#6366f1"/><text x="300" y="112">Private Businesses — 18%</text>
    <rect x="280" y="130" width="14" height="14" fill="#22c55e"/><text x="300" y="142">State &amp; Local — 16%</text>
    <rect x="280" y="160" width="14" height="14" fill="#a855f7"/><text x="300" y="172">Other Private — 7%</text>
  </g>
</svg>
'''

# Custom HTML flow-of-funds diagram (Canvas-safe, replaces Highcharts org chart)
FLOW_NODE = ('display:inline-block; background:transparent; color:#7133AE;'
             'border:2px solid #7133AE; padding:10px 14px; border-radius:8px;'
             'font-size:13px; font-weight:600; margin:4px;')
FLOW_NODE_TEAL = ('display:inline-block; background:transparent; color:#2a9491;'
                  'border:2px solid #38b8b3; padding:10px 14px; border-radius:8px;'
                  'font-size:13px; font-weight:600; margin:4px;')
FLOW_NODE_RED = ('display:inline-block; background:transparent; color:#e11d48;'
                 'border:2px solid #e11d48; padding:10px 14px; border-radius:8px;'
                 'font-size:13px; font-weight:600; margin:4px;')
ARROW = ('text-align:center; color:#7133AE; font-size:22px; font-weight:700; margin:4px 0;')

flow_diagram = (
    f'<div style="background:transparent; padding:20px; border-radius:10px; border:2px solid #7133AE; text-align:center;">'
    f'  <div><span style="{FLOW_NODE_RED}">👥 US Individuals (Source)</span></div>'
    f'  <div style="{ARROW}">↓</div>'
    f'  <div style="display:flex; flex-wrap:wrap; justify-content:center; gap:6px;">'
    f'    <span style="{FLOW_NODE}">State Taxes</span>'
    f'    <span style="{FLOW_NODE}">Federal Taxes</span>'
    f'    <span style="{FLOW_NODE}">Paycheck Deduction</span>'
    f'    <span style="{FLOW_NODE}">Employer Sponsored</span>'
    f'    <span style="{FLOW_NODE}">Private Purchase</span>'
    f'    <span style="{FLOW_NODE}">Out of Pocket</span>'
    f'  </div>'
    f'  <div style="{ARROW}">↓</div>'
    f'  <div style="display:flex; flex-wrap:wrap; justify-content:center; gap:6px;">'
    f'    <span style="{FLOW_NODE_TEAL}">Medicaid (State)</span>'
    f'    <span style="{FLOW_NODE_TEAL}">Medicare (Federal)</span>'
    f'    <span style="{FLOW_NODE_TEAL}">Private Insurance</span>'
    f'    <span style="{FLOW_NODE_TEAL}">Others</span>'
    f'  </div>'
    f'  <div style="{ARROW}">↓</div>'
    f'  <div style="display:flex; flex-wrap:wrap; justify-content:center; gap:6px;">'
    f'    <span style="{FLOW_NODE}">Public Insurance</span>'
    f'    <span style="{FLOW_NODE}">Private Insurance</span>'
    f'    <span style="{FLOW_NODE}">Others</span>'
    f'  </div>'
    f'  <div style="{ARROW}">↓</div>'
    f'  <div><span style="{FLOW_NODE_RED}">🏥 Healthcare Providers (Destination)</span></div>'
    f'</div>'
)

expensive_content = (
    page_header("💸", "Why US Healthcare is Expensive?",
                "Spend distribution, fund flow, and the root causes behind escalating costs.")
    +
    f'<h2 {H2}>📊 US Healthcare Spending</h2>'
    f'<div {BOX_LIGHT}>{pie_svg}</div>'
    +
    f'<h2 {H2}>🔄 Flow of Funds in US Healthcare</h2>'
    f'<div {BOX_LIGHT}>{flow_diagram}</div>'
    +
    f'<div {GRID_3}>'
    f'  <div {BOX_LIGHT} style="margin:0;">'
    f'    <h3 {H3} style="margin-top:0;">🔄 Flow of Funds Details</h3>'
    '    <p style="font-size:14px; margin:0;">Funds flow from US individuals (via state/federal taxes, '
    'paycheck deductions, private purchase, or out-of-pocket spend) to private/public health '
    'insurance and eventually to healthcare providers.</p>'
    '  </div>'
    f'  <div {BOX_LIGHT} style="margin:0;">'
    f'    <h3 {H3} style="margin-top:0;">📈 Most Expensive Stats</h3>'
    '    <ul style="padding-left:18px; font-size:13.5px; margin:0;">'
    '      <li>US per-capita healthcare spend quadrupled (3.6% in 1980 → 16.9% in 2018).</li>'
    '      <li>Administrative costs: 8% of every healthcare dollar vs 1–3% elsewhere.</li>'
    '      <li>30% of total spend goes to unnecessary, ineffective, overpriced &amp; wasteful services.</li>'
    '      <li>Americans spend 4× on prescription drugs vs average of other countries.</li>'
    '      <li>Hospitals act as profit centers — 33% of healthcare costs.</li>'
    '      <li>Older Americans (16% of population) drive a disproportionate share of cost.</li>'
    '    </ul>'
    '    <div style="margin-top:10px; padding-top:10px; border-top:1px dashed #e2e8f0;">'
    '      <strong style="color:#e11d48;">📊 2024 stats:</strong>'
    '      <ul style="padding-left:18px; font-size:13.5px; margin:6px 0 0 0;">'
    '        <li>8.2% have no health insurance.</li>'
    '        <li>&gt;1M went overseas for a better deal.</li>'
    '        <li>9% declared bankrupt due to high medical bills.</li>'
    '      </ul>'
    '    </div>'
    '  </div>'
    f'  <div {BOX_LIGHT} style="margin:0;">'
    f'    <h3 {H3} style="margin-top:0;">🛑 Underlying Causes</h3>'
    '    <p style="font-size:13px; margin:0 0 10px 0; font-style:italic; color:#475569;">"The single greatest cause of rising healthcare spending in the US is the growing prevalence of chronic disease."</p>'
    '    <p style="margin:6px 0;"><strong style="color:#3b82f6;">🔵 Acute Problems</strong></p>'
    '    <p style="font-size:13px; margin:0 0 8px 0;">Curable, self-limited — e.g., strep throat, appendicitis.</p>'
    '    <p style="margin:6px 0;"><strong style="color:#e11d48;">🔴 Chronic Problems</strong></p>'
    '    <p style="font-size:13px; margin:0 0 8px 0;">Incurable, requires control — e.g., diabetes, hypertension.</p>'
    '    <p style="margin:6px 0;"><strong>⚠️ Chronic disease is different</strong></p>'
    '    <ul style="padding-left:18px; font-size:13px; margin:0;">'
    '      <li>Lasts a lifetime; conditions cause each other.</li>'
    '      <li>Behavior is often causal; behavior change is crucial.</li>'
    '      <li>Requires a different care system — wellness and prevention are key.</li>'
    '    </ul>'
    '  </div>'
    "</div>"
    +
    f'<h2 {H2}>🎥 Video: Why US Healthcare is Expensive</h2>'
    f'<div {BOX_LIGHT}>'
    f'  <h3 {H3} style="margin-top:0;">📋 Objectives</h3>'
    '  <ul style="padding-left:20px; line-height:1.8;">'
    '    <li>Discusses various causes of expensive healthcare in the US.</li>'
    '    <li>Primary causes: very expensive prescription drugs.</li>'
    '    <li>Duplication of tests by disconnected providers for the same patient.</li>'
    '    <li>Hospital services and administrative paperwork drive cost up.</li>'
    '  </ul>'
    '  <div style="text-align:center; margin-top:20px;">'
    '    <a href="https://www.youtube.com/watch?v=pj80OmYOnSk" target="_blank" rel="noopener" '
    f'{VIDEO_LINK_STYLE}>▶️ Watch on YouTube</a>'
    '  </div>'
    '</div>'
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 7 — Pros of US Healthcare
# --------------------------------------------------------------------------- #

pros = [
    "The US has been a global leader in health technology innovation — market size of nearly $120 billion in biotechnology alone.",
    "Scores high on innovation, patient-centered care, and preventive health measures.",
    "Physicians and nurses are much better paid, preventing strikes seen in Germany and elsewhere.",
    "Hosts some of the best doctors and hospitals in the world (for those who can afford them).",
    "Americans are never policed by government for using too much care (unlike Taiwan or UK government-owned systems).",
    "Patient wait times are much better than the UK, France, Sweden, and Canada due to less bureaucratic processes.",
    "Mixed-payer markets and the threat of lawsuits push providers to stay cutting-edge with the best-trained professionals.",
]

pros_content = (
    page_header("🌟", "Pros of US Healthcare",
                "Despite the cost, the US system has clear strengths worth understanding.")
    + f'<div {BOX_LIGHT}>'
    + '<ul style="padding-left:22px; line-height:1.9; margin:0;">'
    + "".join(f'<li style="margin-bottom:10px;">✨ {p}</li>' for p in pros)
    + "</ul></div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 8 — Global Comparison
# --------------------------------------------------------------------------- #

who_left = ["<strong>Care Process</strong> — Preventative, coordinated care", "<strong>Patient Engagement</strong>",
            "<strong>Better Health Outcomes</strong>", "<strong>Access</strong> — Wait times"]
who_right = ["<strong>Affordability</strong>", "<strong>Equity</strong>", "<strong>Efficiency</strong>", "<strong>Mortality</strong>"]

us_left = ["High Medical Errors", "Adverse Drug Events", "Fragmented Care Process", "Highest Chronic Disease Burden"]
us_right = ["Accessibility", "Administrative Efficiency", "Wide Physician/Patient Ratio", "Equity"]

india_vs_us = [
    ("Spends 4% of GDP", "Spends ~18% of GDP"),
    ("No insurance needed for walk-ins", "Insurance strictly needed; no walk-ins without it"),
    ("Only 30% insured (people choose to pay out-of-pocket)", "Almost 90% insured"),
    ("Purchase of health insurance is not a mandate", "Purchase of health insurance is a mandate"),
]

canada_vs_us = [
    ("Government-run, single-payer system per Province", "Heavily private, multi-payer system"),
    ("High level of satisfaction with the system", "High level of dissatisfaction with the system"),
    ("Universal healthcare — basic access for all", "Nearly 10% of citizens are uninsured"),
    ("Every citizen has equal federal coverage", "Federal covers only old, disabled, unemployed &amp; poor"),
    ("~12% of total spending goes to healthcare", "~18% of total spending goes to healthcare"),
    ("Better health outcomes", "Poor health outcomes"),
]


def render_comparison_table(title_left, title_right, rows, note=None):
    body_rows = "".join(
        f'<tr><td {TD if i%2==0 else TD_ALT} width="50%"><strong>{title_left}:</strong> {a}</td>'
        f'<td {TD if i%2==0 else TD_ALT}><strong>{title_right}:</strong> {b}</td></tr>'
        for i, (a, b) in enumerate(rows)
    )
    note_row = (
        f'<tr><td {TD_ALT} colspan="2" style="font-size:13px; color:#475569;">⚠️ {note}</td></tr>'
        if note else ""
    )
    return (
        f'<table {TABLE}>'
        f'  <thead><tr><th {TH} colspan="2">🇺🇸 US vs {title_left} Healthcare</th></tr></thead>'
        f'  <tbody>{body_rows}{note_row}</tbody>'
        "</table>"
    )


comparison_content = (
    page_header("🌎", "Global Comparison",
                "How the US system stacks up against WHO quality indicators and peer countries.")
    +
    f'<div {BOX_LIGHT}>'
    f'  <h3 {H3} style="margin-top:0;">📉 WHO Quality Indicators</h3>'
    '  <p>The WHO evaluates healthcare systems based on the following indicators:</p>'
    f'  <div {GRID_2}>'
    '    <ul style="padding-left:18px; font-size:14px;">'
    + "".join(f"<li>{x}</li>" for x in who_left) + "</ul>"
    '    <ul style="padding-left:18px; font-size:14px;">'
    + "".join(f"<li>{x}</li>" for x in who_right) + "</ul>"
    '  </div>'
    f'  <div {BOX_DANGER} style="margin-top:14px;">'
    '    <h4 style="margin:0 0 10px 0; color:#e11d48;">🇺🇸 US Ranks 37th — Due to:</h4>'
    f'    <div {GRID_2}>'
    '      <ul style="padding-left:18px; font-size:14px; margin:0;">'
    + "".join(f"<li>{x}</li>" for x in us_left) + "</ul>"
    '      <ul style="padding-left:18px; font-size:14px; margin:0;">'
    + "".join(f"<li>{x}</li>" for x in us_right) + "</ul>"
    '    </div>'
    '  </div>'
    '</div>'
    +
    f'<h2 {H2}>📊 Side-by-Side Comparisons</h2>'
    + render_comparison_table("🇮🇳 India", "🇺🇸 US", india_vs_us,
                              note="Healthcare is big business in both India and the US — patients often receive unnecessary surgeries, tests, and treatments that benefit private providers.")
    + render_comparison_table("🇨🇦 Canada", "🇺🇸 US", canada_vs_us)
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 9 — Segmentation
# --------------------------------------------------------------------------- #

segments = [
    ("🏥", "Provider Services",
     "Physician practices, hospital systems, long-term care, ambulatory clinics, home health, and post-acute care."),
    ("💳", "Payer Markets",
     "Commercial insurance carriers, self-insured employer plans, Medicare/Medicaid managed-care organizations, and PBMs."),
    ("🔬", "Life Sciences",
     "Pharmaceutical and biotech R&amp;D, medical devices, diagnostics, and Clinical Research Organizations (CROs)."),
    ("💻", "Health IT &amp; Digital Health",
     "EHRs, telehealth platforms, RPM, clinical decision support, interoperability, and consumer health apps."),
    ("🏛️", "Government &amp; Public Health",
     "Federal/state public health agencies, CMS, FDA, CDC, ONC, and policy/regulatory infrastructure."),
    ("🧪", "Wellness &amp; Prevention",
     "Population health management, chronic disease prevention, behavioral health, and preventive care programs."),
]

seg_cards = "".join(
    f'<div {CARD}>'
    f'  <div style="font-size:28px; margin-bottom:6px;">{emo}</div>'
    f'  <h3 style="margin:0 0 8px 0; font-size:16px; color:#7133AE;">{title}</h3>'
    f'  <p style="margin:0; font-size:14px; color:#475569;">{desc}</p>'
    "</div>"
    for emo, title, desc in segments
)

segmentation_content = (
    page_header("🧩", "Segmentation in US Healthcare",
                "The US healthcare market segments into six interconnected pillars.")
    + f'<div {GRID_3}>' + seg_cards + "</div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 10 — Regulatory Bodies
# --------------------------------------------------------------------------- #

primary_hhs = [
    ("🏛️", "CMS — Center for Medicare &amp; Medicaid",
     "Administers the nation's healthcare programs — Medicare, Medicaid &amp; CHIP — and oversees most regulations directly related to the healthcare system."),
    ("💊", "FDA — Food and Drug Administration",
     "Protects and promotes public health by regulating food safety, tobacco, dietary supplements, medicines, medical devices, and biological products."),
    ("🦠", "CDC — Center for Disease Control &amp; Prevention",
     "Protects national public health through disease prevention/control leadership and emergency response."),
    ("💻", "ONC for HIT",
     "Office of the National Coordinator for Health IT — drives the shift from paper to electronic medical records and promotes Health Information Exchange (HIE)."),
]

primary_hhs_cards = "".join(
    f'<div {BOX_LIGHT} style="margin:0;">'
    f'  <div style="font-size:26px; margin-bottom:4px;">{emo}</div>'
    f'  <h3 {H3} style="margin:0 0 8px 0; color:#7133AE;">{title}</h3>'
    f'  <p style="margin:0; font-size:14px;">{desc}</p>'
    "</div>"
    for emo, title, desc in primary_hhs
)

secondary_bodies = [
    ("SAMHSA", "Substance Abuse and Mental Health Services Administration — improves quality and availability of treatment and rehab services to reduce illness, death, disability, and societal cost from substance abuse and mental illness."),
    ("ONC", "The Office of the National Coordinator for Health IT — policy coordination, strategic planning for HIT adoption and HIE, governance for the Nationwide Health Information Network."),
    ("HITSP", "Health Information Technology Standards Panel — promotes standardization and broad-scale interoperability among healthcare applications and information systems."),
]

quality_agencies = [
    ("🔬", "AHRQ", "Agency for Healthcare Research and Quality — improves quality, reduces costs, and addresses patient safety and medical errors."),
    ("🏥", "JCAHO", "The Joint Commission on Accreditation of Healthcare Organizations — examines and accredits healthcare organizations, impacting CMS reimbursement."),
    ("📋", "NCQA", "National Committee for Quality Assurance — ensures the quality of managed care plans; accredits newer models like ACOs and PCMHs."),
    ("📊", "NQF", "National Quality Forum — sets performance management goals, endorses standards, and runs educational/outreach programs."),
]

standards_bodies = [
    ("🔗", "HL7 (Health Level Seven)", "Not-for-profit, ANSI-accredited standards organization — supplies the structure for development and electronic distribution of health information used in clinical practice."),
    ("🌐", "IHE", "Integrating the Healthcare Enterprise — international organization focused on open, global Integration Profiles and regional deployment of interoperable IT systems."),
    ("📖", "IHTSDO", "International Health Terminology Standards Developing Organization — owns SNOMED-CT, the most comprehensive multilingual clinical terminology."),
    ("🖼️", "DICOM", "Digital Imaging and Communications in Medicine — standard for handling, storing, printing, and transmitting medical imaging information."),
]


def render_body_card(emo, name, desc):
    return (
        f'<div {BOX_LIGHT} style="margin:0;">'
        f'  <div style="font-size:24px; margin-bottom:4px;">{emo}</div>'
        f'  <h3 {H3} style="margin:0 0 6px 0; color:#7133AE;">{name}</h3>'
        f'  <p style="margin:0; font-size:13.5px;">{desc}</p>'
        "</div>"
    )


regulatory_content = (
    page_header("⚖️", "Regulatory &amp; Influencing Bodies",
                "Federal agencies, accreditation bodies, and standards organizations shaping US healthcare.")
    +
    f'<div {BOX_ACCENT}>'
    f'  <h3 {H3} style="margin-top:0;">🏢 Department of Health and Human Services (HHS)</h3>'
    '  <p style="margin:0;">HHS is the U.S. Government\'s principal agency for protecting the health '
    'of all Americans and providing essential human services. It operates 11 agencies — the most '
    'important are listed below.</p>'
    '</div>'
    +
    f'<h2 {H2}>📋 Regulatory Bodies — Primary HHS Agencies</h2>'
    f'<div {GRID_2}>' + primary_hhs_cards + "</div>"
    +
    f'<h2 {H2}>📋 Other Influencing Bodies</h2>'
    f'<div {BOX_LIGHT}>'
    + "".join(
        f'<p style="margin:0 0 12px 0;"><strong style="color:#7133AE;">{name}</strong> — {desc}</p>'
        for name, desc in secondary_bodies
    )
    + "</div>"
    +
    f'<h2 {H2}>🏛️ CMS Overview</h2>'
    f'<div {BOX_LIGHT}>'
    f'  <h3 {H3} style="margin-top:0;">📋 Key Takeaways</h3>'
    '  <ul style="padding-left:20px; line-height:1.8; margin:0;">'
    '    <li>Programs like Medicare, Medicaid, and CHIP are managed by CMS.</li>'
    '    <li>History of CMS — focus on improving quality and reducing cost.</li>'
    '    <li>Functioning of CMS, its objectives, and mission.</li>'
    '    <li>Various quality programs introduced for better care delivery.</li>'
    '  </ul>'
    '</div>'
    +
    f'<h2 {H2}>✅ Quality &amp; Accreditation Agencies</h2>'
    f'<div {GRID_2}>'
    + "".join(render_body_card(e, n, d) for e, n, d in quality_agencies)
    + "</div>"
    +
    f'<h2 {H2}>⚙️ Standards-Setting &amp; Influencing Bodies</h2>'
    f'<div {GRID_2}>'
    + "".join(render_body_card(e, n, d) for e, n, d in standards_bodies)
    + "</div>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 11 — Acronyms
# --------------------------------------------------------------------------- #

acronyms = [
    ("WHO", "World Health Organization"),
    ("CDC", "Centers for Disease Control and Prevention"),
    ("CMS", "Centers for Medicare and Medicaid Services"),
    ("HHS", "U.S. Department of Health and Human Services"),
    ("FDA", "Food and Drug Administration"),
    ("AHRQ", "Agency for Healthcare Research and Quality"),
    ("NCQA", "National Committee for Quality Assurance"),
    ("ONC", "Office of the National Coordinator for Health Information Technology"),
    ("MCO", "Managed Care Organization"),
    ("PBM", "Pharmacy Benefit Manager"),
    ("ESRD", "End Stage Renal Disease"),
    ("CHIP", "Children Health Insurance Program"),
]

acronym_rows = "".join(
    f'<tr><td {TD if i%2==0 else TD_ALT} width="22%"><strong style="color:#7133AE;">{abbr}</strong></td>'
    f'<td {TD if i%2==0 else TD_ALT}>{full}</td></tr>'
    for i, (abbr, full) in enumerate(acronyms)
)

acronyms_content = (
    page_header("📚", "Acronyms / Abbreviations",
                "A reference glossary of the most common acronyms used throughout the course.")
    + f'<table {TABLE}>'
    f'  <thead><tr><th {TH}>Abbreviation</th><th {TH}>Detail</th></tr></thead>'
    f'  <tbody>{acronym_rows}</tbody>'
    "</table>"
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Module 12 — References
# --------------------------------------------------------------------------- #

refs = [
    ("Brookings — A Dozen Facts About the Economics of the U.S. Health-Care System",
     "https://www.brookings.edu/research/a-dozen-facts-about-the-economics-of-the-u-s-health-care-system/"),
    ("World Population Review — Best Healthcare in the World",
     "https://worldpopulationreview.com/countries/best-healthcare-in-the-world/"),
    ("Commonwealth Fund — U.S. Health Care from a Global Perspective, 2019",
     "https://www.commonwealthfund.org/publications/issue-briefs/2020/jan/us-health-care-global-perspective-2019"),
]

references_content = (
    page_header("📎", "References",
                "Source materials and recommended reading.")
    + f'<div {BOX_LIGHT}>'
    + '<ul style="padding-left:22px; line-height:2; margin:0;">'
    + "".join(
        f'<li><a href="{url}" target="_blank" rel="noopener" '
        'style="color:#7133AE; font-weight:600; text-decoration:none;">{label}</a></li>'.replace("{label}", label)
        for label, url in refs
    )
    + "</ul></div>"
    +
    f'<div {BOX_ACCENT} style="text-align:center; margin-top:32px;">'
    f'  <h3 {H3} style="margin-top:0;">💬 Let\'s discuss for a better understanding</h3>'
    '  <p style="font-size:20px; font-weight:700; margin:8px 0; color:#7133AE;">Thank you!</p>'
    '  <p style="font-size:14px; margin:6px 0;">'
    '    <a href="https://www.mindbowser.com" target="_blank" rel="noopener" '
    'style="color:#7133AE; font-weight:600;">www.mindbowser.com</a></p>'
    '  <p style="font-size:14px; margin:6px 0;">'
    '    <a href="mailto:contact@mindbowser.com" style="color:#7133AE; font-weight:600;">contact@mindbowser.com</a>'
    '    &nbsp;|&nbsp; +1 408 786 5974</p>'
    '</div>'
    + PAGE_WRAPPER_CLOSE
)


# --------------------------------------------------------------------------- #
# Build module list
# --------------------------------------------------------------------------- #

modules_def = [
    ("🌍 Introduction", "introduction-us-healthcare", intro_content),
    ("💡 Interesting Facts", "interesting-facts-us-healthcare", facts_content),
    ("🤝 Players in Healthcare", "players-in-healthcare", players_content),
    ("📊 Characteristics", "characteristics-us-healthcare", characteristics_content),
    ("🏛️ Federal Government", "federal-government-role", federal_content),
    ("💸 Why is it Expensive?", "why-us-healthcare-expensive", expensive_content),
    ("🌟 Pros of US Healthcare", "pros-of-us-healthcare", pros_content),
    ("🌎 Global Comparison", "global-comparison", comparison_content),
    ("🧩 Segmentation", "segmentation-us-healthcare", segmentation_content),
    ("⚖️ Regulatory Bodies", "regulatory-bodies", regulatory_content),
    ("📚 Acronyms", "acronyms-abbreviations", acronyms_content),
    ("📎 References", "references", references_content),
]

modules = []
for i, (mod_name, page_url, content) in enumerate(modules_def, start=1):
    modules.append({
        "name": mod_name,
        "position": i,
        "published": True,
        "items": [{
            "type": "page",
            "title": mod_name,
            "position": 1,
            "published": True,
            "url": page_url,
            "content": content,
        }],
    })

payload = {
    "previous_module_filename": None,
    "next_module_filename": None,
    "modules": modules,
}

with open(OUT_PATH, "w", encoding="utf-8") as fh:
    json.dump(payload, fh, ensure_ascii=False, indent=2)

print(f"Wrote {OUT_PATH}")
print(f"Modules: {len(modules)}")

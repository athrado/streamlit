import streamlit as st
import pandas as pd
from itertools import product

# --------------------------------------------------
# Page config
# --------------------------------------------------
st.set_page_config(page_title="Skill Instruction Builder", layout="wide")
#st.title("✨ Skill Instruction Builder")
#st.caption("Author structured, multi-step skills and export them as CSV")

# --------------------------------------------------
# Theme toggle
# --------------------------------------------------
dark_mode = st.toggle("🌙 Dark mode", value=False)

if dark_mode:
    st.markdown("""
    <style>
        body, .stApp { background-color: #0e1117; color: #fafafa; }
        .stTextInput input, .stTextArea textarea, .stSelectbox, .stMultiSelect {
            background-color: #1e1e1e !important;
            color: #fafafa !important;
        }
        .stExpander { background-color: #1e1e1e; border-radius: 8px; }
    </style>
    """, unsafe_allow_html=True)


st.markdown("""
<style>
/* -------------------------------
   Global background
-------------------------------- */
.stApp {
    background-color: #D4D4D4;
}

/* -------------------------------
   Headings
-------------------------------- */
h1, h2, h3, label {
    color: #2F286E;
}

/* -------------------------------
   Labels (clean corners)
-------------------------------- */
label {
    font-weight: 600;
    border-radius: 6px;
}

/* -------------------------------
   Inputs (text, textarea)
-------------------------------- */
.stTextInput input,
.stTextArea textarea {
    background-color: white !important;
    color: #2F286E !important;
    border-radius: 8px !important;
    border: 1px solid #2F286E33 !important;
}

.stTextInput input:focus,
.stTextArea textarea:focus {
    border-color: #ED078D !important;
    box-shadow: 0 0 0 2px #ED078D33 !important;
}

/* -------------------------------
   Selectbox & Multiselect
-------------------------------- */
.stSelectbox div[data-baseweb="select"],
.stMultiSelect div[data-baseweb="select"] {
    background-color: white !important;
    border-radius: 8px !important;
    border: 1px solid #2F286E33 !important;
}

/* Focus ring */
.stSelectbox div[data-baseweb="select"]:focus-within,
.stMultiSelect div[data-baseweb="select"]:focus-within {
    border-color: #ED078D !important;
    box-shadow: 0 0 0 2px #ED078D33 !important;
}

/* Dropdown menu */
ul[role="listbox"] {
    border-radius: 8px !important;
}

/* Hovered option */
li[role="option"]:hover {
    background-color: #ED078D22 !important;
}

/* Selected option */
li[aria-selected="true"] {
    background-color: #ED078D !important;
    color: white !important;
    border-radius: 6px !important;
}

/* Selected multiselect pills */
span[data-baseweb="tag"] {
    background-color: #ED078D !important;
    color: white !important;
    border-radius: 999px !important;
    padding: 2px 10px !important;
    font-weight: 500;
}

/* Remove sharp pill edges */
span[data-baseweb="tag"] svg {
    color: white !important;
}

/* -------------------------------
   Buttons
-------------------------------- */
.stButton > button {
    background-color: #2F286E;
    color: white;
    border-radius: 8px;
    border: none;
    padding: 0.5em 1.2em;
}

.stButton > button:hover {
    background-color: #ED078D;
    color: white;
}

/* Primary action buttons */
button[kind="primary"] {
    background-color: #ED078D !important;
    color: white !important;
}

/* -------------------------------
   Expanders (clean + corporate)
-------------------------------- */
.stExpander {
    background-color: white;
    border-radius: 10px;
    border-left: 6px solid #FEC800;
    padding: 6px;
}

/* -------------------------------
   Checkboxes
-------------------------------- */
input[type="checkbox"] {
    accent-color: #ED078D;
}
</style>
""", unsafe_allow_html=True)


# # Title row with logo
# title_col1, title_col2 = st.columns([1, 6])

# with title_col1:
#     st.image(
#         "https://i.postimg.cc/W4FbXxQM/teneo-ai.png",
#         width=90
#     )

# with title_col2:
#     st.markdown(
#         "<h1 style='margin-bottom:0;'>Skill Builder</h1>"
#         "<p style='color:#2F286E; margin-top:4px;'>"
#         "Author structured, multi-step skills and export them as CSV"
#         "</p>",
#         unsafe_allow_html=True
#     )
    


# --------------------------------------------------
# Title header with sparkle + right-aligned logo
# --------------------------------------------------
# title_col1, title_col2, title_col3 = st.columns([1, 6, 1])

# with title_col1:
#     st.markdown(
#         "<h1 style='margin:0;'>✨</h1>",
#         unsafe_allow_html=True
#     )

# with title_col2:
#     st.markdown(
#         """
#         <h1 style='margin-bottom:0; color:#2F286E;'>Skill Builder</h1>
#         <p style='margin-top:4px; color:#2F286E;'>
#             Design structured, multi-step Teneo skills
#         </p>
#         """,
#         unsafe_allow_html=True
#     )

# with title_col3:
#     st.image(
#         "https://i.postimg.cc/W4FbXxQM/teneo-ai.png",
#         width=90
#     )


title_col1, title_col2 = st.columns([8, 1])

with title_col1:
    st.markdown(
        """
        <h1 style="margin-bottom:0; color:#2F286E;">
            ✨ Skill Builder
        </h1>
        <p style="margin-top:4px; color:#2F286E;">
            Design structured, multi-step Teneo skills
        </p>
        """,
        unsafe_allow_html=True
    )

with title_col2:
    st.image(
        "https://i.postimg.cc/W4FbXxQM/teneo-ai.png",
        width=90
    )


# --------------------------------------------------
# Constants
# --------------------------------------------------
BRANDS = ["LinkedIn", "Surface", "Microsoft", "Xbox"]

COUNTRIES = {
    "UK": "United Kingdom",
    "DE": "Germany",
    "FR": "France",
    "US": "United States",
    "IN": "India"
}

PRODUCTS = [
    "Windows 10", "Windows 365", "Microsoft Intune",
    "Microsoft Teams", "Exchange Online", "SharePoint Online",
    "OneDrive for Business", "Microsoft 365",
    "Azure Virtual Machines", "Azure SQL Database",
    "Microsoft Defender for Endpoint",
    "Microsoft Entra ID (Azure AD)",
    "Surface Pro", "Xbox Series X"
]

DEFAULT_CATEGORIES = [
    "Change of customer details",
    "Invoicing",
    "Performance",
    "Troubleshooting",
    "Billing support",
    "Account support",
    "Connectivity",
    "Security",
]

# --------------------------------------------------
# Session state initialization
# --------------------------------------------------
def init_state():
    defaults = {
        "current_steps": [],
        "instruction_sets": [],
        "existing_df": None,
        "existing_categories": set(DEFAULT_CATEGORIES),
        "existing_topics": set(),
        "existing_subtopics": set(),
        "next_step_index": 1,   # 🔑 FIX: monotonic step counter
    }
    for k, v in defaults.items():
        if k not in st.session_state:
            st.session_state[k] = v

def clear_current_skill():
    for key in [
        "selected_brands",
        "selected_country_names",
        "selected_products",
        "category",
        "topic",
        "subtopic",
        "needs_auth",
        "context",
    ]:
        if key in st.session_state:
            del st.session_state[key]

    st.session_state.current_steps = []
    st.session_state.next_step_index = 1  # reset counter

init_state()

# --------------------------------------------------
# CSV upload
# --------------------------------------------------
st.header("📂 Existing CSV (optional)")
uploaded = st.file_uploader("Upload CSV to extend", type=["csv"])

if uploaded:
    df_existing = pd.read_csv(uploaded)
    st.session_state.existing_df = df_existing

    for col, target in [
        ("Category", st.session_state.existing_categories),
        ("Topic", st.session_state.existing_topics),
        ("Subtopic", st.session_state.existing_subtopics),
    ]:
        if col in df_existing.columns:
            target.update(df_existing[col].dropna().astype(str).unique())

    st.success("Existing values loaded into dropdowns")

# --------------------------------------------------
# Specifications
# --------------------------------------------------
st.header("⚙️ Specifications")

c1, c2, c3 = st.columns(3)
c1.multiselect("Brand", BRANDS, key="selected_brands")

country_display = list(COUNTRIES.values())
selected_country_names = c2.multiselect("Country", country_display, key="selected_country_names")
selected_country_codes = [k for k, v in COUNTRIES.items() if v in selected_country_names]
st.session_state.selected_countries = selected_country_codes

c3.multiselect("Product", PRODUCTS, key="selected_products")

# --------------------------------------------------
# Classification & metadata
# --------------------------------------------------
st.header("🧩 Classification & Metadata")

meta1, meta2, meta3 = st.columns(3)

with meta1:
    category = st.selectbox("Category", sorted(st.session_state.existing_categories))

with meta2:
    topic = st.selectbox("Topic Name", [""] + sorted(st.session_state.existing_topics))
    topic = st.text_input(
        "Or enter new TopicName",
        value=topic,
        label_visibility="collapsed",
        placeholder="Select from dropdown or type new topic name here",
    )

with meta3:
    subtopic = st.selectbox("Subtopic", [""] + sorted(st.session_state.existing_subtopics))
    subtopic = st.text_input(
        "Or enter new Subtopic",
        #value="subtopic",
        value="",
        label_visibility="collapsed",
        placeholder="Type topic name here",
    )

needs_auth = st.checkbox("User must be authenticated")
context = st.text_area("Skill context")

# --------------------------------------------------
# Step builder 
# --------------------------------------------------
st.header("🪜 Steps")

with st.form("add_step"):
    step_idx = st.session_state.next_step_index

    step_desc = st.text_area(
        f"Step {step_idx} instructions",
        placeholder=f"Step {step_idx}: Describe this instruction step",
        key=f"step_desc_{step_idx}",
    )

    with st.expander("Optional step metadata"):
        step_format = st.text_input("Save format", key=f"format_{step_idx}")
        step_data = st.text_input("Save variable", key=f"data_{step_idx}")
        load_int = st.text_input("Integration name", key=f"load_{step_idx}")
        load_tpl = st.text_input("Integration method", key=f"loadtpl_{step_idx}")
        save_int = st.text_input("Integration template", key=f"save_{step_idx}")
       # save_tpl = st.text_input("SaveIntegrationTemplate", key=f"savetpl_{step_idx}")


    submitted = st.form_submit_button("➕ Add step")

    if submitted and step_desc.strip():
        st.session_state.current_steps.append({
            "StepDesc": step_desc,
            "StepFormat": step_format,
            "StepData": step_data,
            "LoadIntegration": load_int,
            "LoadIntegrationTemplate": load_tpl,
            "SaveIntegration": save_int,
           # "SaveIntegrationTemplate": save_tpl,
        })

        st.session_state.next_step_index += 1

        # 🔑 Manually clear widgets
        for k in list(st.session_state.keys()):
            if k.startswith((
                "step_desc_",
                "verify_",
                "format_",
                "data_",
                "load_",
                "loadtpl_",
                "save_",
                "savetpl_",
            )):
                del st.session_state[k]

        st.rerun()



# --------------------------------------------------
# ✅ Current Steps (REVERTED EXACTLY AS REQUESTED)
# --------------------------------------------------
if st.session_state.current_steps:
    st.subheader("Current steps")

    for i, step in enumerate(st.session_state.current_steps):
        c1, c2, c3 = st.columns([8, 1, 1])
        c1.markdown(f"**Step {i+1}** — {step['StepDesc']}")

        if c2.button("⬆️", key=f"up_{i}") and i > 0:
            st.session_state.current_steps[i-1], st.session_state.current_steps[i] = \
                st.session_state.current_steps[i], st.session_state.current_steps[i-1]
            st.rerun()

        if c3.button("🗑", key=f"del_{i}"):
            st.session_state.current_steps.pop(i)
            st.rerun()

# --------------------------------------------------
# Save / Clear
# --------------------------------------------------
c1, c2 = st.columns(2)

with c1:
    if st.session_state.current_steps and st.button("💾 Save skill"):
        st.session_state.instruction_sets.append({
            "Brand": st.session_state.get("selected_brands") or [""],
            "Country": st.session_state.get("selected_countries") or [""],
            "Product": st.session_state.get("selected_products") or [""],
            "Category": category,
            "TopicName": topic,
            "Subtopic": subtopic,
            "NeedsAuth": needs_auth,
            "Context": context,
            "Steps": st.session_state.current_steps.copy()
        })
        clear_current_skill()
        st.success("Skill saved")

with c2:
    if st.button("🆕 Start new skill"):
        clear_current_skill()
        st.info("Current inputs cleared")
        st.rerun()

# --------------------------------------------------
# Summary
# --------------------------------------------------
st.header("📚 Saved skills")

for idx, s in enumerate(st.session_state.instruction_sets):
    title = s["Context"] or "No Context"
    with st.expander(f"{title} — {s['TopicName']} / {s['Subtopic']} ({len(s['Steps'])} steps)"):
        for i, step in enumerate(s["Steps"], 1):
            st.markdown(f"**Step {i}:** {step['StepDesc']}")
        if st.button("❌ Delete skill", key=f"del_skill_{idx}"):
            st.session_state.instruction_sets.pop(idx)
            st.rerun()

# --------------------------------------------------
# Export
# --------------------------------------------------
def flatten(skills):
    rows = []
    for s in skills:
        for b, c, p in product(s["Brand"], s["Country"], s["Product"]):
            for i, step in enumerate(s["Steps"], 1):
                rows.append({
                    "Brand": b,
                    "Country": c,
                    "Product": p,
                    "Category": s["Category"],
                    "TopicName": s["TopicName"],
                    "Subtopic": s["Subtopic"],
                    "NeedsAuth": s["NeedsAuth"],
                    "Context": s["Context"],
                    "StepNo": i,
                    **step
                })
    return pd.DataFrame(rows)



# if st.session_state.instruction_sets:
#     df_new = flatten(st.session_state.instruction_sets)
#     df_final = (
#         pd.concat([st.session_state.existing_df, df_new], ignore_index=True)
#         if st.session_state.existing_df is not None
#         else df_new
#     )

#     st.download_button(
#         "⬇️ Download CSV",
#         df_final.to_csv(index=False),
#         file_name="skills.csv",
#         mime="text/csv"
#     )



# --------------------------------------------------
# Export actions
# --------------------------------------------------
if st.session_state.instruction_sets:
    df_new = flatten(st.session_state.instruction_sets)
    df_final = (
        pd.concat([st.session_state.existing_df, df_new], ignore_index=True)
        if st.session_state.existing_df is not None
        else df_new
    )

    col1, col2 = st.columns([1, 1])

    with col1:
        st.download_button(
            "⬇️ Download CSV",
            df_final.to_csv(index=False),
            file_name="skills.csv",
            mime="text/csv"
        )

    with col2:
        # Teneo upload button (UI only)
        teneo_clicked = st.button(
            "Upload to Teneo",
            type="primary",
            help="Upload updated spreadsheet to Teneo"
        )

        # Display icon above button
       # st.image(
       #     "https://i.postimg.cc/W4FbXxQM/teneo-ai.png",
        #    width=120
        #)

        if teneo_clicked:
            st.success("Updated skill database in Teneo")

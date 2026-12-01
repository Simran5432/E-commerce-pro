
import os
import joblib
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="E-Commerce Intelligence",
    page_icon="🛒",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# PROFESSIONAL STYLING
# ==========================================


st.markdown("""
<style>
:root {
  --bg:#0b1e31;
  --bg2:#102b43;
  --panel:#17364e;
  --panel2:#1c4059;
  --line:rgba(111,174,204,.34);
  --white:#f3f8fc;
  --muted:#b7cbd8;
  --teal:#67d0d0;
  --blue:#5a9bc6;
}
.stApp {
  background:
    radial-gradient(ellipse at 76% 0%,rgba(43,111,150,.26),transparent 34%),
    radial-gradient(ellipse at 0% 92%,rgba(38,111,137,.16),transparent 30%),
    linear-gradient(135deg,#0a1b2c 0%,#102b43 48%,#0c2237 100%);
  background-attachment:fixed;
  color:var(--white);
}
[data-testid="stAppViewContainer"] {background:rgba(5,17,29,.12);}
[data-testid="stHeader"] {background:rgba(8,27,43,.88);}
[data-testid="stToolbar"] {right:1rem;}
[data-testid="stSidebar"] {
  background:linear-gradient(180deg,#081a2a 0%,#102b42 58%,#0a2033 100%);
  border-right:1px solid rgba(125,180,205,.2);
}
[data-testid="stSidebar"] * {color:#eaf3f8;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] h1 {
  color:#f5faff;font-size:27px;font-weight:800;letter-spacing:-.8px;
}
[data-testid="stSidebar"] [data-testid="stCaptionContainer"] {color:#a9c1d0;}
[data-testid="stSidebar"] [data-testid="stRadio"] > label {
  color:#9fb9ca;font-size:11px;font-weight:750;letter-spacing:1.4px;
}
[data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] {gap:7px;}
[data-testid="stSidebar"] [data-testid="stRadio"] label {
  padding:10px 12px;border-radius:10px;border:1px solid transparent;
  transition:background .18s ease,border .18s ease;
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
  background:rgba(92,164,190,.13);border-color:rgba(158,211,230,.18);
}
[data-testid="stSidebar"] [data-testid="stRadio"] label:has(input:checked) {
  background:linear-gradient(100deg,#20506d,#176b78);
  border-color:rgba(117,213,215,.38);
}
[data-testid="stSidebar"] [data-testid="stAlert"] {
  background:rgba(39,130,113,.16);border:1px solid rgba(106,205,174,.28);
}
h1,h2,h3,h4 {color:#f5f9fc!important;}
p,label,.stMarkdown {color:#e3edf3;}
[data-testid="stCaptionContainer"] {color:#b7cbd8;}
.main-title {
  font-size:clamp(27px,3vw,39px);font-weight:800;letter-spacing:-1.2px;
  color:#f7fbff;line-height:1.12;margin:12px 0 6px;
}
.subtitle {color:#b9cbd7;font-size:15px;margin-bottom:18px;}
.hero-panel {
  position:relative;overflow:hidden;min-height:205px;margin:10px 0 24px;
  padding:30px 34px;border-radius:18px;
  border:1px solid rgba(107,174,204,.38);
  background:
    radial-gradient(ellipse at 78% 18%,rgba(73,155,180,.30),transparent 32%),
    linear-gradient(112deg,#112c43 0%,#19425d 58%,#1c596d 100%);
  box-shadow:0 14px 32px rgba(0,8,18,.22);
}
.hero-content {position:relative;z-index:2;max-width:65%;}
.hero-kicker {font-size:11px;font-weight:750;letter-spacing:2px;color:#8ed8dc;text-transform:uppercase;}
.hero-heading {font-size:clamp(27px,3vw,39px);font-weight:850;color:#fff;margin:8px 0 8px;letter-spacing:-1px;}
.hero-copy {font-size:14px;color:#d5e4ec;max-width:620px;line-height:1.55;}
.hero-art {
  position:absolute;right:3%;bottom:-5px;width:min(34%,330px);height:190px;
  z-index:1;opacity:.96;pointer-events:none;
}
.hero-art svg {width:100%;height:100%;overflow:visible;}
.hero-chip {display:none;}
div[data-testid="stMetric"] {
  background:linear-gradient(145deg,#1a3c55 0%,#142f46 100%);
  border:1px solid rgba(100,164,193,.34);border-radius:14px;padding:17px 18px;
  box-shadow:0 8px 20px rgba(0,8,18,.16);
  transition:transform .18s ease,box-shadow .18s ease;
}
div[data-testid="stMetric"]:hover {transform:translateY(-2px);box-shadow:0 12px 25px rgba(0,8,18,.23);}
div[data-testid="stMetric"] label {color:#b9cbd7!important;font-weight:650;}
div[data-testid="stMetric"] [data-testid="stMetricValue"] {color:#f4f8fb!important;font-weight:800;}
div[data-testid="stMetric"] [data-testid="stMetricDelta"] {color:#83d7d1!important;}
[data-testid="stVerticalBlockBorderWrapper"] > div,
div[data-testid="stForm"],[data-testid="stDataFrame"] {
  background:linear-gradient(145deg,#17364e,#122b41);
  border:1px solid rgba(100,164,193,.30)!important;border-radius:15px;
  box-shadow:0 8px 22px rgba(0,8,18,.14);
}
div[data-testid="stForm"] {padding:20px;}
[data-testid="stPlotlyChart"],[data-testid="stVegaLiteChart"],[data-testid="stArrowVegaLiteChart"] {
  background:#142f46;border:1px solid rgba(100,164,193,.30);
  border-radius:15px;padding:10px;box-shadow:0 7px 18px rgba(0,8,18,.14);
}
.stTextInput input,.stNumberInput input,.stSelectbox [data-baseweb="select"]>div,
.stMultiSelect [data-baseweb="select"]>div,.stDateInput input,.stTextArea textarea {
  background:#102b42!important;color:#f1f7fa!important;
  border:1px solid rgba(120,177,201,.42)!important;border-radius:9px!important;
}
[data-baseweb="popover"] [role="listbox"] {background:#102b42;}
[data-baseweb="popover"] [role="option"] {color:#f1f7fa;}
.stButton button,.stFormSubmitButton button {
  background:linear-gradient(100deg,#245c79,#267e88);
  color:#fff!important;border:1px solid rgba(130,208,211,.28);
  border-radius:9px;font-weight:700;padding:.58rem 1.05rem;
  box-shadow:0 5px 13px rgba(0,8,18,.18);transition:all .18s ease;
}
.stButton button:hover,.stFormSubmitButton button:hover {
  filter:brightness(1.08);transform:translateY(-1px);
  box-shadow:0 8px 18px rgba(0,8,18,.24);
}
[data-testid="stAlert"] {background:#17384d;border-radius:12px;border:1px solid rgba(100,164,193,.28);}
hr {border-color:rgba(142,183,203,.24)!important;}
[data-testid="stProgressBar"]>div {background:#0c2237;border-radius:20px;}
[data-testid="stProgressBar"]>div>div {background:linear-gradient(90deg,#388da5,#70d0cb);}
footer,#MainMenu {visibility:hidden;}
</style>
""", unsafe_allow_html=True)


def style_dark_axis(ax):
    """Apply the ShopSense dark chart palette without changing chart data."""
    ax.set_facecolor("#142f46")
    ax.tick_params(colors="#dce8ef", labelsize=9)
    ax.xaxis.label.set_color("#c7d8e2")
    ax.yaxis.label.set_color("#c7d8e2")
    ax.title.set_color("#f3f8fc")
    for spine in ax.spines.values():
        spine.set_color("#476b83")
    ax.grid(axis="y", color="#35536a", alpha=0.55, linewidth=0.7)
    ax.set_axisbelow(True)


def render_dark_bar_chart(series, xlabel="", ylabel="Sessions", horizontal=False):
    """Display a Series using the dark ShopSense chart style."""
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    fig.patch.set_facecolor("#142f46")
    values = series.values
    labels = [str(x) for x in series.index]
    palette = ["#65cbd0", "#579bc8", "#3f789f", "#83b9d2", "#4caaa9", "#7baec8"]
    colors = [palette[i % len(palette)] for i in range(len(values))]
    if horizontal:
        bars = ax.barh(labels, values, color=colors, height=0.58)
        ax.invert_yaxis()
        ax.set_xlabel(xlabel or ylabel)
        ax.set_ylabel("")
        for bar, value in zip(bars, values):
            ax.text(value, bar.get_y() + bar.get_height()/2, f" {value:,.0f}",
                    va="center", color="#eaf3f8", fontsize=8)
    else:
        bars = ax.bar(labels, values, color=colors, width=0.58)
        ax.set_xlabel(xlabel)
        ax.set_ylabel(ylabel)
        ax.tick_params(axis="x", rotation=0)
        for bar, value in zip(bars, values):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                    f"{value:,.0f}", ha="center", va="bottom",
                    color="#eaf3f8", fontsize=8)
    style_dark_axis(ax)
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


def render_purchase_donut(purchased, not_purchased):
    """Display actual purchase counts as a dark-theme doughnut chart."""
    fig, ax = plt.subplots(figsize=(7.2, 3.6))
    fig.patch.set_facecolor("#142f46")
    wedges, _ = ax.pie(
        [purchased, not_purchased],
        startangle=90,
        counterclock=False,
        colors=["#67d0d0", "#4d8fbd"],
        wedgeprops={"width": 0.30, "edgecolor": "#142f46", "linewidth": 3}
    )
    total = purchased + not_purchased
    rate = purchased / total * 100 if total else 0
    ax.text(0, 0.08, f"{rate:.2f}%", ha="center", va="center",
            color="#f5f9fc", fontsize=19, fontweight="bold")
    ax.text(0, -0.18, "Purchase\nRate", ha="center", va="center",
            color="#c5d7e1", fontsize=9)
    ax.legend(
        wedges,
        [f"Purchased  {purchased:,}", f"Not purchased  {not_purchased:,}"],
        loc="center left", bbox_to_anchor=(0.88, 0.5),
        frameon=False, labelcolor="#e8f1f6", fontsize=9
    )
    ax.set_aspect("equal")
    fig.tight_layout()
    st.pyplot(fig, use_container_width=True)
    plt.close(fig)


# ==========================================
# LOAD DATA AND MODEL
# ==========================================

DATA_PATH = os.path.join("data", "Ecommerce.csv")
MODEL_PATH = os.path.join("models", "purchase_prediction_model.pkl")

if not os.path.exists(DATA_PATH):
    st.error("Dataset not found. Please check the data folder.")
    st.stop()

if not os.path.exists(MODEL_PATH):
    st.error("Trained model not found. Please check the models folder.")
    st.stop()

df = pd.read_csv(DATA_PATH)

df["visit_date"] = pd.to_datetime(
    df["visit_date"],
    dayfirst=True,
    errors="coerce"
)

# Create date features if they are missing
if "visit_day" not in df.columns:
    df["visit_day"] = df["visit_date"].dt.day

if "visit_month" not in df.columns:
    df["visit_month"] = df["visit_date"].dt.month

if "visit_weekday" not in df.columns:
    df["visit_weekday"] = df["visit_date"].dt.dayofweek

if "visit_year" not in df.columns:
    df["visit_year"] = df["visit_date"].dt.year

# Load trained model
model = joblib.load(MODEL_PATH)

# ==========================================
# CALCULATE DASHBOARD STATISTICS
# ==========================================

total_records = len(df)
total_purchases = int(df["purchased"].sum())
total_non_purchases = total_records - total_purchases

purchase_rate = (
    total_purchases / total_records * 100
    if total_records > 0 else 0
)

cart_df = df[df["added_to_cart"] == 1].copy()


# ==========================================
# SIDEBAR NAVIGATION
# ==========================================

st.sidebar.markdown("# 🛒 ShopSense")
st.sidebar.caption("E-Commerce Intelligence Platform")

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "Customer Analytics",
        "Purchase Prediction",
        "Model Performance"
    ]
)

st.sidebar.divider()

st.sidebar.markdown("### Project Information")
st.sidebar.caption("E-Commerce Customer Behavior Prediction System")
st.sidebar.caption("Machine Learning Based Analysis")

st.sidebar.divider()
st.sidebar.success("Dataset connected successfully")


# ==========================================
# PAGE HEADER
# ==========================================

st.markdown(
    '<div class="main-title">E-Commerce Customer Behavior Prediction</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Understand shopping patterns, analyze customer activity, and predict purchase behaviour.</div>',
    unsafe_allow_html=True
)




# ==========================================
# PAGE 1: OVERVIEW
# ==========================================

if page == "Overview":

    # Welcome banner appears only on the Overview page.
    st.markdown(
        """
        <div class="hero-panel">
          <div class="hero-content">
            <div class="hero-kicker">E-COMMERCE INTELLIGENCE</div>
            <div class="hero-heading">Welcome to ShopSense</div>
            <div class="hero-copy">
              Analyze customer behavior, discover shopping patterns,
              and predict purchase decisions with data-driven insights.
            </div>
          </div>
          <div class="hero-art" aria-hidden="true">
            <svg viewBox="0 0 360 210" xmlns="http://www.w3.org/2000/svg">
              <defs>
                <linearGradient id="bagA" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#b8e9f1"/>
                  <stop offset="1" stop-color="#4b9dbd"/>
                </linearGradient>
                <linearGradient id="bagB" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#5ec9c6"/>
                  <stop offset="1" stop-color="#236d83"/>
                </linearGradient>
                <linearGradient id="pot" x1="0" y1="0" x2="1" y2="1">
                  <stop offset="0" stop-color="#e4f0f2"/>
                  <stop offset="1" stop-color="#8eabb9"/>
                </linearGradient>
              </defs>
              <ellipse cx="184" cy="190" rx="158" ry="13" fill="#061a2a" opacity=".28"/>
              <path d="M75 185 L96 105 Q99 97 109 97 H214 Q224 97 227 107 L247 185 Z"
                    fill="url(#bagB)" stroke="#8bd8df" stroke-width="2"/>
              <path d="M130 101 C130 27 196 27 196 101" fill="none"
                    stroke="#bceaf0" stroke-width="8" stroke-linecap="round"/>
              <path d="M130 101 C130 27 196 27 196 101" fill="none"
                    stroke="#397f99" stroke-width="2" stroke-linecap="round"/>
              <path d="M92 183 L106 113 Q108 107 116 107 H190 Q198 107 200 115 L214 183 Z"
                    fill="url(#bagA)" stroke="#d2f3f5" stroke-width="2"/>
              <path d="M127 110 C127 62 173 62 173 110" fill="none"
                    stroke="#d9f5f7" stroke-width="6" stroke-linecap="round"/>
              <path d="M151 137 h22 l-4 18 h-14 z" fill="#3c87a5" opacity=".55"/>
              <path d="M279 142 C264 118 273 97 293 89 C300 111 295 129 279 142Z" fill="#70b89d"/>
              <path d="M285 143 C286 111 310 94 329 102 C322 126 306 140 285 143Z" fill="#8ac8a8"/>
              <path d="M280 147 C255 137 251 116 263 103 C281 116 286 132 280 147Z" fill="#4e9a86"/>
              <path d="M282 140 L283 171" stroke="#9bc8b6" stroke-width="3" stroke-linecap="round"/>
              <path d="M263 168 H307 L300 198 H270 Z" fill="url(#pot)" stroke="#d8e9ed" stroke-width="1.5"/>
              <ellipse cx="285" cy="168" rx="22" ry="5" fill="#d9e9ed"/>
              <path d="M25 155 C42 145 55 145 69 155" fill="none" stroke="#69c5cf" stroke-width="2" opacity=".55"/>
              <circle cx="38" cy="72" r="3" fill="#91dce2" opacity=".8"/>
              <circle cx="55" cy="53" r="2" fill="#91dce2" opacity=".6"/>
            </svg>
          </div>
        </div>
        """,
        unsafe_allow_html=True
    )


    st.markdown("## 📊 Business Overview")
    st.write("A quick summary of customer sessions and purchase activity.")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sessions", f"{total_records:,}")
    col2.metric("Total Purchases", f"{total_purchases:,}")
    col3.metric("Non-Purchases", f"{total_non_purchases:,}")
    col4.metric("Purchase Rate", f"{purchase_rate:.2f}%")

    st.markdown("#### Purchase conversion snapshot")
    st.progress(min(max(purchase_rate / 100, 0.0), 1.0), text=f"{purchase_rate:.2f}% of sessions resulted in a purchase")

    st.divider()

    left, right = st.columns(2)

    with left:
        st.subheader("Purchase Distribution")

        purchase_data = pd.DataFrame({
            "Customer Activity": ["Purchased", "Not Purchased"],
            "Sessions": [total_purchases, total_non_purchases]
        })

        render_purchase_donut(total_purchases, total_non_purchases)

    with right:
        st.subheader("Customer Device Distribution")

        device_data = df["device_type"].value_counts()

        render_dark_bar_chart(device_data, ylabel="Sessions")

    st.divider()

    st.subheader("Business Insights")

    insight1, insight2 = st.columns(2)

    with insight1:
        st.info(
            f"Out of {total_records:,} total sessions, "
            f"{total_purchases:,} sessions resulted in a purchase."
        )

    with insight2:
        st.info(
            f"The overall purchase rate in the dataset is "
            f"{purchase_rate:.2f}%."
        )


# ==========================================
# PAGE 2: CUSTOMER ANALYTICS
# ==========================================

elif page == "Customer Analytics":

    st.markdown("## 📈 Customer Analytics")
    st.write("Explore customer preferences and shopping patterns.")

    
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("Device Type Distribution")

        device_data = df["device_type"].value_counts().sort_index()
        device_data.index = [
            f"Device Type {int(x)}" for x in device_data.index
        ]

        render_dark_bar_chart(device_data, ylabel="Sessions")

    with col2:
        st.subheader("Product Category Distribution")

        category_data = df["product_category"].value_counts().sort_index()
        category_data.index = [
            f"Category {int(x)}" for x in category_data.index
        ]

        render_dark_bar_chart(category_data, ylabel="Sessions")

    st.divider()

    col3, col4 = st.columns(2)

    with col3:
        st.subheader("Marketing Channel Distribution")

        channel_data = df["marketing_channel"].value_counts().sort_index()
        channel_data.index = [
            f"Channel {int(x)}" for x in channel_data.index
        ]

        render_dark_bar_chart(channel_data, ylabel="Sessions")

   
    with col4:
        st.subheader("Revenue Distribution")

        zero_revenue = (df["revenue"] == 0).sum()
        positive_revenue = df.loc[
            df["revenue"] > 0, "revenue"
        ]

        st.metric(
            "Sessions with Zero Revenue",
            f"{zero_revenue:,}"
        )

        fig, ax = plt.subplots(figsize=(8, 4))
        fig.patch.set_facecolor("#142f46")
        ax.hist(positive_revenue, bins=25, color="#67c7cb",
                edgecolor="#183b54", alpha=0.95)
        ax.set_title("Distribution of Positive Revenue")
        ax.set_xlabel("Revenue")
        ax.set_ylabel("Number of Sessions")
        style_dark_axis(ax)
        fig.tight_layout()
        st.pyplot(fig, use_container_width=True)
        plt.close(fig)


    st.divider()

    st.subheader("Customer Activity Summary")

    analytics_col1, analytics_col2 = st.columns(2)

    with analytics_col1:
        st.metric(
            "Unique Device Types",
            df["device_type"].nunique()
        )

    with analytics_col2:
        st.metric(
            "Product Categories",
            df["product_category"].nunique()
        )


# ==========================================
# PAGE 3: PURCHASE PREDICTION
# ==========================================

elif page == "Purchase Prediction":

    st.markdown("## 🧠 Customer Purchase Prediction")

    st.write(
        "Enter customer and shopping session details to estimate "
        "whether a customer who has added a product to the cart "
        "will complete the purchase."
    )

    if cart_df.empty:
        st.error("No cart sessions are available in the dataset.")
        st.stop()

    categorical_cols = [
        "device_type",
        "user_type",
        "marketing_channel",
        "product_category",
        "location",
        "visit_season"
    ]

    numerical_cols = [
        "unit_price",
        "quantity",
        "discount_percent",
        "discount_amount",
        "pages_viewed",
        "time_on_site_sec",
        "visit_day",
        "visit_month",
        "visit_weekday",
        "session_duration_bucket",
        "visit_year"
    ]

    feature_order = [
        "device_type",
        "user_type",
        "marketing_channel",
        "product_category",
        "unit_price",
        "quantity",
        "discount_percent",
        "discount_amount",
        "pages_viewed",
        "time_on_site_sec",
        "visit_day",
        "visit_month",
        "visit_weekday",
        "visit_season",
        "session_duration_bucket",
        "location",
        "visit_year"
    ]

    # Verify model features
    model_features = list(model.feature_names_in_)

    if feature_order != model_features:
        st.error(
            "Model and prediction form features do not match. "
            "Please check the feature order."
        )
        st.stop()

    st.success("Trained model loaded and feature order verified.")

    input_values = {}

    with st.form("purchase_prediction_form"):

        st.subheader("Customer Details")

        col1, col2 = st.columns(2)

        with col1:
            for feature in categorical_cols[:3]:

                options = sorted(
                    cart_df[feature].dropna().unique().tolist()
                )

                input_values[feature] = st.selectbox(
                    feature.replace("_", " ").title(),
                    options,
                    key=f"prediction_{feature}"
                )

        with col2:
            for feature in categorical_cols[3:]:

                options = sorted(
                    cart_df[feature].dropna().unique().tolist()
                )

                input_values[feature] = st.selectbox(
                    feature.replace("_", " ").title(),
                    options,
                    key=f"prediction_{feature}"
                )

        st.divider()
        st.subheader("Cart and Browsing Details")

        col1, col2 = st.columns(2)

        for index, feature in enumerate(numerical_cols):

            target_col = col1 if index % 2 == 0 else col2

            with target_col:

                if feature == "session_duration_bucket":

                    input_values[feature] = st.selectbox(
                        "Session Duration Bucket",
                        options=[0, 1, 2, 3],
                        key="prediction_session_duration"
                    )

                else:

                    minimum = float(cart_df[feature].min())
                    maximum = float(cart_df[feature].max())
                    default = float(cart_df[feature].median())

                    input_values[feature] = st.number_input(
                        feature.replace("_", " ").title(),
                        min_value=minimum,
                        max_value=maximum,
                        value=default,
                        key=f"prediction_{feature}"
                    )

        submitted = st.form_submit_button(
            "🔍 Predict Purchase",
            use_container_width=True
        )

    if submitted:

        input_df = pd.DataFrame(
            [[input_values[col] for col in feature_order]],
            columns=feature_order
        )

        prediction = model.predict(input_df)[0]

        probability = model.predict_proba(input_df)[0][1]

        st.divider()
        st.subheader("📊 Prediction Result")

        result_col1, result_col2 = st.columns(2)

        with result_col1:

            if prediction == 1:
                st.success(
                    "Customer is likely to complete the purchase!"
                )
            else:
                st.warning(
                    "Customer is unlikely to complete the purchase."
                )

        with result_col2:

            st.metric(
                "Purchase Probability",
                f"{probability * 100:.2f}%"
            )

        st.progress(float(probability))

        st.caption(
            "This probability is the model's estimate for the "
            "entered customer session."
        )


# ==========================================
# PAGE 4: MODEL PERFORMANCE
# ==========================================

elif page == "Model Performance":

    st.markdown("## 🎯 Model Performance")

    st.write(
        "Evaluation results of the selected Logistic Regression "
        "model on the cart-based purchase prediction task."
    )

    st.info(
        "The model predicts purchase completion for sessions "
        "where a product has already been added to the cart."
    )

    st.subheader("Evaluation Metrics")

    metric1, metric2, metric3, metric4 = st.columns(4)

    metric1.metric("Accuracy", "53.85%")
    metric2.metric("Precision", "38.66%")
    metric3.metric("Recall", "55.39%")
    metric4.metric("F1-Score", "45.53%")

    st.divider()

    st.subheader("Model Comparison")

    comparison = pd.DataFrame({
        "Model": [
            "Logistic Regression",
            "Decision Tree",
            "Random Forest"
        ],
        "Accuracy": [53.85, 55.89, 59.40],
        "Precision": [38.66, 36.90, 38.32],
        "Recall": [55.39, 37.49, 27.16],
        "F1-Score": [45.53, 37.19, 31.79]
    })

    st.dataframe(
        comparison,
        use_container_width=True,
        hide_index=True
    )

    st.subheader("F1-Score Comparison")

    f1_chart = comparison.set_index("Model")[["F1-Score"]]

    render_dark_bar_chart(f1_chart["F1-Score"], ylabel="F1-Score (%)")

    st.divider()

    st.subheader("Model Interpretation")

    st.write("""
    - **Accuracy:** Percentage of total predictions that were correct.
    - **Precision:** How many predicted purchases were actually purchases.
    - **Recall:** How many actual purchases were correctly identified.
    - **F1-Score:** Balance between precision and recall.

    Logistic Regression was selected because it achieved the highest
    F1-score among the three evaluated models in this experiment.
    """)

    st.warning(
        "The model's performance is moderate. These results should "
        "be presented honestly as experimental evaluation results, "
        "not as guaranteed real-world prediction accuracy."
    )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "E-Commerce Customer Behavior Prediction System | "
    "Machine Learning Project"
)

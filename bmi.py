import streamlit as st
import pandas as pd
import plotly.graph_objects as go
from datetime import datetime

# ============================================
# PAGE CONFIGURATION (MUST BE FIRST!)
# ============================================
st.set_page_config(
    page_title="BMI Calculator",
    page_icon="💪",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================
# CUSTOM CSS STYLING
# ============================================
st.markdown("""
    <style>
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .bmi-card {
        background-color: white;
        padding: 30px;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0,0,0,0.2);
        text-align: center;
    }
    .bmi-value {
        font-size: 72px;
        font-weight: bold;
        color: #667eea;
        margin: 20px 0;
    }
    .category-badge {
        display: inline-block;
        padding: 10px 30px;
        border-radius: 25px;
        font-size: 20px;
        font-weight: bold;
        margin: 10px 0;
    }
    .stButton>button {
        width: 100%;
        border-radius: 10px;
        height: 50px;
        font-size: 18px;
        font-weight: bold;
    }
    .info-box {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        border-left: 5px solid #667eea;
        margin: 10px 0;
    }
    </style>
""", unsafe_allow_html=True)

# ============================================
# SESSION STATE INITIALIZATION
# ============================================
if 'bmi_history' not in st.session_state:
    st.session_state.bmi_history = []

if 'calculation_count' not in st.session_state:
    st.session_state.calculation_count = 0

# ============================================
# HELPER FUNCTIONS
# ============================================
def calculate_bmi(weight, height, unit_system):
    """Calculate BMI based on weight, height, and unit system"""
    if unit_system == "Metric":
        height_in_meters = height / 100
        bmi = weight / (height_in_meters ** 2)
    else:
        bmi = (weight / (height ** 2)) * 703
    return round(bmi, 1)

def get_bmi_category(bmi):
    """Determine BMI category and assign color"""
    if bmi < 18.5:
        return "Underweight", "#3498db", "⚠️"
    elif 18.5 <= bmi < 25:
        return "Normal Weight", "#2ecc71", "✅"
    elif 25 <= bmi < 30:
        return "Overweight", "#f39c12", "⚠️"
    else:
        return "Obese", "#e74c3c", "🔴"

def get_health_recommendations(bmi, category):
    """Provide personalized health recommendations"""
    recommendations = {
        "Underweight": [
            "📈 Increase caloric intake with nutrient-rich foods",
            "💪 Focus on strength training exercises",
            "🥗 Eat more frequent, smaller meals throughout the day",
            "👨‍⚕️ Consult a nutritionist for a meal plan",
            "🏋️ Include protein-rich foods in your diet"
        ],
        "Normal Weight": [
            "✅ Great! Maintain your current healthy lifestyle",
            "🏃 Continue regular physical activity (150 min/week)",
            "🥗 Keep eating a balanced diet",
            "💧 Stay hydrated - drink 8 glasses of water daily",
            "😴 Ensure 7-8 hours of quality sleep"
        ],
        "Overweight": [
            "🏃 Increase physical activity to 300 min/week",
            "🥗 Focus on portion control and balanced meals",
            "🚫 Reduce intake of processed foods and sugar",
            "📊 Track your calorie intake",
            "👨‍⚕️ Consider consulting a healthcare professional"
        ],
        "Obese": [
            "👨‍⚕️ Consult a healthcare provider for a personalized plan",
            "🏃 Start with low-impact exercises like walking",
            "🥗 Adopt a sustainable, calorie-controlled diet",
            "📊 Monitor your progress regularly",
            "🧘 Consider stress management techniques",
            "💊 Discuss medical options with your doctor if needed"
        ]
    }
    return recommendations.get(category, [])

def create_bmi_gauge(bmi):
    """Create an interactive BMI gauge chart"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = bmi,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "BMI Value", 'font': {'size': 24}},
        gauge = {
            'axis': {'range': [None, 40], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "darkblue"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 18.5], 'color': '#3498db'},
                {'range': [18.5, 25], 'color': '#2ecc71'},
                {'range': [25, 30], 'color': '#f39c12'},
                {'range': [30, 40], 'color': '#e74c3c'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': bmi
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        margin=dict(l=20, r=20, t=50, b=20),
        paper_bgcolor="white",
        font={'color': "darkblue", 'family': "Arial"}
    )
    
    return fig

def add_to_history(name, bmi, category, weight, height):
    """Add calculation to history"""
    history_entry = {
        'Date': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'Name': name,
        'BMI': bmi,
        'Category': category,
        'Weight': weight,
        'Height': height
    }
    st.session_state.bmi_history.append(history_entry)
    st.session_state.calculation_count += 1

# ============================================
# MAIN APP HEADER
# ============================================
st.markdown("""
    <h1 style='text-align: center; color: white; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);'>
        💪 BMI CALCULATOR & HEALTH DASHBOARD
    </h1>
    <p style='text-align: center; color: white; font-size: 18px;'>
        Track your Body Mass Index and get personalized health recommendations
    </p>
    <hr style='border: 2px solid white; margin: 20px 0;'>
""", unsafe_allow_html=True)

# ============================================
# SIDEBAR
# ============================================
with st.sidebar:
    st.header("ℹ️ About BMI")
    
    st.info("""
    **Body Mass Index (BMI)** is a measure of body fat based on height and weight.
    
    **Formula:**
    - Metric: BMI = kg/m²
    - Imperial: BMI = (lbs/inches²) × 703
    """)
    
    st.markdown("### 📊 BMI Categories")
    st.markdown("""
    - 🔵 **Underweight**: < 18.5
    - 🟢 **Normal**: 18.5 - 24.9
    - 🟡 **Overweight**: 25 - 29.9
    - 🔴 **Obese**: ≥ 30
    """)
    
    st.warning("⚠️ BMI is a screening tool. Consult healthcare professionals for accurate health assessment.")
    
    if st.session_state.calculation_count > 0:
        st.success(f"📊 Total Calculations: {st.session_state.calculation_count}")

# ============================================
# MAIN CONTENT - TWO COLUMNS
# ============================================
col1, col2 = st.columns([1, 1], gap="large")

# ============================================
# LEFT COLUMN - INPUT SECTION
# ============================================
with col1:
    st.markdown("""
        <div style='background-color: white; padding: 30px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);'>
            <h2 style='color: #667eea; margin-top: 0;'>📝 Enter Your Details</h2>
        </div>
    """, unsafe_allow_html=True)
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Name input
    name = st.text_input(
        "👤 Your Name",
        placeholder="Enter your name",
        help="Your name will be saved in the history"
    )
    
    # Unit system selection
    unit_system = st.radio(
        "📏 Unit System",
        options=["Metric", "Imperial"],
        horizontal=True,
        help="Choose between Metric (kg, cm) or Imperial (lbs, inches)"
    )
    
    # Age and Gender in two columns
    subcol1, subcol2 = st.columns(2)
    
    with subcol1:
        age = st.slider(
            "🎂 Age",
            min_value=2,
            max_value=120,
            value=25,
            step=1,
            help="Your age in years"
        )
    
    with subcol2:
        gender = st.radio(
            "⚧ Gender",
            options=["Male", "Female"],
            help="Select your gender"
        )
    
    # Height input
    if unit_system == "Metric":
        height = st.slider(
            "📏 Height (cm)",
            min_value=50,
            max_value=250,
            value=170,
            step=1,
            help="Your height in centimeters"
        )
        height_display = f"{height} cm"
    else:
        height = st.slider(
            "📏 Height (inches)",
            min_value=20,
            max_value=100,
            value=67,
            step=1,
            help="Your height in inches"
        )
        height_display = f"{height} inches ({height//12}'{height%12}\")"
    
    # Weight input
    if unit_system == "Metric":
        weight = st.slider(
            "⚖️ Weight (kg)",
            min_value=10,
            max_value=300,
            value=70,
            step=1,
            help="Your weight in kilograms"
        )
        weight_display = f"{weight} kg"
    else:
        weight = st.slider(
            "⚖️ Weight (lbs)",
            min_value=20,
            max_value=660,
            value=154,
            step=1,
            help="Your weight in pounds"
        )
        weight_display = f"{weight} lbs"
    
    st.markdown("<br>", unsafe_allow_html=True)
    
    # Calculate button
    calculate_btn = st.button("🧮 Calculate BMI", type="primary", use_container_width=True)

# ============================================
# RIGHT COLUMN - RESULTS SECTION
# ============================================
with col2:
    if calculate_btn:
        if not name:
            st.error("⚠️ Please enter your name!")
        elif height == 0 or weight == 0:
            st.error("⚠️ Height and weight must be greater than zero!")
        else:
            # Calculate BMI
            bmi = calculate_bmi(weight, height, unit_system)
            category, color, emoji = get_bmi_category(bmi)
            recommendations = get_health_recommendations(bmi, category)
            
            # Add to history
            add_to_history(name, bmi, category, weight_display, height_display)
            
            # Display BMI Result Card
            st.markdown(f"""
                <div class='bmi-card'>
                    <h3 style='color: #666; margin-top: 0;'>YOUR BMI RESULT</h3>
                    <div class='bmi-value' style='color: {color};'>{bmi}</div>
                    <div class='category-badge' style='background-color: {color}; color: white;'>
                        {emoji} {category.upper()}
                    </div>
                    <p style='color: #666; margin-top: 20px;'>
                        <strong>Name:</strong> {name}<br>
                        <strong>Age:</strong> {age} years | <strong>Gender:</strong> {gender}<br>
                        <strong>Height:</strong> {height_display} | <strong>Weight:</strong> {weight_display}
                    </p>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display BMI Gauge
            st.plotly_chart(create_bmi_gauge(bmi), use_container_width=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            # Display Health Recommendations
            st.markdown(f"""
                <div style='background-color: white; padding: 20px; border-radius: 15px; box-shadow: 0 5px 15px rgba(0,0,0,0.2);'>
                    <h3 style='color: {color}; margin-top: 0;'>💡 Personalized Health Recommendations</h3>
                </div>
            """, unsafe_allow_html=True)
            
            st.markdown("<br>", unsafe_allow_html=True)
            
            for rec in recommendations:
                st.markdown(f"""
                    <div class='info-box'>
                        {rec}
                    </div>
                """, unsafe_allow_html=True)
            
            # Success message
            st.success("✅ BMI calculated and saved to history!")
    else:
        # Placeholder
        st.markdown("""
            <div class='bmi-card'>
                <h3 style='color: #999;'>👈 Enter your details and click Calculate</h3>
                <div style='font-size: 100px; color: #ddd; margin: 40px 0;'>💪</div>
                <p style='color: #999;'>Your BMI result will appear here</p>
            </div>
        """, unsafe_allow_html=True)

# ============================================
# BMI HISTORY SECTION
# ============================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<hr style='border: 2px solid white;'>", unsafe_allow_html=True)
st.markdown("<h2 style='color: white; text-align: center;'>📊 BMI History</h2>", unsafe_allow_html=True)

if len(st.session_state.bmi_history) > 0:
    # Create DataFrame
    history_df = pd.DataFrame(st.session_state.bmi_history)
    
    # Display table
    with st.expander("📋 View Full History", expanded=True):
        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )
    
    # Trend chart
    if len(st.session_state.bmi_history) > 1:
        st.markdown("### 📈 BMI Trend")
        
        fig_trend = go.Figure()
        fig_trend.add_trace(go.Scatter(
            x=list(range(len(st.session_state.bmi_history))),
            y=[entry['BMI'] for entry in st.session_state.bmi_history],
            mode='lines+markers',
            name='BMI',
            line=dict(color='#667eea', width=3),
            marker=dict(size=10)
        ))
        
        # Reference lines
        fig_trend.add_hline(y=18.5, line_dash="dash", line_color="#3498db", annotation_text="Underweight")
        fig_trend.add_hline(y=25, line_dash="dash", line_color="#2ecc71", annotation_text="Normal")
        fig_trend.add_hline(y=30, line_dash="dash", line_color="#f39c12", annotation_text="Overweight")
        
        fig_trend.update_layout(
            xaxis_title="Calculation Number",
            yaxis_title="BMI Value",
            height=400,
            template="plotly_white",
            hovermode='x unified'
        )
        
        st.plotly_chart(fig_trend, use_container_width=True)
    
    # Buttons
    col1, col2, col3 = st.columns([1, 1, 1])
    
    with col2:
        csv_data = history_df.to_csv(index=False)
        st.download_button(
            label="📥 Download History (CSV)",
            data=csv_data,
            file_name=f"bmi_history_{datetime.now().strftime('%Y%m%d')}.csv",
            mime="text/csv",
            use_container_width=True
        )
    
    with col3:
        if st.button("🗑️ Clear History", use_container_width=True):
            st.session_state.bmi_history = []
            st.session_state.calculation_count = 0
            st.rerun()
else:
    st.info("📝 No calculations yet. Calculate your BMI to start tracking!")

# ============================================
# FOOTER
# ============================================
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("<hr style='border: 1px solid white;'>", unsafe_allow_html=True)
st.markdown("""
    <div style='text-align: center; color: white; padding: 20px;'>
        <p style='font-size: 16px;'>💪 BMI Calculator & Health Dashboard v2.0</p>
        <p>Built with ❤️ using Streamlit | For educational purposes only</p>
        <p style='font-size: 12px;'>⚕️ Always consult healthcare professionals for medical advice</p>
    </div>
""", unsafe_allow_html=True)
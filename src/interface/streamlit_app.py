#!/usr/bin/env python3
"""
Car Troubleshooter - Web Interface
Beautiful UI for Hybrid Expert System
"""

import streamlit as st
import sys
import os
import pandas as pd
import plotly.graph_objects as go

# Add parent to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from integration.hybrid_engine import HybridCarTroubleshooter

# Page config
st.set_page_config(
    page_title="Car Troubleshooter",
    page_icon="🚗",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .diagnosis-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
    }
    .stButton>button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        padding: 0.5rem 2rem;
        border-radius: 25px;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'engine' not in st.session_state:
    st.session_state.engine = HybridCarTroubleshooter()
if 'diagnosis' not in st.session_state:
    st.session_state.diagnosis = None

# Header
st.markdown("""
<div class="main-header">
    <h1>🚗 Car Troubleshooter Expert System</h1>
    <p>Hybrid AI: Machine Learning + Prolog Expert System</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.title("⚙️ Controls")
    
    diagnosis_mode = st.selectbox(
        "Diagnosis Mode",
        ["weighted", "ensemble", "ml", "expert"],
        format_func=lambda x: {
            "weighted": "🎯 Weighted (40% ML + 60% Expert)",
            "ensemble": "🤖 Ensemble (ML if confident)",
            "ml": "💻 Machine Learning Only",
            "expert": "🧠 Expert System Only"
        }[x]
    )
    
    st.divider()
    
    if st.button("🔄 Reset System", use_container_width=True):
        st.session_state.engine.reset()
        st.session_state.diagnosis = None
        st.rerun()
    
    st.divider()
    
    st.info("💡 **Tip:** Select symptoms your car is experiencing. The system combines ML predictions with expert rules for accurate diagnosis.")

# Main content
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("🔍 Select Symptoms")
    
    # Symptom categories
    electrical = st.expander("⚡ Electrical System", expanded=True)
    with electrical:
        no_lights = st.checkbox("❌ No lights")
        dim_lights = st.checkbox("🔆 Dim lights")
        no_crank = st.checkbox("🔇 No crank/start")
        click_sound = st.checkbox("🔊 Clicking sound")
        battery_warning = st.checkbox("⚠️ Battery warning light")
        slow_crank = st.checkbox("🐌 Slow crank")
    
    engine = st.expander("🔧 Engine Problems", expanded=True)
    with engine:
        cranks_no_start = st.checkbox("🔄 Cranks but no start")
        misfires = st.checkbox("💥 Engine misfires")
        rough_idle = st.checkbox("📳 Rough idle")
        hissing_sound = st.checkbox("🔊 Hissing sound")
    
    cooling = st.expander("🌡️ Cooling System", expanded=True)
    with cooling:
        overheating = st.checkbox("🌡️ Engine overheating")
        steam_from_hood = st.checkbox("💨 Steam from hood")
    
    # Collect symptoms
    symptoms = []
    if no_lights: symptoms.append('no_lights')
    if dim_lights: symptoms.append('dim_lights')
    if no_crank: symptoms.append('no_crank')
    if click_sound: symptoms.append('click_sound')
    if battery_warning: symptoms.append('battery_warning')
    if slow_crank: symptoms.append('slow_crank')
    if cranks_no_start: symptoms.append('cranks_no_start')
    if misfires: symptoms.append('misfires')
    if rough_idle: symptoms.append('rough_idle')
    if hissing_sound: symptoms.append('hissing_sound')
    if overheating: symptoms.append('overheating')
    if steam_from_hood: symptoms.append('steam_from_hood')
    
    if st.button("🔍 Diagnose Now", use_container_width=True, type="primary"):
        if symptoms:
            # Clear previous symptoms
            st.session_state.engine.reset()
            # Add new symptoms
            for symptom in symptoms:
                st.session_state.engine.add_symptom(symptom)
            # Run diagnosis
            st.session_state.diagnosis = st.session_state.engine.hybrid_diagnose(mode=diagnosis_mode)
        else:
            st.warning("Please select at least one symptom")

with col2:
    st.subheader("📋 Diagnosis Results")
    
    if st.session_state.diagnosis:
        diag = st.session_state.diagnosis
        
        # Confidence color
        conf = diag['confidence']
        if conf > 70:
            conf_color = "🟢"
        elif conf > 40:
            conf_color = "🟡"
        else:
            conf_color = "🔴"
        
        # Display diagnosis card
        st.markdown(f"""
        <div class="diagnosis-card">
            <h2 style="margin:0">🎯 Diagnosis</h2>
            <h1 style="margin:0; font-size:2rem">{diag['fault'].replace('_', ' ').upper()}</h1>
            <hr>
            <p>{conf_color} Confidence: {conf:.1f}%</p>
            <p>🧠 Method: {diag.get('method', 'Hybrid')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Gauge chart
        fig = go.Figure(go.Indicator(
            mode = "gauge+number",
            value = conf,
            title = {'text': "Confidence Level"},
            domain = {'x': [0, 1], 'y': [0, 1]},
            gauge = {
                'axis': {'range': [None, 100]},
                'bar': {'color': "#667eea"},
                'steps': [
                    {'range': [0, 40], 'color': "#ffcccc"},
                    {'range': [40, 70], 'color': "#ffffcc"},
                    {'range': [70, 100], 'color': "#ccffcc"}
                ]
            }
        ))
        fig.update_layout(height=300, margin=dict(l=20, r=20, t=40, b=20))
        st.plotly_chart(fig, use_container_width=True)
        
        # Recommended actions
        st.subheader("🔧 Recommended Actions")
        
        actions = {
            'dead_battery': [
                "🔋 Check battery terminals for corrosion",
                "📊 Test battery voltage (should be 12.6V)",
                "🔌 Try jump starting the car",
                "🔄 Replace battery if >3 years old"
            ],
            'bad_alternator': [
                "⚡ Test alternator output (13.8-14.5V while running)",
                "🔧 Check alternator belt tension",
                "🔌 Inspect wiring connections",
                "🔄 Replace alternator if output low"
            ],
            'bad_starter': [
                "🔨 Tap starter with hammer (temporary fix)",
                "🔌 Check starter relay and fuse",
                "📊 Test starter with multimeter",
                "🔄 Replace starter if faulty"
            ],
            'no_fuel': [
                "👂 Listen for fuel pump whine (key ON)",
                "🔌 Check fuel pump relay and fuse",
                "📊 Test fuel pressure with gauge",
                "🔄 Replace fuel filter if clogged"
            ],
            'spark_plugs_failed': [
                "🔧 Inspect spark plugs for wear or fouling",
                "📏 Check spark plug gap",
                "🔄 Replace spark plugs if worn",
                "🔌 Check spark plug wires"
            ],
            'overheating': [
                "🌡️ Check coolant level",
                "🔍 Inspect for leaks in cooling system",
                "🌊 Check radiator and hoses",
                "🔧 Test thermostat operation"
            ]
        }
        
        fault = diag['fault']
        if fault in actions:
            for action in actions[fault]:
                st.write(action)
        else:
            st.write("📞 Consult a professional mechanic for detailed diagnosis")
    else:
        st.info("👈 Select symptoms and click 'Diagnose Now' to start")

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: gray; padding: 1rem;">
    Car Troubleshooter Expert System | Hybrid AI (ML + Prolog) | Built with Streamlit
</div>
""", unsafe_allow_html=True)

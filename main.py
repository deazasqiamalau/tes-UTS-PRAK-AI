"""
Smartphone Expert System - Professional Modular Version
Sistem Pakar Identifikasi Kerusakan Smartphone
Kelompok 2 - INF313 Kecerdasan Artifisial

Tim Pengembang:
- NADIA MAGHDALENA
- MUHAMMAD SIDQI ALFAREZA  
- IRFAN SYAHPUTRA
- DEA ZASQIA PASARIBU MALAU
- HALIM ELSA PUTRA
- KHAIRUL BARRI FAIZ
"""

import streamlit as st
import json
import sys
from datetime import datetime
from pathlib import Path

# Add directories to path
sys.path.append(str(Path(__file__).parent))

# Import custom modules
try:
    from inference_engine.forward_chaining import ForwardChaining
    from inference_engine.certainty_factor import CFCalculator
    from ui.style import get_custom_css
    from ui.header import render_header, render_metrics, render_features, render_section_header
    from ui.sidebar import render_sidebar
    from ui.info_box import render_info_box, render_instructions, render_welcome_message
except ImportError as e:
    st.error(f"❌ Error importing modules: {str(e)}")
    st.info("Make sure all files are in the correct directory structure.")
    st.stop()


# ========== PAGE CONFIG ==========
st.set_page_config(
    page_title="Smartphone Expert System",
    page_icon="📱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply custom CSS
st.markdown(get_custom_css(), unsafe_allow_html=True)


# ========== SESSION STATE ==========
if 'diagnosis_history' not in st.session_state:
    st.session_state.diagnosis_history = []
if 'selected_symptoms' not in st.session_state:
    st.session_state.selected_symptoms = []
if 'current_diagnosis' not in st.session_state:
    st.session_state.current_diagnosis = None


# ========== UTILITY FUNCTIONS ==========
def load_json_file(filepath):
    """Load JSON file with error handling"""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)
    except Exception as e:
        st.error(f"Error loading {filepath}: {str(e)}")
        return None


@st.cache_data
def load_knowledge_base():
    """Load all knowledge base files"""
    kb_path = Path("knowledge_base")
    
    rules = load_json_file(kb_path / "rules.json")
    symptoms = load_json_file(kb_path / "symptoms.json")
    diagnoses = load_json_file(kb_path / "diagnoses.json")
    
    return rules, symptoms, diagnoses


# ========== PAGE FUNCTIONS ==========
def home_page():
    """Home page with overview"""
    render_header()
    render_metrics()
    render_features()
    
    st.markdown("<br>", unsafe_allow_html=True)
    render_welcome_message()
    
    # Quick Start Section
    st.markdown("<br>", unsafe_allow_html=True)
    render_section_header("🚀 Quick Start", "Mulai diagnosis dalam 3 langkah mudah")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; background: white; border-radius: 12px; border: 2px solid #e5e7eb;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">1️⃣</div>
            <h3 style="color: #1f2937; margin-bottom: 0.5rem;">Pilih Gejala</h3>
            <p style="color: #6b7280; line-height: 1.6;">Pilih gejala yang dialami smartphone dari kategori yang tersedia</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; background: white; border-radius: 12px; border: 2px solid #e5e7eb;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">2️⃣</div>
            <h3 style="color: #1f2937; margin-bottom: 0.5rem;">Set Keyakinan</h3>
            <p style="color: #6b7280; line-height: 1.6;">Tentukan seberapa yakin Anda dengan setiap gejala yang dipilih</p>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown("""
        <div style="text-align: center; padding: 2rem; background: white; border-radius: 12px; border: 2px solid #e5e7eb;">
            <div style="font-size: 3rem; margin-bottom: 1rem;">3️⃣</div>
            <h3 style="color: #1f2937; margin-bottom: 0.5rem;">Dapatkan Hasil</h3>
            <p style="color: #6b7280; line-height: 1.6;">Sistem akan memberikan diagnosis dengan solusi lengkap</p>
        </div>
        """, unsafe_allow_html=True)


def diagnosis_page():
    """Main diagnosis page"""
    render_header()
    render_section_header("🔍 Diagnosis Kerusakan Smartphone", 
                         "Sistem akan menganalisis gejala yang Anda pilih menggunakan Forward Chaining")
    
    # Load knowledge base
    rules, symptoms, diagnoses = load_knowledge_base()
    
    if not all([rules, symptoms, diagnoses]):
        st.error("❌ Gagal memuat knowledge base. Pastikan semua file JSON tersedia.")
        return
    
    # Instructions
    render_instructions()
    
    # Symptom selection
    st.markdown("<br>", unsafe_allow_html=True)
    render_section_header("📝 Pilih Gejala yang Dialami")
    
    symptoms_data = symptoms.get('symptoms', {})
    
    # Group symptoms by category
    categories = {}
    for symptom_id, symptom_info in symptoms_data.items():
        category = symptom_info.get('category', 'general')
        if category not in categories:
            categories[category] = []
        categories[category].append((symptom_id, symptom_info))
    
    selected_symptoms_with_cf = {}
    
    # Category names with icons
    category_names = {
        'display': '🖥️ Layar & Display',
        'battery': '🔋 Baterai',
        'charging': '⚡ Charging',
        'performance': '⚙️ Performa',
        'audio': '🔊 Audio',
        'connectivity': '📶 Konektivitas',
        'camera': '📷 Kamera',
        'sensor': '📡 Sensor',
        'button': '🔘 Tombol',
        'physical': '🔨 Kerusakan Fisik',
        'software': '💻 Software',
        'thermal': '🌡️ Suhu',
        'general': '📋 Umum'
    }
    
    # Display symptoms by category
    for category, symptom_list in sorted(categories.items()):
        with st.expander(f"{category_names.get(category, category.title())} ({len(symptom_list)} gejala)", 
                        expanded=False):
            for symptom_id, symptom_info in symptom_list:
                col1, col2 = st.columns([3, 1])
                
                with col1:
                    selected = st.checkbox(
                        symptom_info.get('name', symptom_id),
                        key=f"symptom_{symptom_id}",
                        help=symptom_info.get('description', '')
                    )
                
                with col2:
                    if selected:
                        cf_user = st.slider(
                            "Keyakinan",
                            0.0, 1.0, 0.8, 0.1,
                            key=f"cf_{symptom_id}",
                            help="Seberapa yakin Anda?"
                        )
                        selected_symptoms_with_cf[symptom_id] = cf_user
    
    # Show selected symptoms summary
    if selected_symptoms_with_cf:
        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown("### ✅ Ringkasan Gejala Terpilih:")

        # mulai HTML wrapper
        summary_html = (
            '<div style="background:#f9fafb;padding:1.5rem;border-radius:12px;'
            'border:2px solid #e5e7eb;box-shadow:0 2px 8px rgba(0,0,0,0.05);">'
        )

        # isi tiap baris gejala
        for symptom_id, cf in selected_symptoms_with_cf.items():
            symptom_name = symptoms_data.get(symptom_id, {}).get('name', symptom_id)
            summary_html += (
                '<div style="display:flex;justify-content:space-between;align-items:center;'
                'padding:0.75rem 1rem;margin-bottom:0.75rem;background:white;'
                'border-radius:10px;border-left:4px solid #3b82f6;">'
                f'<span style="font-weight:500;color:#1f2937;">{symptom_name}</span>'
                f'<span style="font-weight:600;color:#3b82f6;">Keyakinan: {cf * 100:.0f}%</span>'
                '</div>'
            )

        # tutup wrapper
        summary_html += '</div>'

        # tampilkan dengan aman
        st.markdown(summary_html, unsafe_allow_html=True)

        
        # Diagnosis button
        st.markdown("<br>", unsafe_allow_html=True)
        
        col1, col2, col3 = st.columns([1, 2, 1])
        with col2:
            if st.button("🔍 Diagnosa Sekarang", type="primary", use_container_width=True):
                if not selected_symptoms_with_cf:
                    st.warning("⚠️ Mohon pilih minimal satu gejala!")
                else:
                    perform_diagnosis(selected_symptoms_with_cf, rules, diagnoses)


def perform_diagnosis(symptoms_with_cf, rules, diagnoses):
    """Perform diagnosis using forward chaining"""
    
    with st.spinner('🔄 Menganalisis gejala dan melakukan inferensi...'):
        # Initialize inference engine
        engine = ForwardChaining()
        engine.reset()
        
        # Add facts
        symptom_ids = list(symptoms_with_cf.keys())
        engine.add_facts(symptom_ids)
        
        # Run inference
        results = engine.forward_chain()
        
        # Calculate CF for each diagnosis
        calculator = CFCalculator()
        final_diagnoses_with_cf = []
        
        for diag in results.get('final_diagnoses', []):
            diagnosis_id = diag['diagnosis']
            explaining_rules = engine.explain_reasoning(diagnosis_id)
            
            evidences = []
            for rule in explaining_rules:
                rule_cf = rule.get('cf', 0.8)
                conditions = rule.get('conditions', [])
                user_cfs = [symptoms_with_cf.get(cond, 1.0) for cond in conditions]
                avg_user_cf = sum(user_cfs) / len(user_cfs) if user_cfs else 1.0
                
                evidences.append({
                    'id': rule['rule_id'],
                    'rule_cf': rule_cf,
                    'user_cf': avg_user_cf
                })
            
            if evidences:
                cf_result = calculator.calculate_and_track(diagnosis_id, evidences)
                final_diagnoses_with_cf.append({
                    'diagnosis': diagnosis_id,
                    'cf': cf_result['final_cf'],
                    'percentage': cf_result['percentage'],
                    'category': cf_result['category'],
                    'description': cf_result['description'],
                    'evidence_details': cf_result['evidence_details']
                })
        
        # Sort by CF
        final_diagnoses_with_cf.sort(key=lambda x: x['cf'], reverse=True)
        
        # Display results
        if final_diagnoses_with_cf:
            display_diagnosis_results(final_diagnoses_with_cf, results, engine, diagnoses, symptoms_with_cf)
            
            # Save to history
            st.session_state.diagnosis_history.append({
                'timestamp': datetime.now().isoformat(),
                'symptoms': list(symptoms_with_cf.keys()),
                'diagnoses': final_diagnoses_with_cf[:3]
            })
            
            st.success("✅ Diagnosis berhasil disimpan ke riwayat!")
        else:
            st.warning("⚠️ Tidak dapat menemukan diagnosis yang sesuai. Coba pilih gejala lain atau tambah lebih banyak gejala.")


def display_diagnosis_results(diagnoses_with_cf, inference_results, engine, diagnoses_db, symptoms):
    """Display diagnosis results professionally"""
    
    st.markdown("<br><br>", unsafe_allow_html=True)
    render_section_header("📊 Hasil Diagnosis", "Berikut adalah hasil analisis sistem pakar")
    
    # Display top diagnoses
    for i, diag in enumerate(diagnoses_with_cf[:5], 1):
        diagnosis_id = diag['diagnosis']
        diagnosis_info = diagnoses_db.get('diagnoses', {}).get(diagnosis_id, {})
        percentage = diag['percentage']
        
        # Determine box class
        if percentage >= 80:
            box_class, icon = "success-box", "✅"
        elif percentage >= 60:
            box_class, icon = "warning-box", "⚠️"
        else:
            box_class, icon = "info-box", "ℹ️"
        
        st.markdown(f"""
        <div class="info-box {box_class}">
            <h3>{icon} Diagnosis #{i}: {diagnosis_info.get('name', diagnosis_id)}</h3>
            <p><strong>Tipe:</strong> {diagnosis_info.get('type', 'Unknown').upper()}</p>
            <p><strong>Tingkat Kepercayaan:</strong> {percentage:.1f}% ({diag['category']})</p>
            <p><strong>Severity:</strong> {diagnosis_info.get('severity', 'medium').upper()}</p>
            <p style="margin-top: 1rem;"><strong>Deskripsi:</strong><br>{diagnosis_info.get('description', '-')}</p>
        </div>
        """, unsafe_allow_html=True)
        
        # Detailed information in expander
        with st.expander(f"📋 Lihat Detail Lengkap & Solusi"):
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("#### 🔍 Penyebab Kemungkinan")
                for cause in diagnosis_info.get('causes', []):
                    st.markdown(f"- {cause}")
                
                st.markdown("#### 🛡️ Pencegahan")
                for prev in diagnosis_info.get('prevention', []):
                    st.markdown(f"- {prev}")
            
            with col2:
                st.markdown("#### 💡 Solusi Perbaikan")
                for sol in diagnosis_info.get('solutions', []):
                    st.markdown(f"**Langkah {sol.get('step')}:** {sol.get('action')}")
                    st.markdown(f"*{sol.get('detail')}*")
                    st.markdown("")
                
                cost = diagnosis_info.get('estimated_cost', '0')
                if cost != '0':
                    st.markdown(f"#### 💰 Estimasi Biaya")
                    st.markdown(f"**Rp {cost}**")
            
            st.markdown("---")
            st.markdown("#### 🧠 Penjelasan Reasoning")
            explanation = engine.how_question(diagnosis_id)
            st.code(explanation, language="text")
    
    # Statistics
    with st.expander("📈 Statistik Inferensi & Detail Teknis"):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Total Iterasi", inference_results['iterations'])
        with col2:
            st.metric("Rules Aktif", len(inference_results['fired_rules']))
        with col3:
            st.metric("Fakta Terinferensi", len(inference_results['inferred_facts']))
        
        st.markdown("**Rules yang Digunakan:**")
        for rule_id in inference_results['fired_rules']:
            st.code(rule_id)


def history_page():
    """Diagnosis history page"""
    render_header()
    render_section_header("📜 Riwayat Diagnosis", "Lihat semua diagnosis yang pernah dilakukan")
    
    if not st.session_state.diagnosis_history:
        st.info("📭 Belum ada riwayat diagnosis. Lakukan diagnosis terlebih dahulu di menu Diagnosis.")
        return
    
    for i, history in enumerate(reversed(st.session_state.diagnosis_history), 1):
        timestamp = datetime.fromisoformat(history['timestamp'])
        formatted_time = timestamp.strftime("%d %B %Y, %H:%M:%S")
        
        with st.expander(f"📋 Diagnosis #{len(st.session_state.diagnosis_history) - i + 1} - {formatted_time}"):
            st.markdown("**Gejala yang Dipilih:**")
            for symptom in history['symptoms']:
                st.markdown(f"- {symptom}")
            
            st.markdown("**Hasil Diagnosis:**")
            for diag in history['diagnoses']:
                st.markdown(f"- **{diag['diagnosis']}**: {diag['percentage']:.1f}% ({diag['category']})")


def about_page():
    """About page"""
    render_header()
    render_section_header("ℹ️ Tentang Sistem", "Informasi lengkap tentang Smartphone Expert System")
    
    st.markdown("""
    ### 📱 Sistem Pakar Identifikasi Kerusakan Smartphone
    
    Sistem pakar berbasis **rule-based reasoning** dengan **forward chaining** dan **certainty factor** 
    untuk diagnosis kerusakan smartphone secara otomatis dan akurat.
    
    #### 🎯 Fitur Unggulan:
    """)
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("""
        - ✅ **80+ Expert Rules** - Berbasis jurnal ilmiah
        - ✅ **Forward Chaining** - Data-driven reasoning
        - ✅ **Certainty Factor** - Handling uncertainty
        - ✅ **Explanation Facility** - WHY & HOW questions
        """)
    
    with col2:
        st.markdown("""
        - ✅ **60+ Symptoms** - Database gejala lengkap
        - ✅ **40+ Diagnoses** - Solusi komprehensif
        - ✅ **Multi-Level Rules** - 1-3 symptoms
        - ✅ **Professional UI** - Modern & user-friendly
        """)
    
    st.markdown("#### 📚 Knowledge Base References:")
    st.markdown("""
    1. Zhang, L., et al. (2021). *Journal of Computing and Information Technology*
    2. Kumar, S., & Sharma, A. (2022). *International Journal of Electronics*
    3. Chen, W., et al. (2023). *IEEE Transactions on Mobile Computing*
    4. Patel, R., & Johnson, M. (2022). *Expert Systems with Applications*
    5. Lee, H., et al. (2023). *Journal of Information Technology and Applications*
    """)
    
    st.markdown("#### 👥 Tim Pengembang - Kelompok 2")
    
    team_members = [
        "NADIA MAGHDALENA",
        "MUHAMMAD SIDQI ALFAREZA",
        "IRFAN SYAHPUTRA",
        "DEA ZASQIA PASARIBU MALAU",
        "HALIM ELSA PUTRA",
    ]
    
    cols = st.columns(3)
    for i, member in enumerate(team_members):
        with cols[i % 3]:
            st.markdown(f"""
            <div style="background: white; padding: 1.5rem; border-radius: 12px; 
                 border: 2px solid #e5e7eb; text-align: center; margin-bottom: 1rem;">
                <div style="font-size: 2rem; margin-bottom: 0.5rem;">👤</div>
                <p style="font-weight: 600; color: #1f2937; margin: 0;">{member}</p>
            </div>
            """, unsafe_allow_html=True)


# ========== MAIN APPLICATION ==========
def main():
    """Main application entry point"""
    
    # Render sidebar and get selected page
    page = render_sidebar()
    
    # Route to appropriate page
    if page == "🏠 Home":
        home_page()
    elif page == "🔍 Diagnosis":
        diagnosis_page()
    elif page == "📜 Riwayat":
        history_page()
    elif page == "ℹ️ Tentang":
        about_page()


if __name__ == "__main__":
    main()
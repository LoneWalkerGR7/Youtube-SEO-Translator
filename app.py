import streamlit as st
import google.generativeai as genai
import os

st.set_page_config(page_title="Fishing SEO Multi-Translator", layout="wide")
st.title("🎣 Pro Fishing SEO Multi-Translator")

# Λήψη API Key από τα Secrets του Streamlit
api_key = st.secrets.get("GEMINI_API_KEY")

if api_key:
    try:
        genai.configure(api_key=api_key)
        
        # --- ΕΞΥΠΝΗ ΕΠΙΛΟΓΗ ΜΟΝΤΕΛΟΥ ΓΙΑ ΑΠΟΦΥΓΗ 404 ---
        available_models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        
        # Προτεραιότητα επιλογής
        if 'models/gemini-1.5-flash' in available_models:
            model_name = 'models/gemini-1.5-flash'
        elif 'models/gemini-pro' in available_models:
            model_name = 'models/gemini-pro'
        else:
            model_name = available_models[0]
            
        model = genai.GenerativeModel(model_name)
        
        source_text = st.text_area("Ελληνικό κείμενο (π.χ. περιγραφή προϊόντος):", height=150)
        target_langs = st.multiselect(
            "Επίλεξε έως 3 Γλώσσες:",
            ["Αγγλικά", "Γερμανικά", "Γαλλικά", "Ισπανικά", "Ιταλικά", "Τουρκικά", "Ρουμάνικα"],
            default=["Αγγλικά", "Γαλλικά", "Ισπανικά"],
            max_selections=3
        )
        keywords = st.text_input("Keywords (π.χ. Westin, Majorcraft, LRF):")

        if st.button("Μετάφραση σε όλες τις γλώσσες"):
            if source_text and target_langs:
                cols = st.columns(len(target_langs))
                for idx, lang in enumerate(target_langs):
                    with cols[idx]:
                        st.subheader(f"📍 {lang}")
                        status = st.empty()
                        status.info("⏳ Μεταφράζω...")
                        
                        prompt = f"""
                        Είσαι ένας παγκόσμιος Fishing SEO Expert. Μετάφρασε το παρακάτω κείμενο στα {lang}.
                        
                        ΟΔΗΓΙΕΣ:
                        1. Χρησιμοποίησε επαγγελματική ορολογία ψαρέματος (Majorcraft, LRF, Light Rock Fishing, Strikes κλπ).
                        2. ΜΗΝ μεταφράζεις τους τεχνικούς όρους που χρησιμοποιούνται διεθνώς.
                        3. Ενσωμάτωσε τα keywords: {keywords}.
                        4. Δώσε SEO Title και Meta Description.
                        
                        ΚΕΙΜΕΝΟ: {source_text}
                        """
                        try:
                            response = model.generate_content(prompt)
                            status.empty()
                            st.markdown(response.text)
                        except Exception as e:
                            status.error(f"Σφάλμα: {str(e)}")
            else:
                st.warning("Συμπλήρωσε κείμενο και γλώσσες.")
    except Exception as e:
        st.error(f"Σφάλμα σύνδεσης: {e}")
else:
    st.info("Το API Key δεν βρέθηκε στα Secrets. Παρακαλώ πρόσθεσέ το στα Advanced Settings του Streamlit.")

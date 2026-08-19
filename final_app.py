import streamlit as st

# 1. SETUP PAGE WITH CUSTOM CLIPCATURE LOGO BRANDING AESTHETICS
st.set_page_config(page_title="ClipCature™ Pro Studio", page_icon="🎨", layout="wide")

# App Main Brand Banner with Trademark Notice
st.markdown('<h1 style="color: #0D1B2A; text-align: center; font-family: sans-serif; font-weight: 800; margin-bottom: 2px;">ClipCature™</h1>', unsafe_allow_html=True)
st.markdown('<p style="color: #00B4D8; text-align: center; font-family: sans-serif; font-weight: 600; letter-spacing: 3px; margin-bottom: 20px; text-transform: uppercase;">— ART & AUTOMATION —</p>', unsafe_allow_html=True)

# 2. MAIN TWO COLUMN LAYOUT (Split Screen)
col_left, col_right = st.columns(2, gap="large")

with col_left:
    st.markdown("### 🛠️ Configuration Settings")
    
    target_event = st.selectbox("Target Event Selection:", [
        "Milestones Birthday Celebration",
        "Baby Shower Greetings",
        "Christmas and New Year",
        "Bridal Shower and Wedding Invitation",
        "Nuptial",
        "Valentines Day",
        "Graduation Day"
    ])
    
    theme = st.text_input("Etsy Niche Focus / Custom Collection Topic:", value="Vintage Storybook Animals")
    
    palette_choice = st.selectbox("Visual Color Scheme Presets:", [
        "Preset 1: Blush Pink, Soft Champagne Gold, & Crisp White", 
        "Preset 2: Eucalyptus Sage Green, Dusty Rose, & Warm Ivory", 
        "Preset 3: Deep Navy Blue, Metallic Gold Accent, & Midnight Cream", 
        "Preset 4: Sweet Lavender Purple, Pastel Apricot, & Buttercream Yellow",
        "Preset 5: Crimson Red, Emerald Green, & Snowy White (Christmas Vintage)",
        "Preset 6: Classic Terracotta, Muted Mustard, & Soft Sand Earth-tones",
        "Preset 7: Candy Hearts Pink, Bright Crimson, & Soft Vanilla (Valentine)",
        "Preset 8: Royal Blue, Metallic Silver, & Obsidian Black (Graduation Classic)",
        "Preset 9: Moody Burgundy, Vintage Copper, & Creamy Buttermilk",
        "Preset 10: Ocean Teal, Sunwashed Coral, & Warm Coastal Linen",
        "Custom Tailored Color Formulation Matrix (Manual Entry below)"
    ])
    
    custom_colors = st.text_input("Describe Your Custom Color Palette Layout:", value="Gold Filigree, Deep Plum, Emerald, and Pearl White")
    
    elements = st.selectbox("Number of Clipart Elements Included:", ["12 items", "24 items", "36 items", "50 items"])
    
    art_style = st.selectbox("Visual Style Medium Art Profile:", [
        "Minimalist Neutral Style",
        "Cottagecore Botanical Illustration Style",
        "Western Retro Nostalgia Aesthetic",
        "Dark Academia Moody Fine-Art Profile",
        "Classic Soft Pastel Watercolor", 
        "Vibrant Liquid Gouache", 
        "Detailed Fine-Art Oil Brushwork", 
        "Elegant Gold-Trimmed Inking"
    ])
    
    canvas_layout = st.selectbox("Border & Canvas Layout Matrix:", ["5 x 7 in - Portrait Invitation", "8 x 10 in - Wall Art Size", "12 x 12 in - Seamless Scrapbook Square"])
    frame_style = st.selectbox("Frame Edge Corner Configuration:", ["Scalloped Lace Trim", "Straight Clean Minimalism", "Ornate Baroque Cresting", "None"])
    cloud_link = st.text_input("Secure PNG Storage Asset Extraction Link:", value="https://google.com")
    
    st.markdown("<br>", unsafe_allow_html=True)
    st.write("**Asset Inventory To Generate (Select components to include):**")
    
    cb_col1, cb_col2 = st.columns(2)
    with cb_col1:
        create_clipart = st.checkbox("1. Standalone Clipart Characters", value=True)
        create_borders = st.checkbox("2. Seamless Border Linings", value=False)
        create_frames = st.checkbox("3. Decorative Framing Crests", value=True)
        create_backgrounds = st.checkbox("4. Seamless Digital Background Papers", value=False)
        create_wreaths = st.checkbox("5. Elegant Botanical Wreaths", value=False)
        create_bouquets = st.checkbox("6. Hand-Tied Flower Bouquets", value=False)
    with cb_col2:
        create_letters = st.checkbox("7. Ornate Watercolor Monogram Letters", value=False)
        create_numbers = st.checkbox("8. Decorated Milestone Age Numbers", value=False)
        create_patterns = st.checkbox("9. Repeating Surface Textile Patterns", value=False)
        create_tags = st.checkbox("10. Pre-made Printable Gift Label Tags", value=False)
        use_custom_asset = st.checkbox("11. Include Custom Tailored Asset Request", value=False)
        
    custom_asset_text = ""
    if use_custom_asset:
        custom_asset_text = st.text_input("Describe your custom asset type:", value="matching favor box template vectors")

with col_right:
    st.markdown("### 📋 CLIPCATURE™ STUDIO ENGINE")
    st.write("Click below to generate your production configurations.")
    
    if st.button("🚀 Complete My Collection", use_container_width=True):
        
        num_elements = "12"
        if elements:
            digits = [c for c in elements if c.isdigit()]
            if digits:
                num_elements = "".join(digits)
        
        asset_list = []
        if create_clipart: asset_list.append("standalone clipart characters")
        if create_borders: asset_list.append("seamless border linings")
        if create_frames: asset_list.append("decorative framing crests")
        if create_backgrounds: asset_list.append("seamless digital background papers")
        if create_wreaths: asset_list.append("elegant botanical wreaths")
        if create_bouquets: asset_list.append("hand-tied flower bouquets")
        if create_letters: asset_list.append("ornate watercolor monogram letters")
        if create_numbers: asset_list.append("decorated milestone age numbers")
        if create_patterns: asset_list.append("repeating surface textile patterns")
        if create_tags: asset_list.append("pre-made printable gift label tags")
        if use_custom_asset and custom_asset_text: asset_list.append(custom_asset_text)
        
        chosen_assets = ", ".join(asset_list) if asset_list else "design components"
        background_rule = "Every asset element must be completely isolated on a flat, solid, pure 100% white background canvas shield."
        color_directive = custom_colors if palette_choice == "Custom Tailored Color Formulation Matrix (Manual Entry below)" else palette_choice

        master_prompt = "Create the image:\n\nA master professional graphic designer bundle containing premium " + chosen_assets + " built for a targeting '" + str(target_event) + "' design campaign around the specific Etsy marketing topic niche: '" + str(theme).upper() + "'.\n\nThe production sheet must explicitly feature these separate individual elements: " + str(elements) + ".\nVisual Style Medium: Elegant hand-painted artistry matching a " + str(art_style) + ". High definition rendering, clean precise outlines, visible soft paper grain textures.\nColor Blueprint Directives: Strictly utilize a unified '" + str(color_directive) + "' color scheme layout for tight bundle cohesion.\nArrangement Template: Sized perfectly to fit a balanced " + str(canvas_layout) + " configuration sheet with a beautiful " + str(frame_style) + " edge finish.\n\nCRITICAL CANVAS BACKDROP INSTRUCTION: " + background_rule
        
        st.text_area("ClipCature™ Direct Engine Script Structure Configuration Matrix:", value=master_prompt, height=130)
        
        st.markdown("### 📄 Automated Customer Receipt Delivery text")
        delivery_doc_text = "--- CUSTOMER ACCESS CARD ---\nTHANK YOU FOR PURCHASING FROM CLIPCATURE™ STUDIOS!\n\nYour bespoke design asset package for the '" + str(theme).title() + "' collection targeted towards a " + str(target_event) + " is fully processed.\n👉 SECURE ACCESS LINK TO EXTRACT YOUR PNG FILES:\n" + str(cloud_link) + "\n\n--- SMALL BUSINESS COMMERCIAL USE LICENSE POLICY ---\nALLOWED: Personal crafting & printing physical items for commercial sale up to 500 copies.\nPROHIBITED: Re-selling or distributing these raw digital files on Etsy or Print-on-Demand platforms.\n\n© 2026 ClipCature™. All Rights Reserved."
        st.text_area("Etsy 'Thank You Note' Card Copy:", value=delivery_doc_text, height=110)
            
        st.markdown("### 📈 Etsy Marketing & SEO Package")
        seo_text = "PROPOSED TRENDING ETSY TITLE:\nWatercolor " + str(theme).title() + " Digital Bundle for " + str(target_event) + " - " + str(num_elements) + " Premium Digital PNG Assets for Party Invitations, Custom Printables, Commercial Use.\n\nTAGS (13 Search Terms):\nwatercolor clipart, invitation backdrop, " + str(theme).lower() + ", digital download, birthday clip art, printable graphics, invitation border, card design assets, craft supplies, printables kit, custom milestone card, holiday illustration, clipcature png"
        st.text_area("Ready-To-List Product Details", value=seo_text, height=110)

st.markdown("<br>", unsafe_allow_html=True)
if st.button("🔄 Start a New Garden", use_container_width=True):
    st.rerun()

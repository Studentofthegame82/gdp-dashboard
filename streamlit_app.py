# === app.py ===  (LIM INN ALT UNDER HER)
import streamlit as st
import numpy as np
import matplotlib.pyplot as plt

# === φ-GROK CORE ===
class PhiGROK:
    def __init__(self, order, chaos):
        self.O = order
        self.C = chaos
        self.history = []
    
    def ocr(self):
        return self.O / (self.O + self.C)
    
    def harmony_index(self):
        return abs(self.ocr() - 0.618)
    
    def step(self, step_size=0.005):
        ocr = self.ocr()
        if ocr > 0.618:
            self.C += step_size
        else:
            self.O += step_size
        self.history.append((self.O, self.C, self.harmony_index()))
    
    def tune(self, max_steps=618):
        for _ in range(max_steps):
            self.step()
            if self.harmony_index() < 0.001:
                break

# === STREAMLIT UI ===
st.set_page_config(page_title="φ-GROK", layout="centered")
st.title("🌿 φ-GROK v2.0 — World Harmony Engine")
st.markdown("**Tune *any* system to the Golden Ratio (OCR = 0.618)**")

col1, col2 = st.columns(2)

with col1:
    st.subheader("Input System")
    order = st.slider("Order (Structure, Rules)", 0.0, 1.0, 0.8, 0.01)
    chaos = st.slider("Chaos (Freedom, Creativity)", 0.0, 1.0, 0.4, 0.01)
    system_name = st.text_input("System Name", "Society")

with col2:
    st.subheader("Target")
    st.markdown("**Golden Balance:** OCR = 0.618  \n**Harmony Index (HI):** |OCR - 0.618|")

if st.button("Tune to φ-Harmony"):
    grok = PhiGROK(order, chaos)
    grok.tune()
    
    st.success(f"**{system_name} TUNED!**")
    st.metric("Final OCR", f"{grok.ocr():.6f}", delta=f"{grok.ocr() - 0.618:.6f}")
    st.metric("Harmony Index", f"{grok.harmony_index():.6f}", delta="→ 0.000")
    
    # === VISUALISERING ===
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))
    
    # Harmony Index over tid
    history = np.array(grok.history)
    ax1.plot(history[:, 2], label="HI", color="red", linewidth=2)
    ax1.axhline(0, color="gold", linestyle="--", linewidth=1.5)
    ax1.set_title("Harmony Index → 0", fontsize=12)
    ax1.set_xlabel("Steps")
    ax1.set_ylabel("HI")
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    
    # Fraktal φ-tre
    def draw_tree(ax, x, y, angle, length, ocr, depth=0):
        if depth > 5: return
        x2 = x + length * np.cos(angle)
        y2 = y + length * np.sin(angle)
        color = plt.cm.viridis(ocr)
        ax.plot([x, x2], [y, y2], color=color, lw=2.5 - depth*0.3)
        for a in [angle - 0.5, angle + 0.5]:
            draw_tree(ax, x2, y2, a, length*0.618, ocr, depth+1)
    
    ax2.set_aspect('equal')
    draw_tree(ax2, 0, 0, np.pi/2, 1, grok.ocr())
    ax2.axis('off')
    ax2.set_title(f"φ-Fractal: {system_name}", fontsize=12)
    
    st.pyplot(fig)

st.markdown("---")
st.caption("**φ-GROK v2.0** | Open Source | MIT License | [GitHub](https://github.com/phi-grok/world-engine)")

import math
import random
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Munenyasha's Scholarly Game Hub", page_icon="🎮", layout="centered")

# --- Custom CSS: Blending Dark Slate-Indigo Background + Red/Blue Buttons ---
st.markdown(
    """
    <style>
    [data-testid="stAppViewContainer"] {
        background: linear-gradient(160deg, #0F172A 0%, #1E1B4B 55%, #1E293B 100%) !important;
        color: #F1F5F9 !important;
    }
    [data-testid="stHeader"] {
        background: rgba(15, 23, 42, 0.75) !important;
        backdrop-filter: blur(8px);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #131C31 0%, #1A1738 100%) !important;
        border-right: 1px solid rgba(148, 163, 184, 0.18);
    }
    [data-testid="stAppViewContainer"] h1,
    [data-testid="stAppViewContainer"] h2,
    [data-testid="stAppViewContainer"] h3,
    [data-testid="stAppViewContainer"] p,
    [data-testid="stAppViewContainer"] label,
    [data-testid="stAppViewContainer"] .stCaption {
        color: #F1F5F9 !important;
    }
    .credit-box {
        text-align: center;
        padding: 10px 14px;
        border-radius: 10px;
        background: rgba(255, 255, 255, 0.07);
        border: 1px solid rgba(255, 215, 0, 0.28);
        font-weight: 600;
        color: #FDE68A !important;
        margin-bottom: 16px;
    }
    .lab-card {
        padding: 14px 16px;
        border-radius: 12px;
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(148, 163, 184, 0.25);
        margin: 10px 0 14px 0;
    }
    [data-testid="stMetric"] {
        background: rgba(255, 255, 255, 0.06);
        border: 1px solid rgba(148, 163, 184, 0.2);
        border-radius: 10px;
        padding: 10px 14px;
    }
    div[class*="st-key-submit_"] button {
        background-color: #1E88E5 !important;
        color: #FFFFFF !important;
        border: none !important;
        font-weight: bold !important;
        border-radius: 8px !important;
    }
    div[class*="st-key-submit_"] button:hover {
        background-color: #1565C0 !important;
        color: #FFFFFF !important;
    }
    div[class*="st-key-play_"] button {
        background-color: #E53935 !important;
        color: #FFFFFF !important;
        border: none !important;
        font-weight: bold !important;
        border-radius: 8px !important;
    }
    div[class*="st-key-play_"] button:hover {
        background-color: #B71C1C !important;
        color: #FFFFFF !important;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def play_congrats_video(winner_text="Congratulations! You Won!"):
    """Plays an animated HTML5 celebration video with stars and crackers."""
    html_code = f"""
    <div style="position:relative; width:100%; height:260px; background:radial-gradient(circle, #1a1a40, #09091a); border-radius:14px; overflow:hidden; box-shadow:0 6px 18px rgba(0,0,0,0.35);">
        <canvas id="celebCanvas" width="660" height="260" style="width:100%; height:100%;"></canvas>
        <div style="position:absolute; top:50%; left:50%; transform:translate(-50%, -50%); text-align:center; pointer-events:none; width:90%;">
            <div style="font-family:sans-serif; font-size:28px; font-weight:900; color:#FFD700; text-shadow:0 0 14px #ff6f00, 0 2px 4px #000;">
                🎉 {winner_text} 🎉
            </div>
            <div style="font-family:sans-serif; font-size:15px; color:#ffffff; margin-top:6px; letter-spacing:1px;">
                ⭐ Stars &amp; Crackers Celebration Video ⭐
            </div>
        </div>
    </div>
    <script>
        const canvas = document.getElementById('celebCanvas');
        const ctx = canvas.getContext('2d');
        const colors = ['#FFD700', '#FF3D00', '#00E5FF', '#FF4081', '#76FF03', '#FFFFFF', '#E040FB'];
        let particles = [];

        function spawnCracker(x, y) {{
            for (let i = 0; i < 42; i++) {{
                const angle = Math.random() * Math.PI * 2;
                const speed = 1.8 + Math.random() * 4.5;
                particles.push({{
                    x: x, y: y,
                    vx: Math.cos(angle) * speed, vy: Math.sin(angle) * speed,
                    life: 1.0, decay: 0.012 + Math.random() * 0.012,
                    color: colors[Math.floor(Math.random() * colors.length)],
                    size: 3 + Math.random() * 4, isStar: Math.random() > 0.45,
                    rot: Math.random() * Math.PI
                }});
            }}
        }}

        function drawStar(x, y, r, rot, color) {{
            ctx.save(); ctx.translate(x, y); ctx.rotate(rot); ctx.fillStyle = color; ctx.beginPath();
            for (let i = 0; i < 5; i++) {{
                ctx.lineTo(Math.cos((18 + i * 72) * Math.PI / 180) * r,
                           -Math.sin((18 + i * 72) * Math.PI / 180) * r);
                ctx.lineTo(Math.cos((54 + i * 72) * Math.PI / 180) * (r * 0.45),
                           -Math.sin((54 + i * 72) * Math.PI / 180) * (r * 0.45));
            }}
            ctx.closePath(); ctx.fill(); ctx.restore();
        }}

        spawnCracker(150, 90); spawnCracker(510, 90); spawnCracker(330, 70);
        let frame = 0;
        function animate() {{
            ctx.fillStyle = 'rgba(10, 10, 30, 0.22)';
            ctx.fillRect(0, 0, canvas.width, canvas.height);
            if (frame % 38 === 0) spawnCracker(80 + Math.random() * 500, 45 + Math.random() * 140);
            for (let i = particles.length - 1; i >= 0; i--) {{
                const p = particles[i];
                p.x += p.vx; p.y += p.vy; p.vy += 0.06; p.life -= p.decay; p.rot += 0.08;
                if (p.life <= 0) {{ particles.splice(i, 1); continue; }}
                ctx.globalAlpha = Math.max(0, p.life);
                if (p.isStar) drawStar(p.x, p.y, p.size * 1.6, p.rot, p.color);
                else {{ ctx.fillStyle = p.color; ctx.beginPath(); ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2); ctx.fill(); }}
            }}
            ctx.globalAlpha = 1; frame++; requestAnimationFrame(animate);
        }}
        animate();
    </script>
    """
    components.html(html_code, height=275)


def ensure_lab_log():
    if "lab_logs" not in st.session_state:
        st.session_state.lab_logs = []
    if "audit_scores" not in st.session_state:
        st.session_state.audit_scores = {"Player 1": 0, "Player 2": 0}


def record_lab_entry(game_name, player, prediction, rationale, outcome_text, contradicted=False):
    ensure_lab_log()
    st.session_state.lab_logs.insert(
        0,
        {
            "game": game_name,
            "player": player,
            "prediction": prediction,
            "rationale": rationale.strip() or "(no rationale recorded)",
            "outcome": outcome_text,
            "contradicted": contradicted,
            "audited": False,
        },
    )


def render_lab_notes_panel(game_name, mode, lab_enabled):
    ensure_lab_log()
    if not lab_enabled:
        return
    st.markdown("---")
    st.subheader("🔬 Lab Notes & Falsification Log")
    entries = [e for e in st.session_state.lab_logs if e["game"] == game_name]
    if not entries:
        st.caption("No hypotheses logged yet. Record a prediction & rationale before submitting.")
        return

    for idx, entry in enumerate(entries[:6]):
        flag = "⚠️ Confirmation Bias / Contradicted" if entry["contradicted"] else "✓ Consistent with Evidence"
        st.markdown(
            f'<div class="lab-card"><strong>{entry["player"]}</strong> — Pred: <code>{entry["prediction"]}</code> | {flag}<br/>'
            f'<em>Rationale:</em> {entry["rationale"]}<br/><em>Result:</em> {entry["outcome"]}</div>',
            unsafe_allow_html=True,
        )
        if mode == "Two Players Compete" and entry["contradicted"] and not entry["audited"]:
            auditor = "Player 2" if entry["player"] == "Player 1" else "Player 1"
            if st.button(f"Audit contradiction (+1 pt to {auditor})", key=f"play_audit_{game_name}_{idx}"):
                st.session_state.audit_scores[auditor] += 1
                entry["audited"] = True
                st.rerun()

    if mode == "Two Players Compete":
        st.caption(
            f"Audit Bonus Points — Player 1: {st.session_state.audit_scores['Player 1']} | "
            f"Player 2: {st.session_state.audit_scores['Player 2']}"
        )


st.title("🎮 Scholarly Game Hub")
st.markdown('<div class="credit-box">Designed by Munenyasha Masimba</div>', unsafe_allow_html=True)

game = st.sidebar.selectbox(
    "Choose a Game",
    ["Number Guessing Game", "Color Guessing Game", "Dodge the Object Game"],
)
lab_mode = st.sidebar.toggle("🔬 Lab Notes & Falsification Mode", value=True)
st.sidebar.markdown("---")
st.sidebar.caption("Created by **Munenyasha Masimba**")


# ==============================================================================
# 1. NUMBER GUESSING GAME — Binary Search & Information Theory
# ==============================================================================
def reset_number_game(parity_rule="Any"):
    candidates = list(range(1, 21))
    if parity_rule == "Odd Only":
        candidates = [n for n in candidates if n % 2 == 1]
    elif parity_rule == "Even Only":
        candidates = [n for n in candidates if n % 2 == 0]
    st.session_state.num_secret = random.choice(candidates)
    st.session_state.num_low = 1
    st.session_state.num_high = 20
    st.session_state.num_attempts = {"Player 1": 0, "Player 2": 0}
    st.session_state.num_points = {"Player 1": 0, "Player 2": 0}
    st.session_state.num_turn = "Player 1"
    st.session_state.num_won = False
    st.session_state.num_winner = ""


if game == "Number Guessing Game":
    st.header("🔢 Number Guessing Game (Binary Search Lab)")
    mode = st.radio("Select Mode:", ["Play Alone (1 Player)", "Two Players Compete"], horizontal=True, key="num_mode")

    parity_rule = "Any"
    if mode == "Two Players Compete":
        parity_rule = st.selectbox("Constraint Setter (2-Player Deduction Rule):", ["Any", "Odd Only", "Even Only"], key="num_constraint")

    if "num_secret" not in st.session_state:
        reset_number_game(parity_rule)

    space_size = max(1, st.session_state.num_high - st.session_state.num_low + 1)
    bits_needed = math.ceil(math.log2(space_size))
    st.markdown(
        f'<div class="lab-card">Hypothesis Space: <strong>{st.session_state.num_low}–{st.session_state.num_high}</strong> '
        f'({space_size} candidates, ≈ <strong>{bits_needed} bits</strong> to bisect) | Optimal bound for 1–20: ≤ 5 guesses</div>',
        unsafe_allow_html=True,
    )

    total_misses = st.session_state.num_attempts["Player 1"] + st.session_state.num_attempts["Player 2"]
    if total_misses >= 2 and not st.session_state.num_won:
        div_clue = "divisible by 3" if st.session_state.num_secret % 3 == 0 else "not divisible by 3"
        st.info(f"📐 Clue unlocked: Secret number is **{div_clue}**.")

    if mode == "Two Players Compete" and not st.session_state.num_won:
        st.info(f"Turn: **{st.session_state.num_turn}** (Constraint: {parity_rule})")

    guess = st.number_input("Enter your guess:", min_value=1, max_value=20, step=1, key="num_input")
    rationale = st.text_input("Hypothesis rationale (e.g., bisecting midpoint):", key="num_rationale") if lab_mode else ""

    if st.button("Submit guess", key="submit_num") and not st.session_state.num_won:
        player = st.session_state.num_turn if mode == "Two Players Compete" else "Player 1"
        st.session_state.num_attempts[player] += 1
        secret = st.session_state.num_secret

        prev_low, prev_high = st.session_state.num_low, st.session_state.num_high
        contradicted = not (prev_low <= guess <= prev_high)

        if guess < secret:
            st.session_state.num_low = max(st.session_state.num_low, guess + 1)
            msg = f"{player}: Too low! Space narrowed to {st.session_state.num_low}–{st.session_state.num_high}."
            st.warning(msg)
            record_lab_entry("Number Guessing Game", player, str(guess), rationale, msg, contradicted)
            if mode == "Two Players Compete":
                st.session_state.num_turn = "Player 2" if player == "Player 1" else "Player 1"
        elif guess > secret:
            st.session_state.num_high = min(st.session_state.num_high, guess - 1)
            msg = f"{player}: Too high! Space narrowed to {st.session_state.num_low}–{st.session_state.num_high}."
            st.warning(msg)
            record_lab_entry("Number Guessing Game", player, str(guess), rationale, msg, contradicted)
            if mode == "Two Players Compete":
                st.session_state.num_turn = "Player 2" if player == "Player 1" else "Player 1"
        else:
            bonus = 2 if st.session_state.num_attempts[player] <= 5 else 1
            st.session_state.num_points[player] += bonus
            st.session_state.num_won = True
            st.session_state.num_winner = player
            msg = f"Solved in {st.session_state.num_attempts[player]} attempts (+{bonus} efficiency pts)."
            st.success(f"🎉 {player} {msg}")
            record_lab_entry("Number Guessing Game", player, str(guess), rationale, msg, contradicted)

    if st.session_state.num_won:
        play_congrats_video(f"{st.session_state.num_winner} Won the Number Lab!")

    if mode == "Play Alone (1 Player)":
        st.caption(f"Attempts: {st.session_state.num_attempts['Player 1']} | Efficiency Score: {st.session_state.num_points['Player 1']}")
    else:
        c1, c2 = st.columns(2)
        c1.metric("Player 1", f"{st.session_state.num_points['Player 1']} pts ({st.session_state.num_attempts['Player 1']} tries)")
        c2.metric("Player 2", f"{st.session_state.num_points['Player 2']} pts ({st.session_state.num_attempts['Player 2']} tries)")

    render_lab_notes_panel("Number Guessing Game", mode, lab_mode)

    if st.button("Play again", key="play_num"):
        reset_number_game(parity_rule)
        st.rerun()


# ==============================================================================
# 2. COLOR GUESSING GAME — Color Theory, Optics & Semantics
# ==============================================================================
PALETTE = {
    "Red": {"hex": "#EF4444", "rgb": (239, 68, 68), "wheel_idx": 0, "group": "Warm"},
    "Orange": {"hex": "#F97316", "rgb": (249, 115, 22), "wheel_idx": 1, "group": "Warm"},
    "Yellow": {"hex": "#EAB308", "rgb": (234, 179, 8), "wheel_idx": 2, "group": "Warm"},
    "Green": {"hex": "#22C55E", "rgb": (34, 197, 94), "wheel_idx": 3, "group": "Cool"},
    "Cyan": {"hex": "#06B6D4", "rgb": (6, 182, 212), "wheel_idx": 4, "group": "Cool"},
    "Blue": {"hex": "#3B82F6", "rgb": (59, 130, 246), "wheel_idx": 5, "group": "Cool"},
    "Purple": {"hex": "#A855F7", "rgb": (168, 85, 247), "wheel_idx": 6, "group": "Cool"},
    "Pink": {"hex": "#EC4899", "rgb": (236, 72, 153), "wheel_idx": 7, "group": "Warm"},
}


def build_color_challenge():
    names = list(PALETTE.keys())
    target = random.choice(names)
    mode_type = random.choice(["Complementary Pair", "Additive RGB vs Pigment", "Warm/Cool Optics"])
    meta = PALETTE[target]
    hex_val = meta["hex"]
    group_val = meta["group"]
    r, g, b = meta["rgb"]
    if mode_type == "Complementary Pair":
        opp_idx = (meta["wheel_idx"] + 4) % len(names)
        answer = names[opp_idx]
        prompt = f"Target swatch: <strong>{target}</strong> (<code>{hex_val}</code>). Which swatch sits opposite on the 8-hue wheel?"
    elif mode_type == "Additive RGB vs Pigment":
        answer = target
        prompt = f"Identify the swatch matching additive light <strong>RGB({r}, {g}, {b})</strong> ({group_val} hue)."
    else:
        answer = target
        prompt = f"Optics cue: <strong>{group_val}</strong> swatch, wheel position <strong>#{meta['wheel_idx'] + 1}</strong>, HEX <code>{hex_val}</code>."
    return target, answer, mode_type, prompt


def reset_color_game():
    target, answer, mode_type, prompt = build_color_challenge()
    st.session_state.color_target = target
    st.session_state.color_answer = answer
    st.session_state.color_type = mode_type
    st.session_state.color_prompt = prompt
    st.session_state.color_scores = {"Player 1": 0, "Player 2": 0}
    st.session_state.color_streaks = {"Player 1": 0, "Player 2": 0}
    st.session_state.color_turn = "Player 1"
    st.session_state.color_won = False
    st.session_state.color_winner = ""


if game == "Color Guessing Game":
    st.header("🎨 Color Guessing Game (Optics & Semantics Lab)")
    WIN_POINTS = 6
    mode = st.radio("Select Mode:", ["Play Alone (1 Player)", "Two Players Compete"], horizontal=True, key="color_mode")

    if "color_answer" not in st.session_state:
        reset_color_game()

    swatch_hex = PALETTE[st.session_state.color_target]["hex"]
    st.markdown(
        f'<div class="lab-card"><div style="display:flex;align-items:center;gap:12px;">'
        f'<div style="width:42px;height:42px;border-radius:8px;background:{swatch_hex};border:1px solid #fff;"></div>'
        f'<div><strong>{st.session_state.color_type}</strong><br/>{st.session_state.color_prompt}</div></div></div>',
        unsafe_allow_html=True,
    )

    player = st.session_state.color_turn if mode == "Two Players Compete" else "Player 1"
    if mode == "Two Players Compete" and not st.session_state.color_won:
        st.info(f"Turn: **{player}**")

    color_guess = st.selectbox("Pick a color:", list(PALETTE.keys()), key="color_select")
    confidence = st.radio("Confidence Bet:", ["Safe (+1 pt)", "High-Risk Reasoning (+2 pts, -1 streak on miss)"], horizontal=True, key="color_bet")
    rationale = st.text_input("Color-theory rationale (e.g., RGB complement / hue):", key="color_rationale") if lab_mode else ""

    if st.button("Submit guess", key="submit_color") and not st.session_state.color_won:
        is_high_risk = confidence.startswith("High-Risk")
        if color_guess == st.session_state.color_answer:
            st.session_state.color_streaks[player] += 1
            multiplier = 1 + (st.session_state.color_streaks[player] // 2)
            earned = (2 if is_high_risk else 1) * multiplier
            st.session_state.color_scores[player] += earned
            msg = f"Correct ({color_guess})! Earned +{earned} pts (streak {st.session_state.color_streaks[player]})."
            st.success(f"🎉 {player}: {msg}")
            record_lab_entry("Color Guessing Game", player, color_guess, rationale, msg, False)
            if st.session_state.color_scores[player] >= WIN_POINTS:
                st.session_state.color_won = True
                st.session_state.color_winner = player
            else:
                target, answer, mode_type, prompt = build_color_challenge()
                st.session_state.color_target, st.session_state.color_answer = target, answer
                st.session_state.color_type, st.session_state.color_prompt = mode_type, prompt
                if mode == "Two Players Compete":
                    st.session_state.color_turn = "Player 2" if player == "Player 1" else "Player 1"
        else:
            st.session_state.color_streaks[player] = 0
            msg = f"Expected {st.session_state.color_answer}, not {color_guess}."
            st.warning(f"{player}: {msg}")
            record_lab_entry("Color Guessing Game", player, color_guess, rationale, msg, is_high_risk)
            target, answer, mode_type, prompt = build_color_challenge()
            st.session_state.color_target, st.session_state.color_answer = target, answer
            st.session_state.color_type, st.session_state.color_prompt = mode_type, prompt
            if mode == "Two Players Compete":
                st.session_state.color_turn = "Player 2" if player == "Player 1" else "Player 1"

    if st.session_state.color_won:
        play_congrats_video(f"{st.session_state.color_winner} Won the Optics Lab!")

    if mode == "Play Alone (1 Player)":
        st.caption(f"Score: {st.session_state.color_scores['Player 1']}/{WIN_POINTS} | Streak: {st.session_state.color_streaks['Player 1']}")
    else:
        c1, c2 = st.columns(2)
        c1.metric("Player 1", f"{st.session_state.color_scores['Player 1']}/{WIN_POINTS} (streak {st.session_state.color_streaks['Player 1']})")
        c2.metric("Player 2", f"{st.session_state.color_scores['Player 2']}/{WIN_POINTS} (streak {st.session_state.color_streaks['Player 2']})")

    render_lab_notes_panel("Color Guessing Game", mode, lab_mode)

    if st.button("Play again", key="play_color"):
        reset_color_game()
        st.rerun()


# ==============================================================================
# 3. DODGE THE OBJECT GAME — Kinematics, Probability & Risk Modeling
# ==============================================================================
LANES = ["Left", "Middle", "Right"]


def reset_dodge_game():
    st.session_state.dodge_scores = {"Player 1": 0, "Player 2": 0}
    st.session_state.dodge_lives = {"Player 1": 3, "Player 2": 3}
    st.session_state.dodge_history = {"Left": 0, "Middle": 0, "Right": 0}
    st.session_state.dodge_weights = [0.20, 0.50, 0.30]
    st.session_state.dodge_drift = "Center-heavy"
    st.session_state.dodge_round = 0
    st.session_state.dodge_turn = "Player 1"
    st.session_state.dodge_won = False
    st.session_state.dodge_lost = False
    st.session_state.dodge_winner = ""


if game == "Dodge the Object Game":
    st.header("🏃 Dodge the Object Game (Probability & Risk Lab)")
    WIN_SCORE = 5
    mode = st.radio("Select Mode:", ["Play Alone (1 Player)", "Two Players Compete"], horizontal=True, key="dodge_mode")

    if "dodge_scores" not in st.session_state:
        reset_dodge_game()

    role_swap = (mode == "Two Players Compete") and ((st.session_state.dodge_round // 2) % 2 == 1)
    player = st.session_state.dodge_turn if mode == "Two Players Compete" else "Player 1"
    role_label = ("Scout (reading weights)" if role_swap else "Dodger") if mode == "Two Players Compete" else "Solo Dodger"

    w_l, w_m, w_r = [int(w * 100) for w in st.session_state.dodge_weights]
    hist = st.session_state.dodge_history
    st.markdown(
        f'<div class="lab-card">Telegraph: <strong>{st.session_state.dodge_drift}</strong> drift | '
        f'Weighted Hazard Model: Left <strong>{w_l}%</strong>, Middle <strong>{w_m}%</strong>, Right <strong>{w_r}%</strong><br/>'
        f'Empirical Drop History: Left={hist["Left"]}, Middle={hist["Middle"]}, Right={hist["Right"]}</div>',
        unsafe_allow_html=True,
    )

    if mode == "Two Players Compete" and not st.session_state.dodge_won and not st.session_state.dodge_lost:
        st.info(f"Turn: **{player}** — Role: **{role_label}**")

    lane = st.radio("Choose your lane:", LANES, horizontal=True, key="dodge_lane")
    rationale = st.text_input("Risk rationale (e.g., lowest expected hazard):", key="dodge_rationale") if lab_mode else ""

    if st.button("Submit guess", key="submit_dodge") and not st.session_state.dodge_won and not st.session_state.dodge_lost:
        rock_lane = random.choices(LANES, weights=st.session_state.dodge_weights, k=1)[0]
        st.session_state.dodge_history[rock_lane] += 1
        st.session_state.dodge_round += 1

        board = " | ".join([f"🪨 ({l})" if l == rock_lane else f"⬜ ({l})" for l in LANES])
        st.write(f"**Object dropped in:** {board}")

        highest_risk_lane = LANES[st.session_state.dodge_weights.index(max(st.session_state.dodge_weights))]
        contradicted = (lane == highest_risk_lane) and ("safest" in rationale.lower() or "lowest" in rationale.lower())

        if lane == rock_lane:
            st.session_state.dodge_lives[player] -= 1
            msg = f"Hit in {rock_lane} lane (-1 life)."
            st.error(f"💥 {player}: {msg}")
            record_lab_entry("Dodge the Object Game", player, lane, rationale, msg, contradicted)
            if st.session_state.dodge_lives[player] <= 0:
                if mode == "Two Players Compete":
                    other = "Player 2" if player == "Player 1" else "Player 1"
                    st.session_state.dodge_won = True
                    st.session_state.dodge_winner = other
                    st.success(f"{player} ran out of lives! **{other} wins!**")
                else:
                    st.session_state.dodge_lost = True
                    st.error("Game Over! Click the red **Play again** button.")
        else:
            st.session_state.dodge_scores[player] += 1
            msg = f"Dodged rock in {rock_lane} lane (+1 score)."
            st.success(f"✅ {player}: {msg}")
            record_lab_entry("Dodge the Object Game", player, lane, rationale, msg, contradicted)
            if st.session_state.dodge_scores[player] >= WIN_SCORE:
                st.session_state.dodge_won = True
                st.session_state.dodge_winner = player

        preset = random.choice([
            ([0.20, 0.50, 0.30], "Center-heavy"),
            ([0.55, 0.25, 0.20], "Leftward wind"),
            ([0.15, 0.25, 0.60], "Rightward drift"),
        ])
        st.session_state.dodge_weights, st.session_state.dodge_drift = preset

        if mode == "Two Players Compete" and not st.session_state.dodge_won:
            st.session_state.dodge_turn = "Player 2" if player == "Player 1" else "Player 1"

    if mode == "Play Alone (1 Player)":
        st.caption(
            f"Score: {st.session_state.dodge_scores['Player 1']}/{WIN_SCORE} | "
            f"Lives: {'❤️' * st.session_state.dodge_lives['Player 1']}"
        )
    else:
        c1, c2 = st.columns(2)
        c1.metric("Player 1 Score", f"{st.session_state.dodge_scores['Player 1']}/{WIN_SCORE}")
        c1.write(f"Lives: {'❤️' * st.session_state.dodge_lives['Player 1']}")
        c2.metric("Player 2 Score", f"{st.session_state.dodge_scores['Player 2']}/{WIN_SCORE}")
        c2.write(f"Lives: {'❤️' * st.session_state.dodge_lives['Player 2']}")

    if st.session_state.dodge_won:
        play_congrats_video(f"{st.session_state.dodge_winner} Won Dodge the Object!")

    render_lab_notes_panel("Dodge the Object Game", mode, lab_mode)

    if st.button("Play again", key="play_dodge"):
        reset_dodge_game()
        st.rerun()

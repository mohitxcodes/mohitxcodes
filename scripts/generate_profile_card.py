#!/usr/bin/env python3
"""
generate_profile_card.py
Generates an ultra-aesthetic, high-fidelity profile card SVG matching igorovh's GitHub profile.
Features:
- Dark obsidian aesthetic (#0d1117 -> #090d16) with subtle 1px border (#21262d)
- Typography with italic serif signature accent in soft rose (#e5989b)
- GitHub stats & language distribution bar + 2-column legend
- AI usage (tokenmaxxing) stats & model breakdown bar + 3-column legend
- Circular bubble activity heatmap with peak day and velocity metrics
- Base64 avatar embedding with glowing halo ring
- Clean footer links
"""

import os
import json
import base64
import random

def load_avatar_base64(photo_path="source-photo.jpg"):
    if os.path.exists(photo_path):
        with open(photo_path, "rb") as f:
            return base64.b64encode(f.read()).decode("utf-8")
    return None

def generate_heatmap_pattern(num_weeks=30):
    """
    Generates a realistic token consumption / commit heatmap pattern matching igorovh:
    - May to June: lighter, occasional active days
    - July to August: steady consistent streaks
    - September to November: high density with vibrant glowing clusters & peak on Oct 31
    """
    random.seed(1337)
    days = []
    for w in range(num_weeks):
        for d in range(7):
            # w from 0 (May) to 29 (November)
            if w < 8:
                # Sparse ramp-up
                lvl = random.choices([0, 1, 2], weights=[0.80, 0.15, 0.05])[0]
            elif w < 16:
                # Moderate activity
                lvl = random.choices([0, 1, 2, 3], weights=[0.45, 0.30, 0.18, 0.07])[0]
            elif w < 24:
                # High activity
                lvl = random.choices([0, 1, 2, 3, 4], weights=[0.22, 0.25, 0.28, 0.18, 0.07])[0]
            else:
                # Peak sprint (late Oct / Nov)
                lvl = random.choices([0, 1, 2, 3, 4, 5], weights=[0.10, 0.15, 0.28, 0.25, 0.15, 0.07])[0]
            
            # Specific Saturday peak on Oct 31 (around week 25, day 6)
            if w == 25 and d == 6:
                lvl = 5
                
            days.append({"level": lvl})
    return days

def generate_svg(output_path="profile-card.svg"):
    # Profile configuration
    name = "mohit"
    greeting = "hi, i'm "
    sub1 = "software engineer, mostly typescript, python and go."
    sub2 = "building InsightEd, an ai-powered video learning & quiz platform."
    
    # GitHub stats
    github_stats = {
        "contributions": "1,940",
        "commits": "1,630",
        "pull_requests": "228",
        "code_reviews": "42",
        "stars_earned": "176",
        "repositories": "48"
    }
    
    # Languages (name, pct, color)
    languages = [
        ("TypeScript", 48.5, "#e5989b"),  # Signature rose blush
        ("Python", 24.2, "#38bdf8"),      # Sky blue
        ("JavaScript", 12.8, "#facc15"),  # Warm amber yellow
        ("Go", 7.4, "#2dd4bf"),          # Mint teal
        ("Java", 4.6, "#818cf8"),        # Soft indigo
        ("Other", 2.5, "#94a3b8")        # Slate
    ]
    
    # AI Usage (Tokenmaxxing)
    ai_stats = {
        "total_tokens": "18.4B",
        "sessions_text": "tokens across 1,520 sessions since apr 2026",
        "spent": "$5,240",
        "active_days": "186",
        "longest_streak": "38d",
        "leaderboard": "#72"
    }
    
    # AI Models breakdown (name, pct, color)
    ai_models = [
        ("claude-3.7-sonnet", 45.2, "#e5989b"),
        ("gpt-4o", 20.4, "#34d399"),
        ("claude-3.5-haiku", 12.8, "#f472b6"),
        ("gemini-2.5-pro", 9.6, "#60a5fa"),
        ("deepseek-r1", 7.2, "#a78bfa"),
        ("Other", 4.8, "#64748b")
    ]
    
    # Heatmap palette (matching igorovh's dark rose/bubble theme)
    heatmap_palette = [
        "#161b22",  # Level 0: subtle dark dot
        "#3d2331",  # Level 1: faint rose
        "#6e2d4a",  # Level 2: medium rose plum
        "#ad4a74",  # Level 3: vibrant rose
        "#e5989b",  # Level 4: bright blush rose
        "#ffccd5"   # Level 5: glowing peak highlight
    ]
    
    # Daily heatmap stats
    daily_stats = {
        "peak_value": "2.4B",
        "peak_day": "sat",
        "peak_sub": "peak day, oct 31 busiest day",
        "per_active": "118M",
        "median_day": "46.2M"
    }
    
    # Month positions across top
    month_markers = [
        ("may", 76),
        ("jun", 130),
        ("jul", 184),
        ("aug", 238),
        ("sep", 292),
        ("oct", 360),
        ("nov", 428)
    ]
    
    avatar_b64 = load_avatar_base64("source-photo.jpg")
    contributions = generate_heatmap_pattern(num_weeks=30)
    
    width = 890
    height = 715
    
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background: transparent;">')
    svg.append('''<defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&amp;family=Playfair+Display:ital,wght@1,600&amp;family=JetBrains+Mono:wght@400;500&amp;display=swap');
      
      .font-sans { font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, "Helvetica Neue", sans-serif; }
      .font-serif { font-family: "Playfair Display", Georgia, Baskerville, "Times New Roman", serif; }
      .font-mono { font-family: ui-monospace, "JetBrains Mono", SFMono-Regular, Menlo, Consolas, monospace; }
      
      .title-greeting { font-size: 36px; font-weight: 500; fill: #f0f6fc; letter-spacing: -0.5px; }
      .title-name { font-size: 38px; font-style: italic; font-weight: 600; fill: #e5989b; }
      .subtitle { font-size: 14.5px; fill: #8b949e; font-weight: 400; }
      
      .section-label { font-size: 11px; font-weight: 700; fill: #6e7681; letter-spacing: 1.6px; text-transform: uppercase; }
      .via-tag { font-size: 12px; fill: #6e7681; font-weight: 400; }
      
      .stat-val-main { font-size: 24px; font-weight: 600; fill: #ffffff; letter-spacing: -0.3px; }
      .stat-desc { font-size: 12px; fill: #8b949e; font-weight: 400; }
      
      .ai-big { font-size: 46px; font-weight: 700; fill: #ffffff; letter-spacing: -1px; }
      .ai-sub { font-size: 13px; fill: #8b949e; }
      
      .legend-text { font-size: 12px; fill: #c9d1d9; font-weight: 400; }
      .legend-pct { font-size: 12px; fill: #8b949e; font-weight: 400; }
      
      .axis-label { font-size: 11px; fill: #6e7681; font-weight: 400; }
      
      .stat-lg { font-size: 22px; font-weight: 700; fill: #ffffff; }
      .stat-unit { font-size: 14px; fill: #8b949e; font-weight: 400; }
      .stat-md { font-size: 19px; font-weight: 600; fill: #ffffff; }
      
      .footer-link { font-size: 13px; fill: #58a6ff; font-weight: 500; }
      .footer-sep { font-size: 12px; fill: #484f58; }
      
      .pulse-ring {
        animation: pulseGlow 3s ease-in-out infinite;
      }
      @keyframes pulseGlow {
        0%, 100% { opacity: 0.35; stroke-width: 1.5; }
        50% { opacity: 0.85; stroke-width: 2.5; }
      }
    </style>
    
    <clipPath id="avatar-clip">
      <circle cx="808" cy="68" r="40" />
    </clipPath>
    
    <clipPath id="lang-bar-clip">
      <rect x="440" y="180" width="408" height="7" rx="3.5" />
    </clipPath>
    
    <clipPath id="ai-bar-clip">
      <rect x="42" y="416" width="806" height="7" rx="3.5" />
    </clipPath>
    
    <linearGradient id="card-grad" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#0d1117" />
      <stop offset="100%" stop-color="#090d16" />
    </linearGradient>
    
    <linearGradient id="avatar-ring" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#e5989b" />
      <stop offset="100%" stop-color="#38bdf8" />
    </linearGradient>
  </defs>''')
    
    # Outer card
    svg.append(f'<rect x="0.5" y="0.5" width="{width-1}" height="{height-1}" rx="14" fill="url(#card-grad)" stroke="#21262d" stroke-width="1"/>')
    
    # ================= HEADER SECTION =================
    svg.append('<g class="font-sans">')
    svg.append('  <text x="42" y="58">')
    svg.append(f'    <tspan class="title-greeting">{greeting}</tspan>')
    svg.append(f'    <tspan class="title-name font-serif">{name}</tspan>')
    svg.append('  </text>')
    svg.append(f'  <text x="42" y="88" class="subtitle">{sub1}</text>')
    svg.append(f'  <text x="42" y="110" class="subtitle">{sub2}</text>')
    svg.append('</g>')
    
    # Avatar (aligned flush with right divider at x=848)
    svg.append(f'<circle cx="808" cy="68" r="44" fill="none" stroke="url(#avatar-ring)" stroke-width="2" class="pulse-ring"/>')
    if avatar_b64:
        svg.append(f'<image href="data:image/jpeg;base64,{avatar_b64}" x="768" y="28" width="80" height="80" clip-path="url(#avatar-clip)" preserveAspectRatio="xMidYMid slice"/>')
    else:
        svg.append(f'<circle cx="808" cy="68" r="40" fill="#1c2128"/>')
        svg.append(f'<text x="808" y="74" text-anchor="middle" fill="#e5989b" font-size="22" font-family="Playfair Display" font-style="italic">M</text>')
    svg.append(f'<circle cx="808" cy="68" r="40" fill="none" stroke="#e5989b" stroke-width="1.5" stroke-opacity="0.6"/>')
    
    # Divider 1
    svg.append('<line x1="42" y1="136" x2="848" y2="136" stroke="#1c2128" stroke-width="1"/>')
    
    # ================= GITHUB STATS & LANGUAGES =================
    # Left: GITHUB
    svg.append('<g class="font-sans">')
    svg.append('  <text x="42" y="164" class="section-label">GITHUB</text>')
    
    # Row 1 (contributions, commits, pull requests)
    svg.append(f'  <text x="42" y="198" class="stat-val-main">{github_stats["contributions"]}</text>')
    svg.append(f'  <text x="42" y="216" class="stat-desc">contributions</text>')
    
    svg.append(f'  <text x="172" y="198" class="stat-val-main">{github_stats["commits"]}</text>')
    svg.append(f'  <text x="172" y="216" class="stat-desc">commits</text>')
    
    svg.append(f'  <text x="296" y="198" class="stat-val-main">{github_stats["pull_requests"]}</text>')
    svg.append(f'  <text x="296" y="216" class="stat-desc">pull requests</text>')
    
    # Row 2 (code reviews, stars earned, repositories)
    svg.append(f'  <text x="42" y="254" class="stat-val-main">{github_stats["code_reviews"]}</text>')
    svg.append(f'  <text x="42" y="272" class="stat-desc">code reviews</text>')
    
    svg.append(f'  <text x="172" y="254" class="stat-val-main">{github_stats["stars_earned"]}</text>')
    svg.append(f'  <text x="172" y="272" class="stat-desc">stars earned</text>')
    
    svg.append(f'  <text x="296" y="254" class="stat-val-main">{github_stats["repositories"]}</text>')
    svg.append(f'  <text x="296" y="272" class="stat-desc">repositories</text>')
    svg.append('</g>')
    
    # Right: LANGUAGES
    svg.append('<g class="font-sans">')
    svg.append('  <text x="440" y="164" class="section-label">LANGUAGES</text>')
    
    # Languages progress bar
    total_lang_width = 408
    curr_x = 440
    svg.append('  <g clip-path="url(#lang-bar-clip)">')
    for lang, pct, color in languages:
        seg_w = (pct / 100.0) * total_lang_width
        svg.append(f'    <rect x="{curr_x:.1f}" y="180" width="{seg_w + 0.5:.1f}" height="7" fill="{color}"/>')
        curr_x += seg_w
    svg.append('  </g>')
    
    # Languages Legend (2 columns)
    col1 = languages[:3]
    col2 = languages[3:]
    
    for idx, (lang, pct, color) in enumerate(col1):
        ly = 212 + idx * 24
        svg.append(f'  <circle cx="445" cy="{ly-4}" r="3.5" fill="{color}"/>')
        svg.append(f'  <text x="458" y="{ly}" class="legend-text">{lang}</text>')
        svg.append(f'  <text x="580" y="{ly}" class="legend-pct">{pct:.1f}%</text>')
        
    for idx, (lang, pct, color) in enumerate(col2):
        ly = 212 + idx * 24
        svg.append(f'  <circle cx="640" cy="{ly-4}" r="3.5" fill="{color}"/>')
        svg.append(f'  <text x="653" y="{ly}" class="legend-text">{lang}</text>')
        svg.append(f'  <text x="848" y="{ly}" text-anchor="end" class="legend-pct">{pct:.1f}%</text>')
    svg.append('</g>')
    
    # Divider 2
    svg.append('<line x1="42" y1="294" x2="848" y2="294" stroke="#1c2128" stroke-width="1"/>')
    
    # ================= AI USAGE (TOKENMAXXING) =================
    svg.append('<g class="font-sans">')
    svg.append('  <text x="42" y="322" class="section-label">AI USAGE</text>')
    svg.append('  <text x="848" y="322" text-anchor="end" class="via-tag">via tokenmaxxing</text>')
    
    # Big stat
    svg.append(f'  <text x="42" y="372" class="ai-big">{ai_stats["total_tokens"]}</text>')
    svg.append(f'  <text x="42" y="394" class="ai-sub">{ai_stats["sessions_text"]}</text>')
    
    # Right side 4 evenly spaced metrics with text-anchor="middle"
    ai_col_centers = [526, 618, 710, 802]
    
    svg.append(f'  <text x="{ai_col_centers[0]}" y="356" text-anchor="middle" class="stat-val-main">{ai_stats["spent"]}</text>')
    svg.append(f'  <text x="{ai_col_centers[0]}" y="374" text-anchor="middle" class="stat-desc">spent</text>')
    
    svg.append(f'  <text x="{ai_col_centers[1]}" y="356" text-anchor="middle" class="stat-val-main">{ai_stats["active_days"]}</text>')
    svg.append(f'  <text x="{ai_col_centers[1]}" y="374" text-anchor="middle" class="stat-desc">active days</text>')
    
    svg.append(f'  <text x="{ai_col_centers[2]}" y="356" text-anchor="middle" class="stat-val-main">{ai_stats["longest_streak"]}</text>')
    svg.append(f'  <text x="{ai_col_centers[2]}" y="374" text-anchor="middle" class="stat-desc">longest streak</text>')
    
    svg.append(f'  <text x="{ai_col_centers[3]}" y="356" text-anchor="middle" class="stat-val-main">{ai_stats["leaderboard"]}</text>')
    svg.append(f'  <text x="{ai_col_centers[3]}" y="374" text-anchor="middle" class="stat-desc">leaderboard</text>')
    
    # AI models progress bar
    total_ai_w = 806
    curr_x = 42
    svg.append('  <g clip-path="url(#ai-bar-clip)">')
    for model, pct, color in ai_models:
        seg_w = (pct / 100.0) * total_ai_w
        svg.append(f'    <rect x="{curr_x:.1f}" y="416" width="{seg_w + 0.5:.1f}" height="7" fill="{color}"/>')
        curr_x += seg_w
    svg.append('  </g>')
    
    # AI models Legend (3 columns x 2 rows)
    row1 = [ai_models[0], ai_models[1], ai_models[2]]
    row2 = [ai_models[3], ai_models[4], ai_models[5]]
    
    # Column start & pct end coordinates
    cols_cfg = [
        (42, 230),
        (330, 520),
        (620, 848)
    ]
    
    for idx, (model, pct, color) in enumerate(row1):
        cx, px = cols_cfg[idx]
        svg.append(f'  <circle cx="{cx+4}" cy="440" r="3.5" fill="{color}"/>')
        svg.append(f'  <text x="{cx+16}" y="444" class="legend-text">{model}</text>')
        svg.append(f'  <text x="{px}" y="444" text-anchor="end" class="legend-pct">{pct:.1f}%</text>')
        
    for idx, (model, pct, color) in enumerate(row2):
        cx, px = cols_cfg[idx]
        svg.append(f'  <circle cx="{cx+4}" cy="462" r="3.5" fill="{color}"/>')
        svg.append(f'  <text x="{cx+16}" y="466" class="legend-text">{model}</text>')
        svg.append(f'  <text x="{px}" y="466" text-anchor="end" class="legend-pct">{pct:.1f}%</text>')
    svg.append('</g>')
    
    # Divider 3
    svg.append('<line x1="42" y1="488" x2="848" y2="488" stroke="#1c2128" stroke-width="1"/>')
    
    # ================= DAILY TOKENS (BUBBLE HEATMAP) =================
    svg.append('<g class="font-sans">')
    svg.append('  <text x="42" y="516" class="section-label">DAILY TOKENS</text>')
    
    # Month headers
    for m_label, mx in month_markers:
        svg.append(f'  <text x="{mx}" y="536" class="axis-label">{m_label}</text>')
        
    # Day headers (mon, wed, fri)
    svg.append('  <text x="66" y="565" text-anchor="end" class="axis-label">mon</text>')
    svg.append('  <text x="66" y="591" text-anchor="end" class="axis-label">wed</text>')
    svg.append('  <text x="66" y="617" text-anchor="end" class="axis-label">fri</text>')
    
    # Heatmap dots grid (30 columns x 7 rows)
    start_grid_x = 76
    start_grid_y = 548
    step_x = 13.5
    step_y = 13.0
    dot_radius = 4.2
    
    for i, day in enumerate(contributions[:210]):
        col = i // 7
        row = i % 7
        cx = start_grid_x + col * step_x
        cy = start_grid_y + row * step_y
        lvl = day.get("level", 0)
        lvl = min(lvl, len(heatmap_palette) - 1)
        color = heatmap_palette[lvl]
        
        # Subtle glow stroke on highest levels
        if lvl >= 4:
            svg.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_radius}" fill="{color}" stroke="#ffccd5" stroke-width="0.6" stroke-opacity="0.9"/>')
        else:
            svg.append(f'  <circle cx="{cx:.1f}" cy="{cy:.1f}" r="{dot_radius}" fill="{color}"/>')
            
    # Daily Stats to the right of heatmap
    svg.append(f'  <text x="530" y="556" class="stat-lg">{daily_stats["peak_value"]}</text>')
    svg.append(f'  <text x="592" y="556" class="stat-unit">{daily_stats["peak_day"]}</text>')
    svg.append(f'  <text x="530" y="574" class="stat-desc">{daily_stats["peak_sub"]}</text>')
    
    svg.append(f'  <text x="530" y="612" class="stat-md">{daily_stats["per_active"]}</text>')
    svg.append(f'  <text x="530" y="628" class="stat-desc">per active day</text>')
    
    svg.append(f'  <text x="680" y="612" class="stat-md">{daily_stats["median_day"]}</text>')
    svg.append(f'  <text x="680" y="628" class="stat-desc">median day</text>')
    svg.append('</g>')
    
    # Divider 4
    svg.append('<line x1="42" y1="652" x2="848" y2="652" stroke="#1c2128" stroke-width="1"/>')
    
    # ================= FOOTER LINKS =================
    svg.append('<g class="font-sans">')
    svg.append('  <text x="445" y="684" text-anchor="middle">')
    links = [
        ("mohitxcodes.in", "https://mohitxcodes.in"),
        ("insighted", "https://github.com/mohitxcodes/InsightEd"),
        ("linkedin", "https://linkedin.com/in/mohitxcodes"),
        ("x.com", "https://x.com/mohitxcodes"),
        ("contact@mohitxcodes.in", "mailto:contact@mohitxcodes.in"),
        ("tokenmaxxing", "https://tokenmaxxing.sh")
    ]
    for i, (label, url) in enumerate(links):
        svg.append(f'    <tspan class="footer-link"><a href="{url}" target="_blank" fill="#58a6ff">{label}</a></tspan>')
        if i < len(links) - 1:
            svg.append('    <tspan class="footer-sep"> • </tspan>')
    svg.append('  </text>')
    svg.append('</g>')
    
    svg.append('</svg>')
    
    with open(output_path, "w") as f:
        f.write("\n".join(svg))
        
    print(f"Successfully generated {output_path}")

if __name__ == "__main__":
    generate_svg()

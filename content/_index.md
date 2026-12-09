---
# =============================================================================
# HOMEPAGE - Gallery-Style Academic Website
# =============================================================================
# Design: Clean, calm, curated - like an art gallery
# Palette: Muted tropical (soft seafoam, sage, sand, near-white)
# Typography: Strong hierarchy, generous whitespace
# =============================================================================

title: ""
date: 2024-01-01
type: landing

sections:

  # ===========================================================================
  # SECTION 1: ABOUT ME (Combined Hero + Bio)
  # ===========================================================================
  - block: markdown
    id: about
    content:
      title: ""
      text: |
        <script>
          // Each menu heading now opens its own page. Older links that point to a
          // section of the former one-page site (for example yeridu.com/#research)
          // are sent to the page that now holds that section.
          (function () {
            var moved = {"#methods": "/research/", "#research": "/research/", "#publications": "/publications/", "#coming-soon": "/forthcoming/", "#experience": "/journey/", "#fieldwork": "/forthcoming/", "#teaching": "/vision/", "#blog": "/blog/", "#contact": "/contact/"};
            var target = moved[window.location.hash];
            if (target) { window.location.replace(target + window.location.hash); }
          })();
        </script>

        <div style="max-width: 800px; margin: 0 auto; padding: 40px 20px;">

        <!-- Profile Image -->
        <div style="display: flex; justify-content: center; align-items: center; margin-bottom: 32px;">
          <img src="/project/MarioMorales_Portrait.jpg" alt="Portrait of Mario Morales - Photo credit: Personal collection" style="width: 200px; height: 200px; border-radius: 50%; object-fit: cover; border: 4px solid #c65d3b; box-shadow: 0 4px 12px rgba(0,0,0,0.1); display: block; margin: 0 auto;">
        </div>

        <div style="text-align: center; margin-bottom: 40px;">
          <h1 style="font-size: 2.2rem; font-weight: 300; color: #c65d3b; margin-bottom: 8px; letter-spacing: -0.5px;">Mario Morales</h1>
          <p style="font-size: 1.1rem; color: #4a5568; margin-bottom: 4px;">Postdoctoral Research Associate I</p>
          <p style="font-size: 1rem; color: #718096; margin-bottom: 4px;">PhD in Health Behavior and Health Promotion</p>
          <p style="font-size: 1rem; color: #718096;">Certificate in Computational Social Science</p>
        </div>

        <p style="font-size: 1.15rem; line-height: 1.8; color: #2d3748; text-align: center; margin-bottom: 32px; font-style: italic;">
          Weaving ethnographic depth with computational precision to understand and prevent health and environmental risks across borders.
        </p>

        <p style="font-size: 1rem; line-height: 1.8; color: #4a5568; text-align: center; margin-bottom: 16px;">
          I study gender-based violence, substance use, mental health, and environmental health using mixed methods across the US, Mexico, Belize and South Africa.
        </p>

        <p style="font-size: 0.95rem; line-height: 1.8; color: #718096; text-align: center; margin-bottom: 40px;">
          My training spans anthropology, demography, government, and public policy.
        </p>

        <!-- Social/Professional Links -->
        <div style="display: flex; justify-content: center; gap: 24px; flex-wrap: wrap;">
          <a href="mailto:mariomorales@arizona.edu" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem; display: flex; align-items: center; gap: 6px;">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M4 4h16c1.1 0 2 .9 2 2v12c0 1.1-.9 2-2 2H4c-1.1 0-2-.9-2-2V6c0-1.1.9-2 2-2z"/><polyline points="22,6 12,13 2,6"/></svg>
            Email
          </a>
          <a href="https://scholar.google.com/citations?user=bwQgsbcAAAAJ&hl=en" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem;">
            Google Scholar
          </a>
          <a href="https://orcid.org/0000-0002-0576-8655" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem;">
            ORCID
          </a>
          <a href="https://github.com/yeridu" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem;">
            GitHub
          </a>
          <a href="https://www.linkedin.com/in/mario-morales-516ab97a/" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem;">
            LinkedIn
          </a>
          <a href="/cv/" style="color: #4a7c59; text-decoration: none; font-size: 0.9rem;">
            CV
          </a>
        </div>

        </div>
    design:
      columns: "1"
      spacing:
        padding: ["80px", "0", "60px", "0"]
      background:
        color: "#fdfdfb"

---

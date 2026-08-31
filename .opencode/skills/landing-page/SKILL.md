---
name: landing-page
description: Use when the user wants to create, generate, or design a landing page, sales page, or any marketing page with HTML/CSS.
---

# Landing Page Generator

This skill helps create modern, responsive landing pages using HTML and CSS.

## Workflow

1. Ask the user for:
   - The product/service name
   - Main headline (hero text)
   - Key features or benefits (3-6 items)
   - Call-to-action text (e.g., "Sign Up", "Buy Now")
   - Color scheme preference (or use default modern palette)
   - Any specific sections needed (testimonials, pricing, FAQ, etc.)

2. Generate a single-file HTML landing page with:
   - Mobile-responsive design
   - Modern CSS (flexbox/grid, smooth transitions)
   - Clean, semantic HTML5 structure
   - No external dependencies (pure HTML/CSS)

## Output Structure

```html
<!DOCTYPE html>
<html lang="pt-BR">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>[Product Name]</title>
    <style>
        /* CSS here */
    </style>
</head>
<body>
    <header> <!-- Navigation --> </header>
    <main>
        <section class="hero"> <!-- Hero section --> </section>
        <section class="features"> <!-- Features/Benefits --> </section>
        <section class="testimonials"> <!-- Social proof --> </section>
        <section class="cta"> <!-- Call to action --> </section>
    </main>
    <footer> <!-- Footer --> </footer>
</body>
</html>
```

## Default Color Palette

- Primary: #2563eb (blue)
- Secondary: #7c3aed (purple)
- Accent: #06b6d4 (cyan)
- Dark: #1e293b
- Light: #f8fafc

## Notes

- Always generate mobile-first responsive design
- Use CSS variables for easy color customization
- Include smooth scroll behavior
- Ensure good contrast for accessibility

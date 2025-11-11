#!/usr/bin/env python3
"""
Script to render Mermaid diagram files (.mmd) to PNG images using Playwright
"""
import asyncio
import os
from pathlib import Path
from playwright.async_api import async_playwright

async def render_mermaid_to_png(mermaid_code, output_path):
    """Render a single Mermaid diagram to PNG"""
    html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <script type="module">
        import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.esm.min.mjs';
        mermaid.initialize({{ 
            startOnLoad: true,
            theme: 'default',
            securityLevel: 'loose',
            flowchart: {{ useMaxWidth: false }}
        }});
    </script>
    <style>
        body {{
            margin: 0;
            padding: 20px;
            background: white;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
        }}
        .mermaid {{
            background: white;
        }}
    </style>
</head>
<body>
    <div class="mermaid">
{mermaid_code}
    </div>
</body>
</html>
"""
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1920, 'height': 1080})
        
        # Set content and wait for mermaid to render
        await page.set_content(html_content)
        await page.wait_for_timeout(2000)  # Wait for mermaid to render
        
        # Find the rendered diagram element
        try:
            diagram = await page.query_selector('.mermaid')
            if diagram:
                # Take screenshot of the diagram element
                await diagram.screenshot(path=str(output_path))
            else:
                print(f"Warning: Could not find rendered diagram for {output_path}")
        except Exception as e:
            print(f"Error rendering {output_path}: {e}")
        
        await browser.close()

async def render_directory(input_dir, output_dir, model_name):
    """Render all .mmd files in a directory"""
    input_path = Path(input_dir)
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    mmd_files = list(input_path.glob("*.mmd"))
    total = len(mmd_files)
    
    print(f"\n{model_name.upper()}: Rendering {total} mermaid files...")
    
    for idx, mmd_file in enumerate(mmd_files, 1):
        print(f"  [{idx}/{total}] Rendering {mmd_file.name}...")
        
        # Read mermaid code
        with open(mmd_file, 'r', encoding='utf-8') as f:
            mermaid_code = f.read()
        
        # Generate output filename (replace .mmd with .png)
        output_file = output_path / mmd_file.name.replace('.mmd', '.png')
        
        # Render to PNG
        try:
            await render_mermaid_to_png(mermaid_code, output_file)
            print(f"    ✓ Saved to {output_file}")
        except Exception as e:
            print(f"    ✗ Error: {e}")

async def main():
    """Main function"""
    base_dir = Path(__file__).parent
    output_base = base_dir / "output"
    
    # Render GPT-5 outputs
    gpt_input = output_base / "gpt5"
    gpt_output = output_base / "images_gpt5"
    if gpt_input.exists():
        await render_directory(gpt_input, gpt_output, "gpt-5")
    
    # Render Claude outputs
    claude_input = output_base / "claude"
    claude_output = output_base / "images_claude"
    if claude_input.exists():
        await render_directory(claude_input, claude_output, "claude")
    
    print("\n✓ Rendering complete!")
    print(f"  GPT-5 images: {gpt_output}")
    print(f"  Claude images: {claude_output}")

if __name__ == "__main__":
    asyncio.run(main())

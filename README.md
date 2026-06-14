╔══════════════════════════════════════════════════════╗
║  BlackMosaic — Product Uploader                       ║
║  Adds all 27 products WITH images to your Shopify     ║
╚══════════════════════════════════════════════════════╝

WHAT THIS DOES:
  - Creates all 27 bathroom set products in your Shopify store
  - Attaches the correct image to each product  
  - Sets price to $39.99 / compare-at $55.00
  - Adds all product descriptions, tags, and SEO
  - Creates 6 collections (Queen Energy, King Energy, etc.)
  - Creates discount codes (BUNDLE2, BUNDLE3, etc.)
  - Takes about 3-4 minutes to run

SETUP (one time — takes 3 minutes):

STEP 1 — Install Node.js
  Download from: https://nodejs.org
  Install the LTS version

STEP 2 — Get your Shopify API Token
  1. Go to: https://jzy0wq-7u.myshopify.com/admin/settings/apps
  2. Click "Develop apps" → "Create an app"
  3. Name it: BlackMosaic Uploader → Create app
  4. Click "Configure Admin API scopes"
  5. Check: write_products, read_products, write_inventory, write_content
  6. Click Save → Install app
  7. Copy the token (starts with shpat_...)

STEP 3 — Add your token
  Open upload.js in any text editor (Notepad is fine)
  Find this line:
    const ACCESS_TOKEN = 'YOUR_ADMIN_API_ACCESS_TOKEN';
  Replace YOUR_ADMIN_API_ACCESS_TOKEN with your real token
  Save the file

STEP 4 — Run it
  Open Terminal (Mac/Linux) or Command Prompt (Windows)
  Navigate to this folder:
    cd Desktop/BlackMosaic_Uploader
  Install dependencies (one time only):
    npm install
  Run the uploader:
    node upload.js

STEP 5 — Watch it work
  You'll see each product being created with its image
  Takes about 3-4 minutes for all 27 products
  When done: "UPLOAD COMPLETE"

AFTER RUNNING:
  Go to your Shopify Admin → Products
  All 27 products should be there with images
  Your collections will auto-populate
  Your discount codes will be active

SUPPORT:
  Email: blackmosaicweare@gmail.com


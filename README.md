# Rapha Senior Independence Shared Living

A Flask website for Rapha Senior Independence Shared Living.

## Run locally

1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:

   ```powershell
   py -m pip install -r requirements.txt
   ```

4. Start the development server:

   ```powershell
   py app.py
   ```

5. Open <http://127.0.0.1:5000/>.

## Pages

- `/` — Home, FAQs, and Contact
- `/about` — About Us
- `/housing` — Housing, independent living, transportation, and resident information
- `/meals` — Meals and Food Services

## Deploy to Cloudflare Pages

The site is informational and does not need a running application server. The
static build renders the Flask templates into files that can be served without
a sleeping service.

1. Create a Cloudflare Pages project connected to this GitHub repository.
2. Set the build command to `python -m pip install -r requirements.txt && python build_static.py`.
3. Set the build output directory to `dist`.
4. After the first successful deployment, add your custom domain in the Pages
   project settings and follow Cloudflare's DNS instructions.

The custom domain remains registered to you. Before changing nameservers, copy
any existing DNS records you need (for example, email records) into Cloudflare.
Keep the Render service available until the Cloudflare deployment and domain
have both been tested.

To build locally, install the requirements and run `python build_static.py`.
The generated site is written to `dist/`.

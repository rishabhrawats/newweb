# Project Umeed Website PRD

## Original Problem Statement
Build a high-converting, premium, storytelling-led ecommerce website for Project Umeed, an ethical lifestyle brand founded by Sara. The brand works with 20 women artisans from Kutch to create sustainable handcrafted textile products across Tote Bags, Pouches, Keychains, and Pencil Boxes, with Tote Bags as the hero category. The website must position Project Umeed as a premium ethical lifestyle brand, not a charity, and support buying, WhatsApp ordering, gifting inquiries, collaboration, support, and storytelling around women-led craft, independence, cultural identity, sustainability, and long-term market access.

## Architecture Decisions
- Full-stack React + FastAPI + MongoDB application.
- Frontend uses React Router for all requested pages and REACT_APP_BACKEND_URL for API calls.
- Backend exposes product catalog, category, impact, contact config, order, and inquiry APIs under /api.
- MongoDB stores order requests and inquiry submissions; product/category content is curated seed content in backend for fast launch.
- Checkout flow creates an order request, then provides WhatsApp confirmation as requested.
- Product visuals are textile-pattern placeholders until real Project Umeed product photography is provided.

## User Personas
- Conscious luxury buyers looking for premium handmade ethical lifestyle products.
- Gifting customers seeking meaningful festive, wedding, event, or personal gifts.
- Corporate gifting teams needing premium, ethical, women-led impact gifts.
- Boutique buyers and retailers looking for craft-led collections.
- International customers interested in Indian textile craft from Kutch.
- Supporters/collaborators who want to help create market access for artisans.

## Core Requirements
- Premium, minimal, warm, cultural, editorial look using khaki green, warm beige, soft sand, off-white, and black/deep charcoal.
- Strong homepage journey: luxury, story, trust, pride, connection, action.
- Full pages: Home, Shop, Tote Bags, Pouches, Keychains, Pencil Boxes, About, Meet the Artisans, Sustainability, Impact, Corporate Gifting, Founder’s Note, Collaborate, Contact.
- Product pages with description, use case, materials, sustainability note, artisan story, care, price, cart, WhatsApp order, preorder, gifting suitability, related products.
- Multiple conversion paths: buy, WhatsApp order, preorder, gifting inquiry, support, collaborate, follow/contact.
- Empowering storytelling; avoid charity/sympathy language.

## Implemented — 2026-05-13
- Built complete premium ecommerce/storytelling website with responsive navigation, mobile menu, editorial homepage, all requested content pages, category pages, shop, and product detail pages.
- Implemented cart, quantity controls, checkout form, backend order creation, and WhatsApp confirmation link.
- Implemented gifting, support, collaboration, and contact inquiry forms backed by MongoDB.
- Added curated Project Umeed product/category catalog with textile placeholder visuals, impact metrics, artisan stories, sustainability content, founder note, and premium CTAs.
- Verified backend APIs, checkout flow, inquiry flow, desktop/mobile rendering, mobile overflow fix, and required navigation links.

## Prioritized Backlog
### P0
- Replace placeholder WhatsApp, Instagram, and email with Sara/Project Umeed’s real contact details.
- Replace textile placeholder visuals with real product/category photography.

### P1
- Add admin-friendly product management for prices, stock, photos, and new collections.
- Add shipping/payment workflow if Project Umeed wants online payment instead of WhatsApp confirmation.
- Add Instagram feed or social proof/testimonials once assets are available.

### P2
- Add SEO metadata per page and product schema markup.
- Add boutique/corporate lead segmentation and downloadable gifting catalog.
- Add multi-currency/international inquiry support.

## Next Tasks
1. Collect real WhatsApp number, Instagram handle, email, and product photos.
2. Upload real product photos and refine product pricing/stock.
3. Add social proof, testimonials, artisan photos, and gifting catalog once available.

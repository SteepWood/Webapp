# SteepWood Blog Batch 5 - per-post image subjects (alt text = subject line).
# Order of slots: hero, og, inline-01, inline-02, inline-wide.
# The hero subject is replaced at build time by the post's frontmatter hero.alt.
# env: workshop | home | site | commercial | outdoor | industrial
# region: key into REGION in build_image_pack.py (or None)
# READY lists (slug, slot) pairs supplied as owner photos (prepared by prepare_user_photos.py).
# Their subjects describe the owner photo exactly. Everything else is generated in Phase 2.

POSTS = {
"office-fitout-north-sydney": ("commercial", "north-sydney", "North Sydney", [
  "HERO",
  "Boardroom with a long timber table, slatted timber wall and city skyline at dusk",
  "Close detail of an oak veneer reception counter edge meeting a pale porcelain top",
  "Meeting room credenza with ventilated timber doors below a wall-mounted screen",
  "Finished North Sydney office breakout kitchenette with timber joinery and harbour light"]),
"outdoor-kitchen-newcastle": ("outdoor", "newcastle", "Newcastle", [
  "HERO",
  "Covered alfresco kitchen with a slatted timber island, built-in barbecue and Norfolk pine at sunset",
  "Close detail of a marine-grade cabinet door with stainless steel hinge and sealed edge",
  "Outdoor kitchen bench with built-in sink and timber cabinetry beside a sliding door",
  "Finished Newcastle backyard outdoor kitchen and dining area on a hardwood deck"]),
"custom-kitchens-terrigal-erina": ("home", "central-coast", "Terrigal", [
  "HERO",
  "Oak kitchen with a long island, pendant lights and bar stools beside garden glazing",
  "Close detail of a porcelain benchtop edge on an oak island cabinet",
  "Butler's pantry with oak open shelving and a second sink in a Central Coast home",
  "Finished Terrigal kitchen opening onto a deck with bushland and ocean glimpses"]),
"deck-builders-port-stephens": ("outdoor", "port-stephens", "Port Stephens", [
  "HERO",
  "Spotted gum deck with wide timber steps down to a sandy coastal garden",
  "Close detail of hardwood deck boards fixed with 316 stainless steel screws",
  "Deck subframe on screw piles above sandy ground on a Port Stephens block",
  "Finished Port Stephens deck with outdoor dining and the bay beyond"]),
"bar-fitout-sydney": ("commercial", "sydney", "Sydney", [
  "HERO",
  "Dark timber bar with lit back-bar bottle shelving, bar stools and pendant lights",
  "Close detail of a hardwood bar top edge and brass foot rail",
  "Upholstered banquette with timber base and wall panelling in a Sydney bar",
  "Finished Sydney small bar with warm lighting, timber bar counter and lounge seating"]),
"home-office-joinery-hills-district": ("home", "hills", "Hills District", [
  "HERO",
  "Built-in timber bookshelves around a leather window seat with garden glazing",
  "Close detail of a cable grommet and soft-close drawer in an oak veneer desk",
  "Built-in oak desk under a window in a Hills District study with open shelving",
  "Floor-to-ceiling timber bookshelves with a library ladder beside an open-plan living area"]),
"office-fitout-wollongong": ("commercial", "wollongong", "Wollongong", [
  "HERO",
  "Curved fluted timber reception counter with concealed lighting and a pebble water feature",
  "Close detail of laminate kitchenette benchtop and soft-close drawer in an office",
  "Full-height timber storage wall with mixed open and closed cabinets in an office",
  "Finished Wollongong office with timber joinery, meeting room glazing and escarpment light"]),
"shop-fitout-penrith": ("commercial", "penrith", "Penrith", [
  "HERO",
  "Curved timber service counter with an accessible lower section in a retail shop",
  "Close detail of adjustable timber shelving on black steel brackets",
  "Mobile timber display island on castors in a Western Sydney boutique",
  "Finished Penrith shop interior with timber display walls and warm lighting"]),
"cellar-door-fitout-hunter-valley": ("commercial", "hunter", "Hunter Valley", [
  "HERO",
  "Timber wine wall with lit bottle racking and a fluted island in a tasting room",
  "Close detail of a hardwood tasting bar top with wine glasses and a sealed finish",
  "Timber retail display table with gift shelving in a winery cellar door",
  "Finished Hunter Valley cellar door with tasting bar and vineyard views through glazing"]),
"deck-builders-central-coast": ("outdoor", "central-coast", "Central Coast", [
  "HERO",
  "Raised blackbutt deck with timber stairs on a steep Central Coast block",
  "Close detail of hardwood deck boards with even gaps and stainless steel screws",
  "Deck balustrade with timber posts and stainless steel wire above bushland",
  "Finished Central Coast deck with outdoor dining and spotted gums beyond"]),
"kitchen-installation-port-stephens": ("home", "port-stephens", "Port Stephens", [
  "HERO",
  "Newly installed white shaker kitchen cabinets in a Port Stephens coastal home",
  "Close detail of a stainless steel hinge on a moisture-resistant cabinet carcass",
  "Installer's hands levelling a base cabinet with a spirit level on site",
  "Completed Port Stephens kitchen with porcelain benchtop and water view beyond"]),
"timber-slat-wall-sydney": ("home", "sydney", "Sydney", [
  "HERO",
  "Curved timber slat wall with a concealed door and soft lighting at the base",
  "Hands oiling a timber slat panel with a cloth on a workshop bench",
  "Entry foyer with a timber slat wall, a hidden door, a leather bench and a skylight",
  "Floating timber staircase with glass balustrade beside a full-height timber slat wall"]),
"reception-desk-sydney": ("commercial", "sydney", "Sydney", [
  "HERO",
  "Curved fluted timber reception desk with leather chairs in a Sydney office foyer",
  "Hands planing a fluted timber panel with a set of calipers on the bench",
  "Accessible lower section of a timber reception counter with knee clearance",
  "Finished Sydney office reception with a fluted desk and a slatted logo wall"]),
"barber-shop-fitout-newcastle": ("commercial", "newcastle", "Newcastle", [
  "HERO",
  "Timber barber stations with arched mirrors and leather barber chairs",
  "Close detail of a barber station drawer with clipper holders and an internal power outlet",
  "Lit timber retail shelving with grooming products beside a barber shop counter",
  "Finished Newcastle barber shop with timber stations and a built-in waiting bench"]),
}

READY = {
 ("office-fitout-north-sydney", "hero"), ("office-fitout-north-sydney", "og"),
 ("outdoor-kitchen-newcastle", "hero"), ("outdoor-kitchen-newcastle", "og"),
 ("custom-kitchens-terrigal-erina", "hero"), ("custom-kitchens-terrigal-erina", "og"),
 ("bar-fitout-sydney", "hero"), ("bar-fitout-sydney", "og"),
 ("home-office-joinery-hills-district", "hero"), ("home-office-joinery-hills-district", "og"),
 ("home-office-joinery-hills-district", "inline-wide"),
 ("office-fitout-wollongong", "hero"), ("office-fitout-wollongong", "og"),
 ("cellar-door-fitout-hunter-valley", "hero"), ("cellar-door-fitout-hunter-valley", "og"),
 ("timber-slat-wall-sydney", "hero"), ("timber-slat-wall-sydney", "og"),
 ("timber-slat-wall-sydney", "inline-01"), ("timber-slat-wall-sydney", "inline-02"),
 ("timber-slat-wall-sydney", "inline-wide"),
 ("reception-desk-sydney", "hero"), ("reception-desk-sydney", "og"),
 ("reception-desk-sydney", "inline-01"),
 ("barber-shop-fitout-newcastle", "hero"), ("barber-shop-fitout-newcastle", "og"),
}

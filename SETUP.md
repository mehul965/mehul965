# Neon GitHub Profile README Kit

## Steps (Hinglish)

1. GitHub par ek **naya public repo** banao jiska naam **bilkul tumhare username jaisa** ho
   (e.g. username `rahul123` -> repo `rahul123`). Isme "Add a README" tick mat karna.
2. `profile.json` kholo aur apni details bharo
   (`YOUR_...` wali saari values badlo: username, naam, socials, projects, repos, skills...).
3. Terminal me chalao:
   ```bash
   python generate.py
   ```
   Isse `README.md` aur `assets/` (banner, dividers, section headers, focus card) ban jayenge.
4. Is poore folder ko us repo me push karo:
   ```bash
   git init
   git add .
   git commit -m "Add profile README"
   git branch -M main
   git remote add origin https://github.com/<username>/<username>.git
   git push -u origin main
   ```
5. Repo me **Settings -> Actions -> General -> Workflow permissions -> Read and write** kar do,
   phir **Actions -> Generate Snake Animation -> Run workflow** chalao.
   Isse `output` branch ban jayegi aur README ka snake animation dikhne lagega.
6. Apna profile page (`github.com/<username>`) refresh karo. Done!

## Customize karna
- Skill badge format: `"React"` (auto logo), `"Next.js:nextdotjs:white"` (naam:logo-slug:colour),
  `"RAG::"` (bina logo). Logo slugs: https://simpleicons.org
- Projects me `"live": ""` chhodo to Live Demo button nahi dikhega.
- Colours `generate.py` ke upar (CYAN, PURPLE, ...) se badal sakte ho.
- Profile.json badalne ke baad bas `python generate.py` dobara chalao.

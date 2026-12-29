# Big Sky Steam Cleaning website
Everything that changes is at the top of `_build/build.py`. Edit it, then run `python _build/build.py`.
## Launch day
1. Set `PHONE`, `TOWNS`, `SAMEAS`, `PIXEL_ID`, `GA_ID`, and `LAUNCH = True` (this turns off "noindex"). The phone number is also in `script.js`.
2. Rename `CNAME.ready` to `CNAME`, publish, point the domain at GitHub Pages, turn on HTTPS.
3. Send one test through the quote form. FormSubmit emails evofmt@gmail.com an activation link. Anthony clicks it, then send a second test and confirm it arrives. Leads don't arrive until this is done.
4. Google verified? Put the review link in `REVIEW_URL` and rebuild. The card's QR code already points at `/review/`.
5. Submit the sitemap in Search Console and Bing. Add a link to this site on evofmontana.com.
6. Check: `python -m http.server 8822`, then `python _build/check.py`

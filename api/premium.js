// Unlocks Premium effect code for a paid Stripe Checkout session.
// Needs STRIPE_SECRET_KEY in the Vercel project's environment variables.
// Optional: PREMIUM_LINK_ID (the Stripe Payment Link id, plink_...) to accept only that link's purchases.
const fs = require('fs');
const path = require('path');

module.exports = async (req, res) => {
  res.setHeader('Cache-Control', 'private, no-store');
  const id = String((req.query && req.query.session_id) || '');
  if (!/^cs_(live|test)_[A-Za-z0-9]+$/.test(id)) return res.status(400).json({ ok: false, error: 'bad_session' });
  const key = process.env.STRIPE_SECRET_KEY;
  if (!key) return res.status(503).json({ ok: false, error: 'not_configured' });
  try {
    const r = await fetch('https://api.stripe.com/v1/checkout/sessions/' + encodeURIComponent(id), {
      headers: { Authorization: 'Bearer ' + key }
    });
    if (!r.ok) return res.status(402).json({ ok: false, error: 'not_found' });
    const s = await r.json();
    const linkOk = !process.env.PREMIUM_LINK_ID || s.payment_link === process.env.PREMIUM_LINK_ID;
    if (s.payment_status !== 'paid' || !linkOk) return res.status(402).json({ ok: false, error: 'unpaid' });
    const code = JSON.parse(fs.readFileSync(path.join(process.cwd(), 'premium', 'code.json'), 'utf8'));
    return res.status(200).json({ ok: true, code });
  } catch (e) {
    return res.status(500).json({ ok: false, error: 'server' });
  }
};

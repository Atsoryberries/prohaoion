// Optional neural Japanese TTS endpoint for Vercel serverless functions.
// Configure ELEVENLABS_API_KEY and ELEVENLABS_VOICE_ID in Vercel Project Settings > Environment Variables.
// No provider secret is exposed to the browser.
export default async function handler(req, res) {
  if (req.method !== 'POST') return res.status(405).json({ error: 'Method not allowed' });
  const { text } = req.body || {};
  if (typeof text !== 'string' || !text.trim() || text.length > 1200) return res.status(400).json({ error: 'Text must be 1-1200 characters.' });
  const key = process.env.ELEVENLABS_API_KEY;
  const voice = process.env.ELEVENLABS_VOICE_ID;
  if (!key || !voice) return res.status(503).json({ error: 'Neural TTS is not configured.' });
  try {
    const upstream = await fetch(`https://api.elevenlabs.io/v1/text-to-speech/${encodeURIComponent(voice)}`, {
      method: 'POST',
      headers: { 'xi-api-key': key, 'Content-Type': 'application/json', 'Accept': 'audio/mpeg' },
      body: JSON.stringify({ text: text.trim(), model_id: 'eleven_multilingual_v2', voice_settings: { stability: 0.48, similarity_boost: 0.78 } })
    });
    if (!upstream.ok) return res.status(502).json({ error: 'Speech provider error.' });
    const audio = Buffer.from(await upstream.arrayBuffer());
    res.setHeader('Content-Type', 'audio/mpeg');
    res.setHeader('Cache-Control', 'no-store');
    return res.status(200).send(audio);
  } catch (error) { return res.status(500).json({ error: 'Speech generation failed.' }); }
}

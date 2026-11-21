# Instagram Reels Automation Setup Guide (From Zero to Auto-Upload)

This guide documents every step from scratch to connect your **Instagram** account to **Meta Graph API** and auto-upload Shorts/Reels from this workspace using `scripts/instagram_upload.py`.

---

## Step 1: Prepare Your Instagram & Facebook Accounts
Meta's publishing API **requires** an Instagram **Professional** account linked to a **Facebook Page** (linking only to a personal Facebook Profile in Accounts Centre is not enough).

1. **Switch Instagram to a Professional Account (Free):**
   - Open Instagram → **Settings → Account type and tools → Switch to professional account**.
   - Choose **Creator** or **Business** (Category: *Education*) → Done.
2. **Create a Facebook Page (under your Facebook Profile):**
   - Go to `https://www.facebook.com/pages/create` while logged in as your Facebook profile (`Angenzwadi Sts`).
   - Page Name: `Angenzwadi` · Category: `Education` → **Create Page**.
3. **Link Your Instagram Account to That Facebook Page:**
   - Switch into your new **Facebook Page** (`Angenzwadi`).
   - Go to **Settings → Linked Accounts → Instagram → Connect account** → log in to `@angenzwadi` and confirm.

---

## Step 2: Create a Meta Developer App
1. Go to `https://developers.facebook.com/` → **My Apps → Create App**.
2. **App details:**
   - App name: e.g. `genzwadi automation`
   - App contact email: your email (e.g. `angenzwadi@gmail.com`) → **Next**.
3. **Use cases:**
   - Filter by **Content management** → check **Manage messaging & content on Instagram** → **Next**.
4. **Business / Requirements / Overview:**
   - Leave Business unselected (or select your Business Portfolio if you have one) → **Next** → **Create app**.

---

## Step 3: Add Required Instagram Permissions
1. On your App Dashboard, click **Customize the Manage messaging & content on Instagram use case** (or **Use cases → Customize**).
2. Click **API setup with Facebook login**.
3. Under **1. Add required permissions → Manage content on Instagram**, click the blue **`Add required content permissions`** button.
   This enables:
   - `instagram_basic`
   - `instagram_content_publish`
   - `pages_show_list`
   - `pages_read_engagement`
   - `business_management`

---

## Step 4: Generate Your Access Token in Graph API Explorer
1. In the top menu bar of `developers.facebook.com`, click **Tools → Graph API Explorer**.
2. On the right panel:
   - **Meta App:** select `genzwadi automation`.
   - **Add a Permission:** ensure all 5 permissions are added:
     - `pages_show_list`
     - `pages_read_engagement`
     - `business_management`
     - `instagram_basic` (under *Other* or search `instagram`)
     - `instagram_content_publish` (under *Other* or search `instagram`)
3. Click **`Generate Access Token`**.
4. In the Meta login popup:
   - Select **Opt in to all current and future Pages** (make sure your `Angenzwadi` **Facebook Page** is checked!) → **Continue**.
   - Select your **Instagram account (`@angenzwadi`)** → **Continue → Save → Got it**.
5. Copy the **Access Token** from the top box.

---

## Step 5: Save Token & Verify Connection in This Workspace
1. Save the token into `.instagram_config.json` (already gitignored):
   ```json
   {
     "access_token": "YOUR_ACCESS_TOKEN_HERE"
   }
   ```
2. Run the verification command:
   ```bash
   python3 scripts/instagram_upload.py --check
   ```
   Expected output when properly linked:
   ```text
   Page: Angenzwadi (<page_id>) -> IG: @angenzwadi (<ig_user_id>)
   ```

---

## Step 6: Upload Any Short (`.mp4`) as an Instagram Reel
`scripts/instagram_upload.py` uses Meta's **resumable local upload (`rupload.facebook.com`)**, so it uploads local `.mp4` files directly from `ALL_SHORTS_MP4/` without needing an external file server:

```bash
python3 scripts/instagram_upload.py \
  --video videos/shorts_ch6_control_coordination/ALL_SHORTS_MP4/short1_reflex_arc.mp4 \
  --caption "Why You Pull Your Hand Away BEFORE Feeling Pain! #Shorts #Class10Science #Biology"
```

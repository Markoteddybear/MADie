# Wiring the contact form to a Google Sheet

No mail server or paid service needed. A Google Apps Script sits on top of a Google Sheet,
receives each enquiry, appends a row — and (optionally) emails you. Free, ~10 minutes.

## 1. Create the sheet

1. Go to <https://sheets.google.com> and create a blank spreadsheet. Name it e.g. **MADie enquiries**.
2. In row 1, add these headers (exactly, left to right):

   | A | B | C | D | E | F |
   |---|---|---|---|---|---|
   | Received | Name | Company | Email | Message | Page |

## 2. Add the script

1. In the sheet: **Extensions → Apps Script**.
2. Delete whatever is in `Code.gs` and paste this in:

```javascript
// MADie enquiry receiver. Deploy as a Web App (see step 3).
var NOTIFY_EMAIL = 'markoteddybear@gmail.com'; // set '' to turn off email alerts

function doPost(e) {
  try {
    var data = JSON.parse(e.postData.contents);
    var sheet = SpreadsheetApp.getActiveSpreadsheet().getSheets()[0];
    sheet.appendRow([
      new Date(),
      data.name || '',
      data.company || '',
      data.email || '',
      data.message || '',
      data.page || ''
    ]);

    if (NOTIFY_EMAIL) {
      MailApp.sendEmail({
        to: NOTIFY_EMAIL,
        subject: 'New MADie enquiry — ' + (data.name || 'someone'),
        replyTo: data.email || '',
        body: 'Name: ' + (data.name || '') +
            '\nCompany: ' + (data.company || '') +
            '\nEmail: ' + (data.email || '') +
            '\nPage: ' + (data.page || '') +
            '\n\n' + (data.message || '')
      });
    }
    return json({ ok: true });
  } catch (err) {
    return json({ ok: false, error: String(err) });
  }
}

function doGet() { return json({ ok: true, note: 'MADie enquiry endpoint is live.' }); }

function json(obj) {
  return ContentService.createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}
```

3. **Save** (the disk icon).

## 3. Deploy it as a Web App

1. Click **Deploy → New deployment**.
2. Gear icon → **Web app**.
3. Set:
   - **Execute as:** *Me*
   - **Who has access:** *Anyone*  ← must be "Anyone", or the site can't reach it.
4. **Deploy.** Google will ask you to **authorise** — approve it (it's your own script;
   the "unverified" warning is normal — click *Advanced → Go to project → Allow*).
5. Copy the **Web app URL**. It looks like:
   `https://script.google.com/macros/s/AKfy…long…/exec`

## 4. Paste the URL into the site

Open `assets/site.js`, find this line near the bottom:

```javascript
var FORM_ENDPOINT = '';
```

Put your URL between the quotes:

```javascript
var FORM_ENDPOINT = 'https://script.google.com/macros/s/AKfy…/exec';
```

Save, then commit and push (`git add assets/site.js && git commit -m "Wire contact form" && git push`).
That's it — submissions now land in your sheet, and you get an email per enquiry.

## Test it

Open the live Contact page, send yourself a test enquiry, and check the sheet gets a new row.
While `FORM_ENDPOINT` is still empty the form *simulates* success (so the page is testable)
and logs a warning in the browser console — that's expected until you paste the URL.

## Notes

- **Changing the script later?** Each edit needs **Deploy → Manage deployments → Edit → New
  version** to take effect. (A brand-new deployment gives a *new* URL you'd have to re-paste.)
- **Spam:** the form already has a hidden honeypot field; obvious bots are dropped silently.
  If spam still gets through, add a reCAPTCHA later.
- **POPIA:** once this is collecting names and emails, you need a short privacy policy and a
  line of consent near the form. Ask me and I'll add both.

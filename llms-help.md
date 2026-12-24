# Click2Call Help Centre — full text of every guide

Click2Call is an Australian Cloud PBX, VoIP and AI voice provider (Bcom Services Pty Ltd, ABN 92 636 893 108). This file contains the complete text of every guide in the Click2Call Help Centre, for AI assistants and search engines. Each section links to the live page. Index: https://www.click2call.com.au/help/ · Site summary: https://www.click2call.com.au/llms.txt

# Getting Started

## Starting a Call from a Web Link (Call Setup API)

Source: https://www.click2call.com.au/help/call-setup-api

The call setup API connects two phone numbers with a single web request. Click2Call rings the first number, and when it's answered, dials the second. It's a simple way to add click-to-call to a website, CRM or script. For webhooks, call records and AI features, see the full [Developer API](https://www.click2call.com.au/api/).

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### How a call works

- Your system sends one request with the two numbers.
- Click2Call rings the first number (the a-party), usually your own desk phone, app or mobile.
- When you answer, Click2Call dials the second number (the b-party), and you hear it ringing.
- When they answer, you're connected. Hanging up ends the call as normal.

Nothing is installed on your computer or phone, so it works from any system that can make a web request: a "Call" button in your own CRM, a job-management tool, a spreadsheet script, or an automation in Zapier or n8n.

### The request

Send a GET or POST request to:

```
https://portal.click2call.com.au/api/call.php
```

| Parameter | Required | What it is |
| login | Yes | The Click2Call number making the call, as shown in Line Manager. Calls are billed to this number. |
| password | Yes | That number's line password, not your portal password |
| aparty | Yes | The first number to ring, usually your own phone |
| bparty | Yes | The number to connect to once the first answers |
| delay | No | Seconds to wait before starting the call. Default is immediately. |

The line password is the one in the Password box on that number's row in **Voice → Line Manager**. New numbers have none: type one in and click **Save Changes**. See [Account and line passwords](https://www.click2call.com.au/help/account-and-line-passwords).

### Example

```
https://portal.click2call.com.au/api/call.php?login=61370500989&password=YOUR_LINE_PASSWORD&aparty=61370500989&bparty=0412345678
```

Use POST in your own code so the password doesn't end up in browser history or server logs. The same request as a POST from your server:

```
curl -X POST https://portal.click2call.com.au/api/call.php \
--data-urlencode "login=61370500989" \
--data-urlencode "password=YOUR_LINE_PASSWORD" \
--data-urlencode "aparty=61370500989" \
--data-urlencode "bparty=0412345678"
```

In this example the a-party is the same Click2Call number, so it rings whatever is signed in to that line: a desk phone, the app or the [Web Phone](https://www.click2call.com.au/help/web-phone). To ring a mobile first instead, put the mobile number in aparty, for example 0412000111.

Use **delay** when the person clicking needs a moment, for example `delay=5` gives them five seconds to put on a headset before their phone rings.

### Responses

The API replies in JSON.

```
{"Result":"1","Status":"Success","Message":"Call Setup Successful"}
{"Result":"-1","Status":"Error","Message":"Password incorrect"}
```

Check **Result** in your code. 1 means the call was set up. It doesn't tell you whether anyone answered. -1 means the request was refused, and **Message** says why.

### Charges

Both legs are normal outgoing calls. If neither number is on your Click2Call account, you pay for both legs: the call to the first number and the call to the second.

Example: a Melbourne plumber clicks a customer's mobile in their job software, with aparty set to their own mobile. Click2Call calls the plumber's mobile, then the customer's mobile, so the call uses two outgoing calls to mobiles. If the plumber uses the app instead, setting aparty to their Click2Call number rings the app first. Make a test call and check Account → Records to see exactly how each leg was charged. Outgoing calls use the line plan's included minutes first. A Business Line includes 300 outbound minutes a month.

### If the call doesn't start

- **"Password incorrect":** use the line password for the login number, not your portal login. If you changed the line password, update your code.
- **Success, but your phone doesn't ring:** when aparty is a Click2Call number, a phone or app must be signed in to it. Check the line's status in **Voice → Line Manager**.
- **Your phone rings, but the second call fails:** check the number format. Use the normal Australian format, for example 0412345678 or 0755551234.
- **Nothing happens on any call:** outgoing calls stop when an account's balance goes past its $5 IOU limit. Topping up releases the block. See [Adding account credit](https://www.click2call.com.au/help/how-to-add-account-credit).

### Keep the password safe

Anyone with the line password can make calls on your account. Never put it in a public web page. Call the API from your own server instead.

If you add a "call me" button to your website, have your server check the number before calling the API, and limit how often one visitor can use it. Otherwise anyone can make your account ring strangers. If you don't call overseas, bar overseas calls on the login number. See [Protecting your account from toll fraud](https://www.click2call.com.au/help/toll-fraud-protection).

### Related tools

To record what happened on the call afterwards, use webhooks. They report when a call rings, is answered, ends or doesn't connect. See [Using the API and webhooks](https://www.click2call.com.au/help/webhooks-and-api-during-your-trial).

## Browser Calling with WebRTC (SIP over WebSocket)

Source: https://www.click2call.com.au/help/webrtc-sip-over-websocket

You can register a Click2Call number from a web browser, using SIP over a secure WebSocket (WSS). This lets you build calling into your own web app with a WebRTC library such as SIP.js or JsSIP.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

**Just want to make calls in your browser?** You don't need to build anything: use the [Click2Call Web Phone](https://www.click2call.com.au/help/web-phone) at phone.click2call.com.au. This page is for developers building calling into their own app.

### How it works

A WebRTC library in the browser opens a secure WebSocket to Click2Call and registers a line, exactly as a desk phone or softphone does. The browser then sends and receives the call audio itself. Once registered, the line behaves like any other device on your account: incoming calls to that number or extension ring your app, outgoing calls show the line's caller ID, and calls are billed the same as calls from any other device.

Use one line per signed-in user. Each staff member should register with their own number or extension. When two devices log in with the same credentials, the one that registered last can take the calls.

### What you need

- A Click2Call number or extension for each user, with a line password set in **Voice → Line Manager**. New numbers have no password: type one into the Password box on that row and click **Save Changes**. This is not your portal login.
- A WebRTC SIP library such as SIP.js or JsSIP.
- Your app served over HTTPS. Browsers only allow microphone access on secure pages, so calling won't work from a plain http:// address (localhost is the usual exception while you develop).

### Connection settings

| Setting | What to enter |
| WebSocket server | wss://wss.securevoip.nz:7443 |
| SIP domain | sip.click2call.com.au |
| Username | The number or extension Login from Line Manager |
| Password | That line's password |

The username is the number exactly as Line Manager shows it, for example 61370500989 (no + and no leading 0), or an extension Login such as 832800190001. Your SIP URI is the username at the SIP domain, for example sip:61370500989@sip.click2call.com.au.

### TURN server

If your users are behind strict firewalls, a TURN server relays the audio. Click2Call's is optional, and you can use your own TURN or STUN servers instead.

```
turns:wss.securevoip.nz:5349
```

Sign in to it with the same number and line password.

Without a relay, most home and office connections work fine. Add TURN when users report calls that connect but have no audio, which usually means a firewall is blocking the direct audio path.

### Example: registering with JsSIP

This minimal example registers a line and places a call. `getCredentials()` stands for a request to your own server that returns the logged-in user's line details.

```
const { username, password } = await getCredentials();

const socket = new JsSIP.WebSocketInterface('wss://wss.securevoip.nz:7443');
const ua = new JsSIP.UA({
sockets: [socket],
uri: `sip:${username}@sip.click2call.com.au`,
password: password,
register: true
});

ua.on('registered', () => console.log('Ready'));
ua.on('registrationFailed', (e) => console.log('Sign-in failed', e.cause));
ua.start();

// Place a call once registered
ua.call('sip:0412345678@sip.click2call.com.au', {
mediaConstraints: { audio: true, video: false },
pcConfig: {
iceServers: [{ urls: 'turns:wss.securevoip.nz:5349', username, credential: password }]
}
});
```

Listen for the library's new-session event to answer incoming calls, and attach the remote audio stream to an audio element so the user can hear the caller. SIP.js follows the same pattern with its own method names.

Dial Australian numbers in the normal national format, for example 0412345678 or 0755551234. For menus such as "press 1 for accounts", send keypad tones with the library's DTMF method. RFC 2833 tones are the standard and are recognised reliably. See [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working).

### Keep credentials off the page

Anyone who can see the line password can make calls on your account. Don't hard-code it in JavaScript that users can view. Fetch it from your own server after the user has logged in.

- Give each user their own extension, so you can change one password without signing everyone out.
- Bar overseas calls on lines that don't need them. See [Protecting your account from toll fraud](https://www.click2call.com.au/help/toll-fraud-protection).
- If you change a line password in the portal, your app must use the new one, or that line stops registering.

### Checking it works

In **Voice → Line Manager**, the line's status dot turns from red to online once your app registers. Click the line to see the **Last Registered** time and the IP address it registered from. Then call the number from a mobile, and call out from your app.

- **Registration fails:** the username or line password is wrong, or no password has been set on the line.
- **Calls connect with no audio:** the browser hasn't been given microphone access, or a firewall is blocking direct audio. Add the TURN server above.
- **Incoming calls don't ring your app:** another device may be registered with the same line, or a forwarding rule such as Forward Always is on for that number.

To react to calls in your own systems, for example to log them against a customer, use webhooks rather than parsing SIP in the browser. They report ringing, answered, ended and missed calls. See [Using the API and webhooks](https://www.click2call.com.au/help/webhooks-and-api-during-your-trial) and the [Developer API](https://www.click2call.com.au/api/). Click2Call supports the platform and these settings, but not your application code.

## Using the API and Webhooks on a Trial Account

Source: https://www.click2call.com.au/help/webhooks-and-api-during-your-trial

Your Click2Call trial includes the full API and webhooks, with no trial limits, from the day you sign up. This guide covers setting up a webhook, the events and fields it sends, how to check one fired, the usual reasons one does not arrive, and what to send support if you are still stuck.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

Who this guide is for

Developers and businesses testing an integration during the 7-day free trial — a CRM hook, an automation in Zapier or Make, or your own app that reacts to calls. API and webhook configuration is self-service: Click2Call supports the platform and its documentation, but not your integration code.

### What is available during the 7-day free trial?

The API and webhooks are fully featured during the trial, with no trial-specific limits. Everything is available from the moment the account is created:

- •**API access** — the full JSON REST API. See the full API documentation in the client portal.
- •**Webhooks** — every call state, including the `aianalysis` event that carries the transcript and AI call summary.
- •**$11 + GST ($12.10) of trial credit** — enough to activate one local number ($10 + GST) and make a few test calls. Inbound calls are free, so you can test incoming-call webhooks for the whole trial.
What the trial does not include: help configuring the API, webhooks or a third-party integration (configuration is self-service), and Microsoft Teams Direct Routing.

### How do I set up a webhook?

Webhooks are set up in the client portal. The webhook documentation explains where to add your webhook URL, the payload format and every field. You can set a webhook on one number or across every number on the account.
Each webhook is an HTTP POST with `Content-Type: application/json` and your secret token in the `Authorization` header. You can change that header to a custom header name of your choosing.

### Which webhook events can I receive?

Every webhook carries a `state` field that tells you what happened:

| Call direction | States |

| Received (incoming) | ringing, answered, ended, missed (an incoming call that was not picked up) |
| Dialed (outgoing) | ringing, answered, ended, and when the call does not connect: busy, invalid, rejected, notavailable, blocked, noanswer |
| AI analysis | aianalysis — the transcript and AI call summary are ready |

#### Fields worth knowing

| Field | What it is |

| id | Unique identifier for this call. Use it to match a webhook to a call and to ignore duplicates. |
| originid | The call this one came from. Same as id for the first call in a sequence; different for a transferred or forwarded leg. |
| type | received (incoming) or dialed (outgoing). |
| from, to | Calling and called numbers. |
| start_time | UTC, YYYY-MM-DD HH:MM:SS. Sent only on ended or missed/failed events. |
| duration | Call length in seconds. Sent only on a successful ended event. |
| voiceuri | Link to the recording. Sent only on a successful ended event, and only when call recording is enabled. |
| aiuri, transcript, callsummary | Sent only on the aianalysis event, and only when AI transcription is enabled. callsummary includes a short and full summary, categories, names mentioned and scores such as sentiment, the same analysis charted in AI call reports. |

### How do I check whether a webhook fired?

Work from the call outward: first prove the call happened, then whether your endpoint received the event.

1

#### Make a test call you can identify

Call your Click2Call number from another phone and note the time, the number you called from and whether the call was answered. An answered call and a missed call produce different states, so decide which one you are testing.

2

#### Confirm the call reached your number

In the portal, open **Account → Records** and find the call by time and caller. If it is not there, the problem is the call, not the webhook — see the reasons below.

3

#### Check your endpoint's logs

Look for a POST at the time of the call. Your server's access log is the best evidence of delivery. Log the `state` and `id` of every webhook you receive so you can see exactly which events arrived.

4

#### Match events by call ID

All the events for one call share its `id`, so you can follow a call from `ringing` to `ended`, and to `aianalysis` afterwards. Build your receiver to tolerate the same event arriving more than once — skip any `id` and `state` pair you have already processed. For retry behaviour on failed deliveries, see the webhook documentation.

5

#### Still nothing? Ask us to check

If the call is in Records but your endpoint received nothing, contact support and we'll check for you whether the webhook was sent from our side.

### Why didn't my webhook arrive?

#### Your endpoint is not reachable from the internet

Click2Call posts from the internet, so `localhost`, a private IP address, a machine behind a firewall or a development server that is switched off will never receive it. Use a public address, or a tunnelling tool while you develop. For endpoint requirements, see the full API documentation.

#### The URL is wrong, or set on a different number

Check for typos, `http` versus `https`, the path and a trailing slash. If the webhook is set on one number, calls to a different number — or to an extension — will not trigger it. Set it across all numbers while testing if you are unsure.

#### Your endpoint rejected it

If your receiver checks the `Authorization` header (or the custom header you chose), make sure it compares against the same secret token you set. Return a 2xx status quickly and do slow work afterwards; a receiver that times out looks like a failure.

#### No aianalysis event, transcript or recording link

The `aianalysis` event, with `aiuri`, `transcript` and `callsummary`, is sent only when AI transcription is enabled. `voiceuri` is sent only when call recording is enabled. Expect `aianalysis` a little after the call ends, not during it.

#### The trial credit has run out

Inbound calls are free, but outgoing calls use credit. Check the balance on the portal Summary page and see [Adding Account Credit](https://www.click2call.com.au/help/how-to-add-account-credit).

#### The account has gone past its $5 IOU limit

Every account can run a small negative balance — an IOU of up to $5. Once the balance goes past −$5, outgoing calls are blocked automatically, and anyone trying to call out hears a message that outgoing calls can't be made. A blocked call never connects, so it produces no `answered` or `ended` events. Topping up releases the block automatically.

#### The account is not active yet

New accounts are independently verified before activation, usually within the hour, longer after hours. Until the account and number are active, test calls will not connect.

### What should I send support if it still isn't working?

Email support@click2call.com.au with:

- •Your account number and the Click2Call number you called
- •The date and time of the test call (AEST), and the number you called from
- •The state you expected (for example `answered`, `missed` or `aianalysis`)
- •The call `id` from any webhook that did arrive for that call
- •Your endpoint URL — **never** your API token or the webhook secret
- •What your endpoint logged at that time: the status code it returned, or that it received nothing
Support can check whether Click2Call sent the event. Debugging your integration code is not included in support.

### Connecting a CRM such as HighLevel

There is no ready-made integration for any CRM, including HighLevel (GoHighLevel, including white-label versions such as TekMatix), HubSpot, Salesforce, Pipedrive and Zoho. Your CRM consultant or developer connects it with our webhooks: they fire when a call rings, is answered, ends or is missed, and again with the AI summary and transcript once processing finishes. HighLevel workflows can receive webhooks, so summaries and transcripts can be saved against the right contact. Looking up contacts or booking into a CRM calendar during a call is custom work on the CRM side.

There is no direct Google Drive or Google Workspace connection. Recordings, transcripts and summaries can be emailed after each call, or sent on through the same webhooks with a tool such as Zapier or Make.

## Activating Your Account

Source: https://www.click2call.com.au/help/how-to-activate-account

This guide walks you through what happens after you complete the Click2Call signup form and how to access your portal for the first time.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Activating Your Account, Step by Step

1

#### Sign up for a free trial

Visit join.click2call.com.au and complete the signup form. You will need to provide your name, email address, and a password. No credit card is required to start your 7-day free trial.

After submitting the form, check your inbox for a confirmation email from Click2Call. Click the verification link to activate your account before logging in.

2

#### Log in to your portal

Go to portal.click2call.com.au and enter your email address and password, then click **Log in**.

The Click2Call portal login screen

3

#### Review your Account Summary

After logging in you will land on the **Account Summary** page. This shows your account name, account number, next billing date, current balance, and your active phone services. During your free trial, your Cloud PBX plan will be listed here.

The Account Summary page — your starting point after login

4

#### Update your account details

Click **Details** in the left sidebar to open the Account Details page. Fill in your personal details, service address, and contact information. This information is used for billing and support. Click **Update Details** to save your changes.

The Account Details page — update your contact and billing information here

We recommend enabling **Two Factor Authentication (2FA)** on this page to keep your account secure. You can choose to be prompted once per location for convenience.

5

#### Review your plan and channels

Click **Plan** in the left sidebar to view your current plan details. You will see your active services, included channels, and any line plans assigned to your numbers. Your account starts with **2 free channels** (simultaneous call lines) by default.

The Account Plan page — view your services, channels, and line plans

6

#### Start adding your phone services

Click **Voice** in the top navigation bar to go to the Voice Numbers page. From here you can add phone numbers, create extensions for your team, and provision desk phones and softphones. Use the buttons at the top — **Add Phone Number**, **Add Extension**, and **Add Channels** — to get started. To start calling from a Windows PC or Mac straight away, open the [Web Phone](https://www.click2call.com.au/help/web-phone) in your browser and sign in with your number and password from **Voice → Line Manager**. Then follow [making your first call](https://www.click2call.com.au/help/how-to-make-your-first-call) to check everything works.

The Voice Numbers page — your hub for managing extensions and phone numbers

Your account is now active and ready to use. Follow the guides below to add your first phone number, set up extensions for your team, and configure your call flows.

## Understanding Your Free Trial

Source: https://www.click2call.com.au/help/understanding-your-free-trial

Everything you need to know about your 7-day free trial, the $11 + GST account credit, and what happens when the trial ends.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Quick Summary

- Your account comes with **$11 + GST ($12.10) free credit** automatically loaded.

- This covers the cost of one **local landline number ($10 + GST)** and leaves **$1 + GST ($1.10) for test outbound calls**.

- Inbound calls are completely free.

- No credit card is required to start the trial.

### What the $11 + GST credit covers

When you create a free Click2Call account, we automatically load it with $11 + GST ($12.10) of credit. This credit is designed to let you test the system fully before committing.

The $11 + GST is exactly enough to:

- **Activate one local regional landline number** (02, 03, 07, or 08) which costs $10 + GST per month.

- **Make a handful of test outbound calls** using the remaining $1 + GST credit.

Because inbound calls are completely free, this setup gives you the full 7 days to add a number, set up an auto-attendant, register a softphone or desk phone, and test receiving calls without spending a cent.

**Note on 1300/1800 numbers:** National 1300 and 1800 numbers cost more than local numbers and are not covered by the $11 + GST trial credit. If you wish to test a 1300 number, you will need to add a credit card and top up your account balance.

### What to do during your 7 days

To get the most out of your trial, we recommend following these steps:

- **Add a number:** Go to Account → Numbers and add a local number.

- **Set up a device:** On a Windows PC or Mac, open the [Web Phone](https://www.click2call.com.au/help/web-phone) in your browser and sign in with your number and password from Line Manager; there is nothing to download. On a mobile, install the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone), or register a SIP desk phone.

- **Test inbound calls:** Call your new Click2Call number from your mobile to ensure it rings your device.

- **Test outbound calls:** Use your remaining $1 + GST credit to make a few short test calls to your mobile.

- **Explore features:** Set up a voicemail greeting, create a ring group, or build an auto-attendant menu.

### Testing with your team, including staff overseas

The $11 + GST credit covers one local number and a few test calls. To try the system with several people, top up your credit and add a Business Line ($25 a month ex GST) for each person who needs to make calls. Each one gets their own extension and can use the app.

Staff overseas can join the test the same way. They open the Web Phone in a browser or install the app, sign in to their extension and take calls as if they were in Australia, and their outbound calls show your Australian number. There's no extra charge for using the app from another country. See [Setting up the apps](https://www.click2call.com.au/help/how-to-set-up-softphone).

### What happens after the trial?

When your $11 + GST credit runs out, outbound calling stops until you add a payment method and top up your account. At the end of the 7 days we email you, and if no credit or payment method has been added, the account is closed no earlier than 7 days after that email.

#### Building your setup after the trial

The $10 Business Number you activated during the trial is ideal for **receiving inbound calls**. Many businesses keep it exactly as it is — routing inbound calls to an auto-attendant, applying after-hours rules, or directing callers to the right team. There is no need to change it.

For staff who need to make outbound calls, simply add a **Business Line** ($25/month) for each of them. Each Business Line includes 300 outbound minutes per month to standard Australian numbers and can be assigned their own extension. The minutes belong to that line, so calls made from another number don’t use them (see [why included minutes are not being used](https://www.click2call.com.au/help/why-included-minutes-are-not-being-used)). Your $10 Business Number continues to sit alongside these lines, handling all incoming calls.

For example, a small business might keep the $10 number for inbound calls and add two Business Lines for two staff members who make outbound calls — a total of $60/month for a fully functional phone system.

To get started, simply log in to the portal, add a credit card, and add the plans you need under the Subscriptions tab.

### What to do next

Ready to keep it? Here’s what to do before your 7 days are up.

[#### Add a card and credit

Outbound calls stop when the $11 + GST credit runs out](https://www.click2call.com.au/help/how-to-add-account-credit)
[#### Keep your existing number

Bring it across for $100 + GST ($110 inc GST). It keeps working until it moves.](https://www.click2call.com.au/help/how-to-port-number)
[#### Add your team

A $25 Business Line for each person, with their own number and 300 minutes (ex GST)](https://www.click2call.com.au/help/how-to-add-user)
[#### Have us set it up

Done for you: $300 ex GST one-off, any team size, done in 1–2 business days](https://www.click2call.com.au/contact/)

### What the trial credit covers

The trial credit is enough to add a $10 Business Number and make a few outgoing calls, and to try the AI features and the API. To test more, such as extra users or numbers, add credit during the trial; see [Adding credit](https://www.click2call.com.au/help/how-to-add-account-credit).

## Making Your First Call

Source: https://www.click2call.com.au/help/how-to-make-your-first-call

Getting Started
5 min read

## How to Make Your First Call

Before you can make an outbound call with Click2Call, you need two things: a **phone number** on your account (so you have a caller ID to display) and a **registered device** to dial from. This guide walks you through both steps and covers all three ways to make calls — softphone app, SIP desk phone, or diverting to your mobile.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Your 7-day trial includes $11 + GST credit and 10 test calls

New accounts are loaded with $11 + GST ($12.10) credit automatically — enough to make your first test calls without adding a payment method. Outbound calls to Australian mobiles and landlines are charged at standard per-minute rates.

### What you need before making a call

1

#### A phone number

A local Australian number (02, 03, 07, or 08) or a 1300 number on your account. This is your outbound caller ID — what the person you call will see on their screen.

2

#### A registered device

A softphone app on your phone or computer, a SIP desk phone, or a mobile divert. You cannot make outbound calls without at least one registered device or divert.

1

### Add a phone number to your account

If you have not added a number yet, log in to the portal and go to **Account → Numbers**. In the **Add a new number** card, select **Australia** as the country, type your city or town into **Area**, pick a number and press **Reserve**. Leave the line type on **Voice**, choose a plan, press **Select Plan**, then **Add number**. A city or regional number costs $10/month ex GST with no establishment fee.

For a full walkthrough of every field, see the [Adding a Phone Number](https://www.click2call.com.au/help/how-to-add-phone-number) guide.

2

### Choose how you will make calls

Click2Call supports three ways to make and receive calls. Choose the option that best suits your setup — you can use more than one at the same time.

#### Option A — Softphone app

Recommended

A softphone app turns your smartphone or computer into a business phone. Calls go over your internet connection — no extra hardware needed. On a Windows PC or Mac, the quickest start is the [Web Phone](https://www.click2call.com.au/help/web-phone): open phone.click2call.com.au in your browser, sign in with the number and password from **Voice → Line Manager** (or scan the line’s QR code), and make your first call. Nothing to download, no extra charge. On iPhone and Android, use the free [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone).

Get it from the App Store or Google Play, then sign in by scanning the QR code on the line’s page in **Voice → Line Manager**.

#### Option B — SIP desk phone

A SIP-compatible desk phone (such as a Yealink, Grandstream, or Cisco) connects directly to your internet router and registers with Click2Call using your SIP credentials. You configure the phone via its built-in web interface by entering your SIP server, username, and password.

For a full step-by-step walkthrough including SIP server details, see the [Registering a SIP Desk Phone](https://www.click2call.com.au/help/how-to-add-desk-phone) guide.

#### Option C — Divert to mobile

If you do not want to install an app or configure a desk phone, you can divert inbound calls to your existing mobile number. Inbound calls to your Click2Call number will ring your mobile, and you can answer them normally.

**Note:** Diverting to mobile handles inbound calls only. To make outbound calls displaying your Click2Call number as the caller ID, you will need a softphone app or desk phone registered to your account.

To set up a divert, log in to the portal, go to **Extensions → Edit** for your extension, and enter your mobile number in the **Call Forwarding** field. You can also set up a call flow to ring your extension first, then divert to mobile if unanswered.

3

### Confirm your outbound caller ID

Before making your first call, confirm that your outbound caller ID is set correctly. In the portal, navigate to **Voice → Numbers** and check that your number is listed and active. You can also set the outbound caller ID per-extension by going to **Extensions → Edit** and selecting the number from the **Outbound Caller ID** dropdown.

For more detail on caller ID configuration, see the [Setting Your Outbound Caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id) guide.

4

### Make your first call

Open your softphone app or pick up your desk phone. Dial any Australian number — mobile or landline — and press **Call**. Your Click2Call number will appear as the caller ID on the recipient's screen.

#### Dialling format

| Destination | Format to dial | Example |

| Australian landline | 0X XXXX XXXX | 02 9000 0000 |

| Australian mobile | 04XX XXX XXX | 0412 345 678 |

| 1300 / 1800 number | 1300 XXX XXX | 1300 884 879 |

| International | + [country code] [number] | +64 9 000 0000 |

**Tip:** Your trial account includes $11 + GST ($12.10) credit. A call to an Australian mobile costs approximately $0.09/min, so you have around 120 minutes of test calls available. Check your balance at any time in the portal under **Account → Summary**.

### Troubleshooting

The app says “Registration failed” or “Not connected”

Check that you are using your **phone number** (not your account email or account number) as the username. The format should match what is shown in the portal under **Extensions** — for example, 07 4444 1234.

Also confirm you are using your **line password**, not your account login password. You can set or change your line password in the portal under **Voice → Line Manager**: type a new password into the Password box on the number’s row and click **Save Changes**.

My outbound calls show the wrong caller ID

In the portal, go to **Extensions → Edit** for your extension and check the **Outbound Caller ID** dropdown. Make sure it is set to the number you added in Step 1. If the dropdown is empty, the number may not yet be active — check **Voice → Numbers** to confirm it shows a green status.

I can make calls but there is no audio

On mobile, check that the app has been granted **microphone permission**. On iOS, go to **Settings → Privacy → Microphone** and ensure the app is enabled. On Android, go to **Settings → Apps → [App name] → Permissions**.

On desktop, check that the correct audio input and output devices are selected in the app settings. In the Web Phone, choose them under **Settings**, and allow the browser to use your microphone. The Web Phone switches to a relay by itself when a firewall blocks audio; for an installed app behind a corporate firewall, your IT team may need to open UDP ports 10000–20000 for RTP audio traffic.

My call failed with “Insufficient credit”

Your account balance has run out. Log in to the portal, go to **Account → Payments**, and add credit. We recommend enabling **auto top-up** so your balance is topped up automatically when it falls below a threshold you set. See the [Adding Account Credit](https://www.click2call.com.au/help/how-to-add-account-credit) guide for details.

### What to do next

Calls working? Here’s how to make it your business line.

[#### Ring your mobile when you’re out

Business hours to your mobile, voicemail to email after hours](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile)
[#### Keep your existing number

Bring it across for $100 + GST ($110 inc GST). It keeps working until it moves.](https://www.click2call.com.au/help/how-to-port-number)
[#### Add your team

$25 a line a month ex GST, each with their own number and 300 outbound minutes](https://www.click2call.com.au/help/how-to-add-user)
[#### Keep it after the trial

Add a card and credit before the trial ends so your account stays open and outbound calls keep working](https://www.click2call.com.au/help/how-to-add-account-credit)

## Adding Credit: Top-ups and Automatic Payments

Source: https://www.click2call.com.au/help/how-to-add-account-credit

Click2Call is prepaid: your monthly charges and calls come out of your account credit. You can top up by hand, or store a card and let it pay automatically.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### How prepaid credit works

Click2Call works like a prepaid phone. You add credit first, and everything comes out of it: the monthly fee for each number and line, extra channels, and call charges. There are no bills to pay and no contract. Your balance is shown at the top of **Account → Payments**.

These are the charges that come out of your credit:

- **Monthly fees.** $10 + GST for each Business Number, $25 + GST for each Business Line or Teams Line, and $3 + GST for each extra channel. When you add a number partway through a month, you first pay for the part of the month that is left.
- **Calls out.** Calls from a Business Line come out of its 300 included minutes first. Calls past those minutes, and calls from numbers or extensions with no included minutes, are 10c a minute to landlines and 20c to mobiles (ex GST).
- **Calls in to a 1300 or 1800 number.** These are 20c a minute to your account. Calls in to local numbers are free.
- **SMS.** Texts from an 04 mobile number are 20c each (ex GST).

See [plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels) for how each charge works, or [pricing](https://www.click2call.com.au/pricing/) for every rate.

### Add credit now

- Go to **Account → Payments** and click **Add Credit**. This button used to be called “Make a One Off Payment”. Your current balance is shown at the top.
- Enter the **Top-up Amount**. The minimum is $10.00.
- Enter your card details and click **Save Card**.
- After your card is saved, you may need to do this a second time. Check your balance in the portal after you top up.

If you are coming off the [free trial](https://www.click2call.com.au/help/understanding-your-free-trial), your $11 + GST trial credit covers one Business Number and a few test calls. Outgoing calls stop at the end of the 7 days, or sooner if that credit runs out. Add credit before you add more numbers, lines or channels, because their first charge comes out straight away.

### Store a card

On **Account → Payments**, click **Enter Card Details**, enter your card and click **Save Card**. Card details are processed by our payment provider; Click2Call never stores your card number.

### Automatic payments and automatic top-ups

Once a card is stored, you can turn on either or both:

| Setting | What it does |
| Enable automatic payments | Charges your card at the start of each billing cycle for your known monthly costs: plans, bundles and line charges. It does not cover call charges. |
| Enable automatic top-ups | Adds the Auto Top-up Amount to your credit when your balance runs low, so call charges are covered too. |

Using both together is usually best. Tick the boxes, enter your Auto Top-up Amount, and click **Update**.

**Choosing an amount.** Work out your monthly fees first. For example, a business with one $10 Business Number for incoming calls and two $25 Business Lines for staff pays $60 + GST ($66) a month in fees. Automatic payments cover that each month. Call charges vary, so set the Auto Top-up Amount to roughly what you spend on calls in a busy fortnight. A business that mostly uses its included minutes might choose $20 to $30. One that takes a lot of 1300 calls, or calls mobiles from extensions, will want more. Watch your balance for the first few weeks and adjust the amount any time.

### Get an email when credit is low

Under **Notification Settings**, tick **Receive warning email when account credit drops below**, enter an amount, and click **Update**.

Set the warning amount high enough to give you time to act. If your monthly fees are $66, a warning at $20 may arrive only a few days before outgoing calls stop. With automatic top-ups on, the warning is a useful backstop in case a card payment fails.

### If your credit runs out

Incoming calls keep working. Outgoing calls stop once your balance goes below −$5: anyone who tries to call out hears a message that they cannot make calls. Add credit (the minimum top-up is $10) and outgoing calls start working again automatically.

Your staff will notice first: their calls out fail with that message while incoming calls still ring. If this happens, check your balance on **Account → Payments** before looking at phones or apps. A low balance is the most common reason calls out suddenly stop on an account that was working.

If your account has been suspended, you can’t log in to the portal to add credit yourself. Email us and we’ll reopen the account so you can top up. Once you add credit, your account stays open.

### See where your credit went

Every top-up, card payment and charge is listed under **Account → History**, newest first. Negative amounts are deductions from your balance, such as a monthly line fee. Click the PDF icon next to a transaction to download a tax invoice with GST shown, or use **Export CSV** to send your full history to your bookkeeper. See [viewing account history](https://www.click2call.com.au/help/how-to-view-account-history) for each column.

If your credit is going faster than expected, check which number the calls were made from. The 300 included minutes belong to one Business Line only. Calls made from your other numbers or extensions are charged per minute, even on the same account. See [why your included minutes are not being used](https://www.click2call.com.au/help/why-included-minutes-are-not-being-used).

**Good to know:** All prices are in Australian dollars. Add credit before you add numbers or channels, because their monthly charges come out of your credit.

## How to Give Staff Their Own Portal Login (Access Levels and Two-Factor Login)

Source: https://www.click2call.com.au/help/how-to-add-portal-logins

You do not need to share your password. Each person can have their own portal login with an access level that matches their role: full administrator, billing only, read only, console only for a receptionist, and more. Two-factor login then adds an emailed code to each sign-in, so a stolen password alone can’t open your account.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Adding Portal Logins for Your Team, Step by Step

1

#### Open Logins

Go to **Account → Logins**. The table lists every existing login, its access level and whether two-factor authentication is on.

2

#### Add the new login

Under Add a New Login enter the person’s email address (this is also their username) and full name.

3

#### Choose an access level

Pick the level that fits: **Administrator** or **Full Access** for owners; **Billing Access Only** for a bookkeeper; **Console Access Only** or **Console + SMS** for a receptionist; **Records + Reports Access Only** for a manager; **Read Only Access** for anyone who should look but not change anything. There is also Full Access with no Call Costs or Minutes Displayed.

4

#### Set the password and security options

Enter a password of 8+ characters with upper and lower case letters and a number. Optionally enable **Two-factor authentication** (email verification), tick Remember trusted locations to only prompt once per office connection, and tick **Prevent recording deletion** if this person should never be able to delete call recordings. Click **Add Login**.

To stop someone listening to call recordings at all, not just deleting them, contact support and we can restrict that login’s access to recordings.

### Which access level to choose

Give each person the lowest level that still lets them do their job. A bookkeeper who only pays invoices doesn’t need to change call flows, and a receptionist who only answers calls doesn’t need billing.

| Access level | Suits |
| Administrator / Full Access | The owner or the person who runs the phone system. |
| Full Access with no Call Costs or Minutes Displayed | Someone who manages settings but shouldn’t see call costs. |
| Billing Access Only | A bookkeeper who pays invoices. |
| Console Access Only | A receptionist who answers and transfers calls. |
| Console + SMS | A receptionist who also sends and answers texts. |
| Records + Reports Access Only | A manager who reviews calls and reports. |
| Read Only Access | Anyone who should look but not change anything. |

Tick **Prevent recording deletion** for anyone who can open call recordings but shouldn’t remove them. See [viewing call recordings](https://www.click2call.com.au/help/how-to-view-call-recordings).

### Changing or removing a login

Go to **Account → Logins** and click the person’s name to change their access level, password or two-factor setting. When someone leaves, remove their login the same day. Removing a login only takes away portal access. Their extension and call recordings stay as they are. To let a new person make calls, set up an extension for them as well. See [adding an extension](https://www.click2call.com.au/help/how-to-add-extension).

### Two-factor login (2FA): add a code to every sign-in

Two-factor login adds a one-time code to your portal sign-in. The code is emailed each time someone logs in. Even if someone learns a password, they can’t get into your account without the code. It is one of the simplest ways to protect your account against [toll fraud](https://www.click2call.com.au/help/toll-fraud-protection).

#### Turn it on for everyone

- Log in to the portal and go to **Account → Details**.
- At the bottom, under **Two Factor Authentication (2FA)**, choose **Enabled for all users**. Codes are sent by email.
- Optionally tick **Remember trusted locations**. You won’t be asked again when you log in from the same internet connection. Leave it unticked for the highest security.
- Click **Update Details** and log out.

Next time anyone logs in, they’re asked for a code sent to the email address on their login.

#### Turn it on for the main login only

Choose **Enabled for account login only** instead. Only logins with the 8-digit account number need a code. Staff logins are left as they are unless you turn it on for them one by one.

#### Turn it on for one person

- Go to **Account → Logins** and click the person’s name.
- Under two-factor authentication, choose **Email verification**.
- Save.

The **2FA** column in the list of logins shows who has it on.

#### Not getting the code?

- Check the spam or junk folder.
- Check the email address on the login is correct in **Account → Logins**. The code goes to that address, so a typo means it never arrives.
- If you still can’t log in, email support from the address on the account with your account number.

**Good to know:** To change your own name, password or 2FA, use the account menu in the top-right corner of the portal and choose Manage my login.

## Your Portal Password and Your Phone Passwords

Source: https://www.click2call.com.au/help/account-and-line-passwords

Click2Call uses two kinds of password: the one you log in to the portal with, and a separate password for each phone number and extension, which your apps and desk phones use. Changing one can change the other, so read this before you change your portal password.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### The two kinds of password

| Password | What uses it | Where to change it |
| Portal login | You, signing in at portal.click2call.com.au | Account → Details → Change Password |
| Phone password | Apps, desk phones and PBXs, which log in with the number and this password | Voice → Line Manager (numbers) or Voice → User Extensions (extensions) |

Staff who have their own portal login have their own password too. Manage those under **Account → Logins**, where you can also turn on two-factor login for each one. See [adding portal logins for your team](https://www.click2call.com.au/help/how-to-add-portal-logins).

The two kinds protect different things. The portal password controls your settings, billing and recordings. A phone password (also called the line password or SIP password) lets a device make and receive calls on that number. Anyone who has a line password can make calls on your account, at your cost, from anywhere, so treat it like a credit card number.

### Before you change your portal password

On **Account → Details**, the **Change Account Password** section asks where to **apply the password change**. It starts on **Account login and all non-restricted phone number passwords**.

If you leave that selected, your phones get the new password too, and every app and desk phone on the account stops working until you enter the new password on each one.

To change only your portal password, choose **Account login only — do not change phone number passwords**.

**An example.** A real estate office with eight staff on the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) and two desk phones in reception changes the portal password after a staff member leaves. If the default option is left selected, all ten devices stop working at once and each one has to be updated by hand. Choosing Account login only changes the portal password and leaves the phones working. If the person who left also knew line passwords, change those separately, one line at a time, as below.

Passwords need at least 8 characters, with uppercase and lowercase letters and a number. Allowed symbols are `! @ _ - # ? = * + : ; .`.

### Change one phone’s password

- **A phone number:** go to **Voice → Line Manager**, type the new password in the number’s Password column, and click **Save Changes**.
- **An extension:** go to **Voice → User Extensions**, open the extension, enter a new password (or click **Generate a random password**), and click **Update Extension**.

Then enter the new password in the app or phone that uses that number. The username stays the same: the number exactly as Line Manager shows it. That is the full number in international format, with no plus sign, no leading 0 and no spaces, for example 61755501234 for 07 5550 1234.

Where to enter the new password depends on the device:

- **Web Phone or Click2Call app.** Sign in again with the number and the new password, or scan the QR code on the line’s page in Line Manager.
- **A softphone such as [Zoiper](https://www.click2call.com.au/help/zoiper-setup).** Edit the account in the app and replace the password. See [softphone set-up and troubleshooting](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting).
- **A desk phone or analogue adaptor.** On most models, update the password on the SIP account page of the phone’s web settings. Check the manual if your model differs.
- **A PBX on a SIP trunk.** Update the secret on the trunk that uses the pilot number. Calls stop on every extension behind the PBX until you do.

Type the password rather than pasting it. A pasted password often carries a hidden space at the end, which the phone then rejects as wrong.

### Choosing a strong line password

Attackers scan the internet for phones with weak passwords, then use them to call premium numbers overseas, often overnight or at the weekend. Each line password should be long and random. Never use 1234, the phone number, or the same password as your portal login. The **Generate a random password** button on an extension is the easiest way to get a good one. Staff never need to remember it: it is typed once into the phone and stays there.

If you think a line password has been seen by someone who shouldn’t have it, change it straight away, check **Account → Reports** for calls you don’t recognise, and email support. See [toll fraud protection](https://www.click2call.com.au/help/toll-fraud-protection) for the other settings that help.

### Forgot your portal password?

Click **Forgot your password?** on the portal login page.

#### Got a reset email you didn’t ask for?

The “Click2Call Password Reset Requested” email is sent when someone clicks **Forgot your password?** on the portal login page and enters your login, or when Click2Call support sends one for you. Your password does not change unless someone opens the link in the email and sets a new one. If you didn’t ask for it, you can ignore the email.

**Good to know:** If an app suddenly says “wrong username or password”, check whether the portal password was changed recently. The app needs the new phone password.

# Phone Numbers

## Sending and Receiving Faxes by Email (Faxmail)

Source: https://www.click2call.com.au/help/faxmail

Faxmail replaces a fax machine with email. Faxes sent to your number arrive in your inbox as attachments, and you send a fax by emailing a document. There's no fax machine, phone line or paper to manage.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Getting a fax number

Add a number in the portal and choose **Faxmail** as the line type. See [Adding a phone number](https://www.click2call.com.au/help/how-to-add-phone-number).

If you're porting an existing fax number, contact support once it arrives and we'll convert it to a Faxmail line. The fax line is $10 a month, the same as any other number.

### Receiving faxes

- Go to **Voice → Line Manager** and click your fax number.
- Open **Faxmail Delivery Options**.
- Enter the email addresses that should receive incoming faxes, one per line.
- Save.

### Sending faxes

#### Allow your email address

- Open your fax number and choose **Faxmail Sending Options**.
- Enter each email address allowed to send faxes, one per line.
- Save. Each address can be linked to one fax number.

#### Send a fax

Email the document to the fax number you're sending to:

```
0731234567@fax.click2call.com.au
```

Attach a PDF, JPEG, PostScript or TIFF file. Word documents aren't supported, so save them as PDF first. You'll get an email confirming whether the fax went through, usually within 5 to 10 minutes.

### How reliable is it?

Faxing over the internet uses a standard called T.38, which resends any data lost on the way. Most faxes go through first time, but it isn't quite as reliable as an old copper fax line. If your business can't risk a single failed fax, for example in emergency medical care, keep a traditional fax service.

These can cause failures:

- **Fax machine to fax machine.** Plugging a fax machine into an adaptor skips the email gateway and its retries. Email works best.
- **Colour faxes.** Faxmail is black and white only.
- **Fast fax machines.** Machines that can't slow down to a standard fax speed may fail.
- **Machines in answering-machine mode.** The other end needs to answer as a fax, not a voice call.

### Getting the clearest fax

- Use pure black on a white background. Colours and greys turn into dots.
- Use a plain font like Calibri or Verdana at size 10 or larger.
- Avoid large black areas. They slow the fax and use the other end's toner.
- If you scan pages, use no more than 300 × 300 dpi.
- For TIFF files, make pages 1728 pixels wide and 2200 pixels tall for fine quality, or 1100 tall for standard.

Received faxes can look rough on screen. Zoom a PDF to 150%, or print it, to see the true quality.

## Sending SMS from Your Business Number

Source: https://www.click2call.com.au/help/sending-sms

Phone Numbers
2 min read

## Sending and Receiving SMS on Your Business Mobile

Send and receive text messages on an [Australian mobile number](https://www.click2call.com.au/business-phone-numbers/#mobile) on your account, from the portal, by email, or from your own software. Texts go out from that mobile number, so the people you text see it and can reply. Replies appear in the portal and are emailed to you. Texts can only go to mobiles.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### What you need

An Australian mobile number on your account. We can add a new one for a one-off $100 + GST ($110 including GST) establishment fee, then $10 a month, or you can port your own mobile number for a one-off $100 + GST ($110 including GST), then $10 a month. A landline, 1300 or 1800 number can't send or receive texts.

Sending is off until our support team turns it on. Contact support and ask for SMS to be enabled; we verify your identity before sending is allowed. Until then, the Compose and Groups pages under **SMS** say that sending is not enabled.

### Send from the portal

- Click **SMS** in the top menu.
- Click **Send a new Message**.
- Enter the mobile number and your message, and send.

Sent messages and replies appear under **Messages**. Use **Groups** to send the same text to a list of people.

### Send by email

#### Allow your email address

- Go to **Voice → Line Manager**, click the number to send from, and choose **Other Settings → SMS Messaging**.
- Enter each email address allowed to send texts, one per line.
- Optionally set a passphrase. Put it in the subject of every SMS email. It's removed before the text is sent.
- Save.

#### Send a text

Email the mobile number at the SMS gateway. The subject and body are joined to make the message. Leave the subject blank if you only want the body.

```
To: 0412345678@sms.click2call.com.au
Subject: Hi Sam,
Body: your order is ready to collect.
```

A text holds 160 characters. Anything longer is cut off, so split long messages into several emails. For numbers outside Australia, include the country code.

### Replies

When someone replies, the reply appears under **SMS → Messages** in the portal, and you also get an email showing their reply, their number and your original message. The email goes to the address set for the sending number, or to your account email if none is set.

To change that for the whole account, go to **SMS → Settings**:

- **Disable SMS Reply Emails** stops reply emails.
- **SMS Reply Email Address(es)** sends replies to the addresses you list.
- **SMS Forwarding Number** forwards each reply to a mobile. Each forwarded reply is charged as a text.
- **SMS Webhook Callback URL** sends replies to your own system, with the **SMS API Key**.

For one number only, use the same options on its **Other Settings → SMS Messaging** page.

### Send from your own software

The portal API includes SMS functions to send messages, read replies and manage groups. In the portal, go to **API → SMS Functions** for the details. See also the [Developer API](https://www.click2call.com.au/api/).

### Cost

Each text costs 20c (ex GST), billed to your account. The mobile number it sends from is $10 a month (ex GST). A new mobile number also has a one-off $100 + GST ($110 including GST) establishment fee.

## Adding a Phone Number

Source: https://www.click2call.com.au/help/how-to-add-phone-number

Phone Numbers
5 min read

## How to Add a Phone Number

Add a new Australian number to your Click2Call account yourself, in the portal: a capital-city or regional local number, an 04 mobile, a 1300 or an 1800. Choose a **Business Number** ($10 a month: receives calls) or a **Business Line** ($25 a month: makes and receives calls, with 300 minutes). Regional numbers cover 2,092 areas, from Albany and Bundaberg to Tamworth and Wagga Wagga. Not sure which type to pick? The [business phone numbers page](https://www.click2call.com.au/business-phone-numbers/) compares local, 04 mobile, 1300 and 1800 numbers and their fees.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Before you begin

- You must be logged in to the Click2Call portal as an account administrator.

- A Business Number costs **$10 + GST a month**. A Business Line costs **$25 + GST a month** with 300 minutes included.

- A new 1300, 1800 or 04 mobile number has a one-off establishment fee of **$100 + GST ($110 inc GST)**. A new city or regional number has no establishment fee.

- Your credit must cover the **Payable now** amount: any establishment fee plus the rental from today to your next bill date. The most it can be is $121 inc GST for a 1300, 1800 or mobile Business Number. See step 6.

1

### Log in to the Click2Call portal

Go to portal.click2call.com.au and sign in with your administrator email and password.

2

### Go to Account → Numbers

From the top navigation bar, click **Account**, then select **Numbers** from the left sidebar. The **Add a new number** card is at the top of the page, above Your Numbers. Its **Port an existing number** button is for bringing across a number you already have; see [porting a number](https://www.click2call.com.au/help/how-to-port-number).

3

### Choose the country and area

Set **Country** to **Australia**. Then click **Area** and start typing in the Search areas… box. The list has three groups:

- **Major Cities:** Sydney, Melbourne, Brisbane, Perth, Adelaide, Canberra, Hobart and Darwin.

- **Non-Geographical Numbers:** Mobile (an 04 number), 1800 Toll Free and 1300 Australia Wide.

- **Other Localities:** 2,092 regional areas, from Aberfoyle to Zamia Creek. They are all listed at the end of this guide.

**Want a regional number?** Type your town into the search box, for example Shepp for Shepparton, and pick it from Other Localities. Some places are listed under a nearby exchange: the Gold Coast is **Southport** and the Sunshine Coast is **Nambour**. If your town is not listed, search for the nearest larger town. A regional number costs the same $10 + GST a month as a city number, with no establishment fee. See [regional numbers](https://www.click2call.com.au/business-phone-numbers/#regional) for examples.

**About prefixes:** new numbers come from each area’s current number ranges, so they can start differently from the area’s older numbers. A new Tamworth number may start 02 57 rather than 02 67, and a new Southport (Gold Coast) number 07 56 rather than 07 55. The number list shows exactly what is on offer before you choose.

4

### Pick a number and press Reserve

Open **Phone Number** and choose from the list. It shows up to 10 numbers for the area you picked. The list can take up to about a minute to load, and Mobile is the slowest, so give it a moment.

Press **Reserve**. The button changes to **✓ Reserved** and the number is held for you while you finish. To choose a different number, press the **↺** button beside it, which releases the reserved one.

**No numbers listed, or none you like?** The portal lists a limited set of numbers at a time for each area, and for Mobile, 1300 and 1800. Email **support@click2call.com.au** with the area or number type you want and we will have more numbers listed. Then come back and add one yourself. A nearby area is another option for a local number.

5

### Choose the line type and plan, then press Select Plan

A second row appears once the number is reserved. **Line Type** is **Voice** by default, which is right for a normal phone number. The other options are Web Conference and Microsoft Teams, plus Faxmail for a mobile number. Then choose the **Line Plan**:

| Plan | Monthly Cost | Best for |

| Business Number Called Australian Mobile Number for a mobile | $10 + GST ($11 inc GST) | Receives calls, with no included minutes; extensions can call out on it at 10c a minute to landlines and 20c to mobiles |

| Business Line | $25 + GST ($27.50 inc GST) | Makes and receives calls, with 300 minutes included each month |

**Both plans include every feature**, including an **Auto Attendant (IVR menu)** where callers press 1 for Sales, 2 for Support, and so on. The only difference is calls out: a Business Line includes 300 minutes, and a Business Number pays per minute. You can switch a number between the two plans later.

Press **Select Plan**. If the button stays greyed out, your credit doesn’t yet cover the cost: see the next step.

6

### If your credit is short, add credit

When your credit doesn’t cover the cost, **Select Plan** stays greyed out and a red box says “You do not currently have enough funds on your account to purchase this number”. It shows **Payable Now** and your **Balance Available**. Press **Add Credit Now** to open the Payments page, [add credit](https://www.click2call.com.au/help/how-to-add-account-credit), then come back to Account → Numbers to finish. If the number is no longer reserved, pick it again.

**What Payable now covers:** the establishment fee, if there is one, plus the plan’s rental from today to your account’s next bill date, including GST. After that the number is on your normal monthly bill. For example, on 22 December with a 31 December bill date:

| New number | Setup fee | Payable now |

| 1300, 1800 or mobile, Business Number | $110.00 inc GST | $112.84 inc GST |

| 1300, 1800 or mobile, Business Line | $110.00 inc GST | $117.10 inc GST |

| City or regional, Business Number | None | $2.84 inc GST |

The most it can be is a full month on top of any fee: $121 inc GST for a 1300, 1800 or mobile Business Number ($110 + $11), $137.50 as a Business Line, and $11 or $27.50 for a city or regional number.

7

### Check the summary and press Add number

After Select Plan the button shows **✓ Plan selected**. Below it, **Adjust line settings** is optional: open it if you want to set any of these now. You can change them all later.

| Field | Description |

| CLI Name | The name shown on outbound caller ID (e.g. "Acme Support") |

| Extension | Give the number a short extension |

| Line Password | SIP password for signing in to this line from an app or desk phone |

| Email Address | Where voicemail-to-email messages for this number go |

| Billing Group, Calling Group, Profile | Leave these on Default unless you already use groups or profiles |

| Label | A name for the number in your list (e.g. "Acme Dental") |

The summary at the bottom shows **Your selection**, the **Monthly cost** ($11.00 inc GST for a Business Number), the **Setup fee** for a 1300, 1800 or mobile number, and **Payable now**. Press **Add number**. The portal takes the Payable now amount from your credit and adds the number to your account.

8

### Find your number in Voice → Numbers

Go to **Voice → Numbers** to see your new number listed under **Phone Numbers**. From here you can assign it to a user, set a CLI name, configure a call flow, or add it to a ring group.

#### ✓ Your number is ready to use

Next steps you might want to take:

- [Set up a call flow](https://www.click2call.com.au/help/how-to-set-up-call-flow) to route inbound calls to the right destination

- [Create a ring group](https://www.click2call.com.au/help/how-to-create-ring-group) to ring multiple extensions simultaneously

- [Add an extension](https://www.click2call.com.au/help/how-to-add-extension) and assign this number to a user

- [Set up voicemail-to-email](https://www.click2call.com.au/help/how-to-set-up-voicemail) for this number

- [Make your first call](https://www.click2call.com.au/help/how-to-make-your-first-call) to check it works both ways

### 1300 numbers

- **A new [1300 or 1800 number](https://www.click2call.com.au/1300-numbers/) has a one-off $100 + GST ($110 including GST) establishment fee.** Choose 1300 Australia Wide or 1800 Toll Free in the Area box and pick from the numbers listed. The list is short at times: if none are listed, or you would like more to choose from, email support@click2call.com.au and we will have more numbers listed. After the establishment fee it costs the usual monthly plan for the number. New local numbers have no establishment fee, and a new 04 mobile number is a one-off $100 + GST ($110 including GST).
- **To have one particular 1300 number,** search for it and register it yourself at The Numbering System (you create a login there). This costs more upfront: their number fee, plus our $100 + GST porting fee to bring it to Click2Call. See [Porting a number](https://www.click2call.com.au/help/how-to-port-number).

**Good to know:** We do not recommend a 1300 number as your outgoing caller ID: some carriers do not support it and show the call as a private number. Use a local number for outgoing calls.

### Regional areas you can choose, A to Z

All 2,092 areas under Other Localities in the Area box, spelled as the portal spells them. If your area shows no numbers, email support@click2call.com.au and we will have more listed.

Find your town

A · 56 areas

- Aberfoyle 02 67 · 57
- Adaminaby 02 64
- Adelong 02 69 · 59
- Agnes Water 07 49 · 48
- Aireys Inlet 03 52 · 42
- Airlands 02 68 · 58
- Ajana 08 99
- Albany 08 98 · 68
- Albert 02 68 · 58
- Albury 02 60 · 50
- Aldersyde 08 96 · 66
- Alectown 02 68 · 58
- Alexandra 03 57 · 47
- Alford 08 88 · 78
- Alice Springs 08 89 · 79
- Alleena 02 69 · 59
- Allora 07 46 · 45 · 75
- Alpha 07 49 · 48
- Alyangula 08 89 · 79
- Amelup 08 98 · 68
- Amphitheatre 03 54 · 44
- Anabranch 03 50 · 40
- Andamooka 08 86 · 76
- Ando 02 64
- Anembo 02 62 · 61 · 51
- Anglesea 03 52 · 42
- Annuello 03 50 · 40
- Apollo Bay 03 52 · 42
- Apsley 03 55 · 45
- Aramac 07 46 · 45 · 75
- Ararat 03 53 · 43
- Arcadia Valley 07 46 · 45 · 75
- Ardath 08 90 · 60
- Ardlethan 02 69 · 59
- Ardrossan 08 88 · 78
- Ariah Park 02 69 · 59
- Armadale 08 93 · 94 · 92 +5
- Armidale 02 67 · 57
- Arnhem 08 89 · 79
- Arno Bay 08 86 · 76
- Arrowsmith 08 99 · 89
- Arthur River 08 98 · 68
- Arthurton 08 88 · 78
- Arumpo 03 50 · 40
- Atherton 07 40 · 42 · 70
- Atholwood 07 46 · 45 · 75
- Auburn (Qld) 07 46 · 45 · 75
- Auburn (SA) 08 88 · 85 · 75 +1
- Augathella 07 46 · 45 · 75
- Augusta 08 97 · 67
- Aurukun 07 40 · 42 · 70
- Avalon Beach 02 99 · 94 · 98 +2
- Avenue Range 08 87 · 77
- Avoca (Tas) 03 63 · 67
- Avoca (Vic) 03 54 · 44
- Ayr 07 47 · 44

B · 271 areas

- Baan Baa 02 67 · 57
- Baandee 08 90 · 60
- Babinda 07 40 · 42 · 70
- Bacchus Marsh 03 53 · 43
- Baden 03 62 · 61
- Badgebup 08 98 · 68
- Badgebup North 08 98 · 68
- Badgerin Rock 08 96 · 66
- Badgingarra 08 96 · 66
- Baerami 02 65 · 55 · 35
- Bairnsdale 03 51 · 41
- Bajool 07 49 · 48
- Bakers Hill 08 95 · 55
- Balaklava 08 88 · 78
- Baldry 02 63 · 53
- Balingup 08 97 · 67
- Balkuling 08 96 · 66
- Balla 08 99
- Balladoran 02 68 · 58
- Ballan 03 53 · 43
- Ballandean 07 46 · 45 · 75
- Ballarat 03 53 · 43
- Balldale 02 60 · 50
- Balliang 03 53 · 43
- Ballidu 08 96 · 66
- Ballimore 02 68 · 58
- Ballina 02 66 · 56
- Ballugan 07 54 · 53 · 52
- Balmoral 03 55 · 45
- Balonne 07 46 · 45 · 75
- Balranald 03 50 · 40
- Bambaroo 07 47 · 44
- Bambilla 02 69 · 59
- Banana 07 49 · 48
- Banar 02 68 · 58
- Bandon Grove 02 49 · 40 · 41
- Bangerang 03 53 · 43
- Bangham 08 87 · 77
- Bankstown 02 97 · 96 · 98 +4
- Bannockburn 03 52 · 42
- Banoon 02 67 · 57
- Banyena 03 53 · 43
- Baradine 02 68 · 58
- Baralaba 07 49 · 48
- Barcaldine 07 46 · 45 · 75
- Barcoo 07 46 · 45 · 75
- Barellan 02 69 · 59
- Barham 03 54 · 44
- Barkly 07 47 · 44
- Barmedman 02 69 · 59
- Barmedman East 02 69 · 59
- Barmera 08 85 · 75
- Barnawartha 02 60 · 50
- Barraba 02 67 · 57
- Barrallier 02 48 · 38
- Barrier 02 68 · 58
- Barrinford 02 68 · 58
- Barwick 02 67 · 57
- Barwon Downs 03 52 · 42
- Batchelor 08 89 · 79
- Batemans Bay 02 44
- Bathurst 02 63 · 53
- Batlow 02 69 · 59
- Bauhinia 07 49 · 48
- Baw Baw 03 51 · 41
- Bawley Point 02 44
- Bayley Plains 08 86 · 76
- Beacon 08 96 · 66
- Beacon North 08 96 · 66
- Beaconsfield 03 63 · 67
- Bealiba 03 54 · 44
- Beaudesert 07 55 · 56
- Beaufort 03 53 · 43
- Beaufort River 08 98 · 68
- Beazleys Bridge 03 54 · 44
- Bedford Harbour 08 98 · 68
- Bedgerebong 02 68 · 58
- Beeac 03 52 · 42
- Beebo 07 46 · 45 · 75
- Beech Forest 03 52 · 42
- Beechmont 07 55 · 56
- Beechworth 03 57 · 47
- Beedelup 08 97 · 67
- Beenleigh 07 38 · 32 · 33 +4
- Bega 02 64
- Belka East 08 90 · 60
- Bell 07 46 · 45 · 75
- Bellata 02 67 · 57
- Bellingen 02 66 · 56
- Belyando 07 49 · 48
- Bemboka 02 64
- Ben Lomond 02 67 · 57
- Benalla 03 57 · 47
- Benaraby 07 49 · 48
- Benayeo 03 55 · 45
- Bencubbin 08 96 · 66
- Bendemeer 02 67 · 57
- Bendigo 03 54 · 44
- Bendoc 02 64
- Berkley Downs 02 68 · 58
- Berri 08 85 · 75
- Berridale 02 64
- Berrigan 03 58 · 48
- Berriwillock 03 50 · 40
- Berry 02 44
- Bessiebelle 03 55 · 45
- Bethungra 02 69 · 59
- Beulah 03 53 · 43
- Bevendale 02 48 · 38
- Beverley 08 96 · 66
- Beverley West 08 96 · 66
- Bibby Springs 08 96 · 66
- Bicheno 03 63 · 67
- Bidaminna 08 96 · 66
- Bidgeemia 02 69 · 59
- Biggenden 07 41 · 43
- Billa Billa 07 46 · 45 · 75
- Biloela 07 49 · 48
- Bimbadeen 07 46 · 45 · 75
- Binalong 02 62 · 61 · 51
- Binda 02 48 · 38
- Bindogundra 02 68 · 58
- Bindoon 08 95 · 55
- Bingara 02 67 · 57
- Bingegang 07 49 · 48
- Binnaway 02 68 · 58
- Birchip 03 54 · 44
- Birregurra 03 52 · 42
- Birriwa 02 63 · 53
- Black Stump 02 69 · 59
- Blackall 07 46 · 45 · 75
- Blackbutt 07 41 · 43
- Blacktown 02 96 · 98 · 99 +4
- Blackwater 07 49 · 48
- Blanchetown 08 85 · 75
- Blayney 02 63 · 53
- Blessington 03 63 · 67
- Blighty 03 58 · 48
- Bloomfield 07 40 · 42 · 70
- Blyth 08 88 · 78
- Bobadah 02 68 · 58
- Bobundara 02 64
- Bodallin 08 90 · 60
- Bodallin North 08 90 · 60
- Boddington 08 98 · 68
- Bogan Gate 02 68 · 58
- Boggabri 02 67 · 57
- Bohena 02 67 · 57
- Bokerup 08 98 · 68
- Bolgart 08 96 · 66
- Bollon 07 46 · 45 · 75
- Bombala 02 64
- Bonalbo 02 66 · 56
- Bonang 02 64
- Bonnay 02 68 · 58
- Bonnie Doon 03 57 · 47
- Bonnie Rock 08 90 · 60
- Bonshaw 07 46 · 45 · 75
- Booborowie 08 88 · 78
- Booleroo Centre 08 86 · 76
- Boomi 02 67 · 57
- Boona Mountain 02 68 · 58
- Boonah 07 54 · 53 · 52
- Boondooma 07 41 · 43
- Boorolong 02 67 · 57
- Boorooma 02 68 · 58
- Booroorban 02 69 · 59
- Boorowa 02 63 · 53
- Boort 03 54 · 44
- Booyal 07 41 · 43
- Borah Tank 02 68 · 58
- Borden 08 98 · 68
- Bordertown 08 87 · 77
- Boree Creek 02 69 · 59
- Borroloola 08 89 · 79
- Boscabel 08 98 · 68
- Bothwell 03 62 · 61
- Boulia 07 47 · 44
- Boundary Bend 03 50 · 40
- Bourke 02 68 · 58
- Bow Bridge 08 98 · 68
- Bow Hill 08 85 · 75
- Bowen 07 47 · 44
- Bowenville 07 46 · 45 · 75
- Bower 08 85 · 75
- Bowral 02 48 · 38
- Bowraville 02 65 · 55 · 35
- Box Creek 03 50 · 40
- Boyup Brook 08 97 · 67
- Bradfords 08 98 · 68
- Braemer 08 88 · 78
- Braidwood 02 48 · 38
- Branxton 02 49 · 40 · 41
- Brassi 03 58 · 48
- Breadalbane 02 48 · 38
- Bredbo 02 64
- Breeza 02 67 · 57
- Bremer Bay 08 98 · 68
- Brewarrina 02 68 · 58
- Briaba 07 47 · 44
- Bribbaree 02 63 · 53
- Bribie Island 07 34 · 30 · 31 +1
- Bridgetown 08 97 · 67
- Bridgewater 03 54 · 44
- Bridport 03 63 · 67
- Brigalow 07 46 · 45 · 75
- Bright 03 57 · 47
- Brighton 03 62 · 61
- Bringalily 07 46 · 45 · 75
- Brinkworth 08 88 · 78
- Broadford 03 57 · 47
- Broadsound 07 49 · 48
- Broke 02 65 · 55 · 35
- Broken Hill 08 80
- Brooklands 07 41 · 43
- Brookstead 07 46 · 45 · 75
- Brookton 08 96 · 66
- Broome 08 91 · 51
- Broomehill 08 98 · 68
- Brooweena 07 41 · 43
- Broughton 03 53 · 43
- Bruce Rock 08 90 · 60
- Bruie Plains 02 68 · 58
- Brunswick Junction 08 97 · 67
- Bruthen 03 51 · 41
- Brymaroo 07 46 · 45 · 75
- Buangor 03 53 · 43
- Buchan 03 51 · 41
- Buckinguy 02 68 · 58
- Buckland 07 49 · 48
- Buckrabanyule 03 54 · 44
- Buffalo 03 56
- Buffalo River 03 57 · 47
- Bulahdelah 02 49 · 40 · 41
- Bullaring 08 90 · 60
- Bullfinch 08 90 · 60
- Bullsbrook East 08 95 · 55
- Bunbury 08 97 · 67
- Bunda 02 69 · 59
- Bundaberg 07 41 · 43
- Bundanoon 02 48 · 38
- Bundarra 02 67 · 57
- Bundella 02 67 · 57
- Bundure 02 69 · 59
- Bungendore 02 62 · 61 · 51
- Bungonia 02 48 · 38
- Buninyong 03 53 · 43
- Bunker 07 41 · 43
- Bunnan 02 65 · 55 · 35
- Bunnor 02 67 · 65 · 57
- Bunya Mountains 07 46 · 45 · 75
- Bunyip 03 56
- Burakin 08 96 · 66
- Burcher 02 69 · 59
- Burdekin 07 47 · 44
- Burketown 07 47 · 44
- Burnett 07 41 · 43
- Burnie 03 64
- Burra (NSW) 02 69 · 59
- Burra (SA) 08 88 · 78
- Burracoppin 08 90 · 60
- Burracoppin South 08 90 · 60
- Burraga 02 63 · 53
- Burren Junction 02 67 · 57
- Burrinjuck 02 62 · 61 · 51
- Busselton 08 97 · 67
- Bute 08 88 · 78
- Byabarra 02 65 · 55 · 35
- Byfield 07 49 · 48
- Byford 08 95 · 55
- Bylong 02 63 · 53

C · 202 areas

- Cabbage Tree Creek 03 51 · 41
- Caboolture 07 54 · 53 · 52
- Cabramurra 02 64
- Cadoux 08 96 · 66
- Cairlocup 08 98 · 68
- Cairns 07 40 · 42 · 70
- Caldwell 03 58 · 48
- Calen 07 49 · 48
- Calingiri 08 96 · 66
- Callington 08 85 · 75
- Calliope 07 49 · 48
- Caloundra 07 54 · 53 · 52
- Caltowie 08 86 · 76
- Cambooya 07 46 · 45 · 75
- Camden 02 46
- Camooweal 07 47 · 44
- Campbell Town 02 46
- Campbelltown 02 46
- Camperdown 03 55 · 45
- Candelo 02 64
- Cann River 03 51 · 41
- Cannawigara 08 87 · 77
- Cannon Valley 07 49 · 48
- Canowindra 02 63 · 53
- Cape River 07 47 · 44
- Capel 08 97 · 67
- Capella 07 49 · 48
- Captains Flat 02 62 · 61 · 51
- Carabost 02 69 · 59
- Caragabal 02 63 · 53
- Caramut 03 55 · 45
- Carbine Creek 07 49 · 48
- Careunga 02 67 · 57
- Carinda 02 68 · 58
- Carisbrook 03 54 · 44
- Carmila 07 49 · 48
- Carnamah 08 99
- Carnamah West 08 99
- Carnarvon 08 99
- Caroda 02 67 · 57
- Carpentaria 08 89 · 79
- Carrathool 02 69 · 59
- Carrieton 08 86 · 76
- Cascade 08 90 · 60
- Casino 02 66 · 56
- Cassilis 02 63 · 53
- Casterton 03 55 · 45
- Castle Rock 02 65 · 55 · 35
- Castlemaine 03 54 · 44
- Cathcart 02 64
- Cavan 02 62 · 61 · 51
- Cavendish 03 55 · 45
- Cecil Plains 07 46 · 45 · 75
- Ceduna 08 86 · 76
- Cessnock 02 49 · 40 · 41
- Chahpingah 07 41 · 43
- Charleville 07 46 · 45 · 75
- Charlton 03 54 · 44
- Charters Towers 07 47 · 44
- Cheshunt 03 57 · 47
- Chetwynd 03 55 · 45
- Childers 07 41 · 43
- Chillagoe 07 40 · 42 · 70
- Chiltern 03 57 · 47
- Chinchilla 07 46 · 45 · 75
- Chittinup 08 98 · 68
- Christmas Island 08 91 · 51
- Clare 08 88 · 78
- Clarence Town 02 49 · 40 · 41
- Clarke 07 47 · 44
- Clayton 03 95 · 92 · 99 +2
- Clear Lake 03 53 · 43
- Cleary North 08 96 · 66
- Clermont 07 49 · 48
- Cleve 08 86 · 76
- Cleveland 07 38 · 32 · 33 +4
- Clifton 07 46 · 45 · 75
- Cloncurry 07 47 · 44
- Club Terrace 03 51 · 41
- Clydebank 03 51 · 41
- Coalbaggie 02 68 · 58
- Cobar 02 68 · 58
- Cobargo 02 64
- Cobden 03 55 · 45
- Cobram 03 58 · 48
- Cockatoo 07 46 · 45 · 75
- Cocos (Keeling) Island 08 91 · 51
- Coen 07 40 · 42 · 70
- Coffin Bay 08 86 · 76
- Coffs Harbour 02 66 · 56
- Cohuna 03 54 · 44
- Colac 03 52 · 42
- Colane 02 68 · 58
- Colbinabbin 03 54 · 44
- Coleambally 02 69 · 59
- Colebatch 08 87 · 77
- Colebrook 03 62 · 61
- Coleraine 03 55 · 45
- Collarenebri 02 67 · 57
- Collie (NSW) 02 68 · 58
- Collie (WA) 08 97 · 67
- Collinsville 07 47 · 44
- Collurabbie 08 90 · 60
- Colo Heights 02 45
- Colston Park 07 49 · 48
- Comara 02 65 · 55 · 35
- Combienbar 03 51 · 41
- Comboyne 02 65 · 55 · 35
- Comet 07 49 · 48
- Conargo 03 58 · 48
- Condamine 07 46 · 45 · 75
- Condingup 08 90 · 60
- Condobolin 02 68 · 58
- Congee 08 98 · 68
- Conmurra 08 87 · 77
- Connors Range 07 49 · 48
- Coober Pedy 08 86 · 76
- Coojar 03 55 · 45
- Cooktown 07 40 · 42 · 70
- Coolabah 02 68 · 58
- Coolac 02 69 · 59
- Coolah 02 63 · 53
- Coolamon 02 69 · 59
- Coolatai 02 67 · 57
- Cooma 02 64
- Coomalbidgup 08 90 · 60
- Coomallo 08 96 · 66
- Coomberdale 08 96 · 66
- Coominya 07 54 · 53 · 52
- Coonabarabran 02 68 · 58
- Coonalpyn 08 85 · 75
- Coonamble 02 68 · 58
- Coonawarra 08 87 · 77
- Coondarra 07 46 · 45 · 75
- Coopernook 02 65 · 55 · 35
- Coorabie 08 86 · 76
- Coorow 08 99
- Coorow West 08 99
- Cooroy 07 54 · 53 · 52
- Cootamundra 02 69 · 59
- Cooyar 07 46 · 45 · 75
- Copeton Dam 02 67 · 57
- Copeville 08 85 · 75
- Copmanhurst 02 66 · 56
- Coppabella 02 60 · 50
- Corackerup 08 98 · 68
- Cornalla 03 58 · 48
- Corowa 02 60 · 50
- Corrigin 08 90 · 60
- Corrigin West 08 90 · 60
- Corryong 02 60 · 50
- Cottonvale 07 46 · 45 · 75
- Coulta 08 86 · 76
- Courela 08 86 · 76
- Coutts Crossing 02 66 · 56
- Cowabbie 02 69 · 59
- Cowangie 03 50 · 40
- Cowell 08 86 · 76
- Cowes 03 59 · 49
- Cowra 02 63 · 53
- Cracow 07 49 · 48
- Craigieburn 03 93 · 92 · 99 +2
- Craigleigh 02 67 · 57
- Cranbourne 03 59 · 49
- Cranbrook 08 98 · 68
- Creightons Creek 03 57 · 47
- Cressy 03 52 · 42
- Creswick 03 53 · 43
- Crookwell 02 48 · 38
- Croppa Creek 02 67 · 57
- Crossdale 07 54 · 53 · 52
- Crows Nest 07 46 · 45 · 75
- Croydon 03 97 · 92 · 98 +2
- Croydon (Qld) 07 47 · 44
- Crymelon 03 53 · 43
- Crystal Brook 08 86 · 76
- Cuballing 08 98 · 68
- Cudal 02 63 · 53
- Cudgewa 02 60 · 50
- Cue 08 99
- Culburra 08 85 · 75
- Culcairn 02 60 · 50
- Culgoa (Qld) 07 46 · 45 · 75
- Culgoa (Vic) 03 50 · 40
- Cumborah 02 68 · 58
- Cummins 08 86 · 76
- Cumnock 02 63 · 53
- Cunderdin 08 96 · 66
- Cunderdin North 08 96 · 66
- Cundinup 08 97 · 67
- Cunnamulla 07 46 · 45 · 75
- Cunningham 07 46 · 45 · 75
- Cunninyeuk 03 50 · 40
- Curban 02 68 · 58
- Curlewis 02 67 · 57
- Currabubula 02 67 · 57
- Curramulka 08 88 · 78
- Currawarna 02 69 · 59
- Currie 03 64
- Curyo 03 50 · 40
- Cuttabri 02 67 · 57
- Cuttaburra 02 68 · 58

D · 85 areas

- Dadswells Bridge 03 53 · 43
- Daintree 07 40 · 42 · 70
- Dalbeg 07 47 · 44
- Dalby 07 46 · 45 · 75
- Dale River 08 96 · 66
- Dalgety 02 64
- Dalwallinu 08 96 · 66
- Dalwallinu West 08 96 · 66
- Daly 08 89 · 79
- Dampier 08 91 · 51
- Dandaloo 02 68 · 58
- Dandaragan 08 96 · 66
- Dandenong 03 97 · 92 · 99 +4
- Dangin 08 96 · 66
- Dardanup 08 97 · 67
- Dargo 03 51 · 41
- Darkan 08 97 · 67
- Darke Peak 08 86 · 76
- Darlington 03 55 · 45
- Darlington Point 02 69 · 59
- Darr Creek 07 46 · 45 · 75
- Dartmoor 03 55 · 45
- Dartmouth 02 60 · 50
- Davenport 08 89 · 79
- Dayboro 07 34 · 53 · 30 +2
- Daylesford 03 53 · 43
- De Grey 08 91 · 51
- Deepwater 02 67 · 57
- Delegate 02 64
- Deloraine 03 63 · 67
- Delungra 02 67 · 57
- Denbarker 08 98 · 68
- Denham 08 99
- Deniliquin 03 58 · 48
- Denman 02 65 · 55 · 35
- Denmark 08 98 · 68
- Derby 08 91 · 51
- Derrinallum 03 55 · 45
- Devlins Bridge 03 57 · 47
- Devonport 03 64
- Diamantina 07 46 · 45 · 75
- Diamondy 07 46 · 45 · 75
- Dimboola 03 53 · 43
- Dimbulah 07 40 · 42 · 70
- Dingee 03 54 · 44
- Dingo 07 49 · 48
- Dingo Beach 07 49 · 48
- Dinner Plain 03 51 · 41
- Dinninup 08 97 · 67
- Dinninup North 08 97 · 67
- Dirranbandi 07 46 · 45 · 75
- Dolo 08 80
- Donald 03 54 · 44
- Dongara 08 99
- Dongolocking 08 98 · 68
- Donnybrook 08 97 · 67
- Dookie 03 58 · 48
- Doomadgee 07 47 · 44
- Dorodong 03 55 · 45
- Dorrigo 02 66 · 56
- Double Peaks 02 68 · 58
- Dover 03 62 · 61
- Dowerin 08 96 · 66
- Drake 02 67 · 57
- Duaringa 07 49 · 48
- Dubbo 02 68 · 58
- Dudinin 08 98 · 68
- Dukin 08 96 · 66
- Dulacca 07 46 · 45 · 75
- Dulyalbin 08 90 · 60
- Dumbleyung 08 98 · 68
- Dunalley 03 62 · 61
- Dundas 08 90 · 60
- Dundonnell 03 55 · 45
- Dunedoo 02 63 · 53
- Dungog 02 49 · 40 · 41
- Dunkeld 03 55 · 45
- Dunmore 07 46 · 45 · 75
- Dunolly 03 54 · 44
- Dunwich 07 34 · 30 · 31 +1
- Dural 02 96 · 99 · 84 +2
- Durham Downs 07 46 · 45 · 75
- Dwellingup 08 95 · 55
- Dyraaba 02 66 · 56
- Dysart 07 49 · 48

E · 49 areas

- East Gresford 02 49 · 40 · 41
- Ebor 02 67 · 57
- Eccleston 02 49 · 40 · 41
- Echuca 03 54 · 44
- Ecklin 03 55 · 45
- Eddington 07 47 · 44
- Eden 02 64
- Edenhope 03 55 · 45
- Edward River 07 40 · 42 · 70
- Egansford 02 69 · 59
- Eidsvold 07 41 · 43
- Eildon 03 57 · 47
- Ejanding 08 96 · 66
- Elbow Valley 07 46 · 45 · 75
- Elcombe 02 67 · 57
- Ellenborough 02 65 · 55 · 35
- Ellerston 02 65 · 55 · 35
- Elliott (NT) 08 89 · 79
- Elliston 08 86 · 76
- Elmhurst 03 53 · 43
- Elmore 03 54 · 44
- Eltham 03 94 · 92 · 90 +1
- Emerald (Qld) 07 49 · 48
- Emerald (Vic) 03 59 · 49
- Emita 03 63 · 67
- Emmaville 02 67 · 57
- Eneabba 08 99
- Eneabba North 08 99
- Eneabba South 08 99
- Engadine 02 95 · 99 · 85 +1
- Ensay 03 51 · 41
- Erica 03 51 · 41
- Eschol 07 46 · 45 · 75
- Esk 07 54 · 53 · 52
- Eskdale 02 60 · 50
- Esperance 08 90 · 60
- Etheridge 07 40 · 42 · 70
- Ettrick 02 66 · 56
- Euchareena 02 63 · 53
- Eucumbene 02 64
- Eudunda 08 85 · 75
- Eugowra 02 68 · 58
- Euramo 07 40 · 42 · 70
- Euroa 03 57 · 47
- Evandale 03 63 · 67
- Everard 08 86 · 76
- Exeter 03 63 · 67
- Exmouth 08 99
- Eyre 08 90 · 60

F · 23 areas

- Fairholme 02 68 · 58
- Falls Creek 03 57 · 47
- Farnsfield 07 41 · 43
- Farrendale 02 68 · 58
- Finch Hatton 07 49 · 48
- Fingal 03 63 · 67
- Finley 03 58 · 48
- Fitzgerald 08 98 · 68
- Fitzroy Crossing 08 91 · 51
- Fitzroy West 07 49 · 48
- Flinders 07 47 · 44
- Flowerdale 03 57 · 47
- Forbes 02 68 · 58
- Forster 02 65 · 55 · 35
- Foster 03 56
- Frances 08 87 · 77
- Fraser Island 07 41 · 43
- Frazers Creek 02 67 · 57
- Freeling 08 85 · 75 · 78
- Freestone 07 46 · 45 · 75
- Fremantle 08 94 · 93 · 92 +3
- Frogmore 02 63 · 53
- Frome 08 86 · 76

G · 131 areas

- Gabbin 08 96 · 66
- Gabbin North 08 96 · 66
- Gaeta 07 41 · 43
- Gairdner (SA) 08 86 · 76
- Gairdner (WA) 08 98 · 68
- Gala Vale 02 69 · 59
- Galilee 07 46 · 45 · 75
- Galong 02 63 · 53
- Galore 02 69 · 59
- Ganmain 02 69 · 59
- Garah 02 67 · 57
- Gargett 07 49 · 48
- Garnant 07 49 · 48
- Gatton 07 54 · 53 · 52
- Gawler 08 85 · 75 · 78
- Gayfield 07 49 · 48
- Gayndah 07 41 · 43
- Gearys Gap 02 62 · 61 · 51
- Geelong 03 52 · 42
- Geeveston 03 62 · 61
- Gelantipy 03 51 · 41
- Gemfields 07 49 · 48
- Genoa 03 51 · 41
- George Town 08 86 · 76
- Georgetown 08 86 · 76
- Georgetown (Qld) 07 40 · 42 · 70
- Georgina 07 47 · 44
- Geraldton 08 99
- Gerang Gerung 03 53 · 43
- Geranium 08 85 · 75
- Gerogery 02 60 · 50
- Geurie 02 68 · 58
- Gibson 08 90 · 60
- Gidgegannup 08 95 · 55
- Gilgandra 02 68 · 58
- Gilgooma 02 68 · 58
- Gillingarra 08 96 · 66
- Gin Gin 08 95 · 55
- Ginghet 02 68 · 58
- Gingin 08 95 · 55
- Gingkin 02 63 · 53
- Girilambone 02 68 · 58
- Giru 07 47 · 44
- Gisborne 03 54 · 44
- Gladstone (Qld) 07 49 · 48
- Gladstone (SA) 08 86 · 76
- Gladstone (Tas) 03 63 · 67
- Glen Davis 02 63 · 53
- Glen Elgin 02 67 · 57
- Glen Innes 02 67 · 57
- Glencoe 02 67 · 57
- Glendambo 08 86 · 76
- Glenden 07 49 · 48
- Glendonbrook 02 65 · 55 · 35
- Glengarry 03 63 · 67
- Glenhope 07 46 · 45 · 75
- Glenisla 03 53 · 43
- Glenorchy 03 53 · 43
- Glenreagh 02 66 · 56
- Glenthompson 03 55 · 45
- Gloucester 02 65 · 55 · 35
- Gnowangerup 08 98 · 68
- Gnowellen 08 98 · 68
- Golden Beach 03 51 · 41
- Goldfields 08 90 · 60
- Gollan 02 68 · 58
- Golspie 02 48 · 38
- Goodlands 08 96 · 66
- Goodooga 02 68 · 58
- Goolgowi 02 69 · 59
- Goolhi 02 67 · 57
- Gooloogong 02 63 · 53
- Goolwa 08 85 · 75
- Goomalling 08 96 · 66
- Goomarin 08 90 · 60
- Goombi 07 46 · 45 · 75
- Goombungee 07 46 · 45 · 75
- Goondiwindi 07 46 · 45 · 75
- Goongerah 03 51 · 41
- Goorianawa 02 68 · 58
- Goornong 03 54 · 44
- Gooroolba 07 41 · 43
- Goovigen 07 49 · 48
- Gordon 03 64
- Gordonvale 07 40 · 42 · 70
- Gormandale 03 51 · 41
- Goroke 03 53 · 43
- Gosford 02 43
- Goulburn 02 48 · 38
- Gowar East 03 54 · 44
- Grafton 02 66 · 56
- Graman 02 67 · 57
- Grass Patch 08 90 · 60
- Grawin 02 68 · 58
- Graytown 03 57 · 47
- Great Bight 08 86 · 76
- Great Sandy 08 91 · 51
- Great Victoria 08 90 · 60
- Greenethorpe 02 63 · 53
- Greenmount 07 46 · 45 · 75
- Greenvale 07 47 · 44
- Greenways 08 87 · 77
- Grenfell 02 63 · 53
- Gretna 03 62 · 61
- Griffith 02 69 · 59
- Grong Grong 02 69 · 59
- Guilderton 08 95 · 55
- Gulargambone 02 68 · 58
- Gulf 07 47 · 44
- Gulgong 02 63 · 53
- Guluguba 07 46 · 45 · 75
- Gumlu 07 47 · 44
- Gunalda 07 54 · 53 · 52
- Gunbar 02 69 · 59
- Gunbower 03 54 · 44
- Gundabloui 02 67 · 57
- Gundagai 02 69 · 59
- Gundaroo 02 62 · 61 · 51
- Gundillion 02 48 · 38
- Gunnedah 02 67 · 57
- Gunning 02 48 · 38
- Gunpowder 07 47 · 44
- Gununa 07 47 · 44
- Gunyerwarildi 02 67 · 57
- Guranu 08 99
- Gurley 02 67 · 57
- Gurrai 08 85 · 75
- Gutha West 08 99
- Guyra 02 67 · 57
- Gwabegar 02 68 · 58
- Gympie 07 54 · 53 · 52

H · 60 areas

- Haddon 07 46 · 45 · 75
- Haden 07 46 · 45 · 75
- Halbury 08 88 · 78
- Halidon 08 85 · 75
- Halifax 07 47 · 44
- Hall's Creek (WA) 08 91 · 51
- Hallett 08 88 · 78
- Halls Creek 02 67 · 57
- Halls Gap 03 53 · 43
- Hamilton 03 55 · 45
- Hamley Bridge 08 85 · 75 · 78
- Hampton 02 63 · 53
- Harcourt 03 54 · 44
- Harden 02 63 · 53
- Harrietville 03 57 · 47
- Harrismith 08 98 · 68
- Harrisville 07 54 · 53 · 52
- Harrow 03 55 · 45
- Hartley 08 85 · 75
- Hartville 08 98 · 68
- Harvey 08 97 · 67
- Hawker 08 86 · 76
- Hawkesdale 03 55 · 45
- Hay 02 69 · 59
- Healesville 03 59 · 49
- Heathcote 03 54 · 44
- Helensburgh 02 42
- Helidon 07 46 · 45 · 75
- Henty 02 69 · 59
- Herbert 08 86 · 76
- Herberton 07 40 · 42 · 70
- Hermidale 02 68 · 58
- Hermitage 03 62 · 61
- Hernani 02 66 · 56
- Herne Hill 08 62 · 92 · 64 +3
- Heyfield 03 51 · 41
- Heywood 03 55 · 45
- Hill End (NSW) 02 63 · 53
- Hill End (Vic) 03 56
- Hillston 02 69 · 59
- Hodgson Range 07 49 · 48
- Holbrook 02 60 · 50
- Holland Rocks 08 98 · 68
- Holleton 08 90 · 60
- Home Hill 07 47 · 44
- Hopetoun (Vic) 03 50 · 40
- Hopetoun (WA) 08 98 · 68
- Hopevale (Qld) 07 40 · 42 · 70
- Horsham 03 53 · 43
- Howard 07 41 · 43
- Howatharra 08 99
- Howes Valley 02 65 · 55 · 35
- Howlong 02 60 · 50
- Hughenden 07 47 · 44
- Humula 02 69 · 59
- Hunter Springs 02 65 · 55 · 35
- Huonville 03 62 · 61
- Huskisson 02 44
- Hyden 08 98 · 68
- Hyden East 08 98 · 68

I · 19 areas

- Icy Creek 03 56
- Idaville 02 65 · 55 · 35
- Imbil 07 54 · 53 · 52
- Indian Pacific 08 86 · 76
- Ingham 07 47 · 44
- Ingleba 02 67 · 57
- Inglewood (Qld) 07 46 · 45 · 75
- Inglewood (Vic) 03 54 · 44
- Injune 07 46 · 45 · 75
- Innisfail 07 40 · 42 · 70
- Innot Hot Springs 07 40 · 42 · 70
- Inverell 02 67 · 57
- Inverleigh 03 52 · 42
- Ipswich 07 38 · 32 · 33 +4
- Iron Baron 08 86 · 76
- Iron Knob 08 86 · 76
- Isaac River 07 49 · 48
- Isisford 07 46 · 45 · 75
- Ivanhoe 02 69 · 59

J · 30 areas

- Jabiru 08 89 · 79
- Jacup 08 98 · 68
- Jaloran 08 98 · 68
- Jamestown 08 86 · 76
- Jamieson 03 57 · 47
- Jandowae 07 46 · 45 · 75
- Jangardup 08 97 · 67
- Jarklin 03 54 · 44
- Jelkobine 08 96 · 66
- Jennacubbine 08 96 · 66
- Jeparit 03 53 · 43
- Jerdacuttup 08 98 · 68
- Jericho 07 46 · 45 · 75
- Jerilderie 03 58 · 48
- Jerramungup 08 98 · 68
- Jerrys Plains 02 65 · 55 · 35
- Jilliga 02 44
- Jimaringle 03 58 · 48
- Jimboomba 07 55 · 56
- Jimbour 07 46 · 45 · 75
- Jimna 07 54 · 53 · 52
- Jindabyne South 02 64
- Jingalup 08 98 · 68
- Johnstown West 07 41 · 43
- Jondaryan 07 46 · 45 · 75
- Julia Creek 07 47 · 44
- Jundah 07 46 · 45 · 75
- Junee 02 69 · 59
- Junee Reefs 02 69 · 59
- Jurien 08 96 · 66

K · 97 areas

- Kadina 08 88 · 78
- Kalamunda 08 92 · 62 · 64 +3
- Kalangadoo 08 87 · 77
- Kalannie 08 96 · 66
- Kalannie East 08 96 · 66
- Kalbar 07 54 · 53 · 52
- Kalbarri 08 99
- Kalgoorlie 08 90 · 60
- Kalkadoon 07 47 · 44
- Kalkallo 03 97 · 92 · 87 +1
- Kalkee 03 53 · 43
- Kambalda 08 90 · 60
- Kandos 02 63 · 53
- Kaniva 03 53 · 43
- Kapinnie 08 86 · 76
- Kapunda 08 85 · 75
- Karatta 08 85 · 75
- Karawinna 03 50 · 40
- Karlgarin 08 98 · 68
- Karloning 08 90 · 60
- Karoonda 08 85 · 75
- Karratha 08 91 · 51
- Karuah 02 49 · 40 · 41
- Karumba 07 47 · 44
- Katamatite 03 58 · 48
- Katandra West 03 58 · 48
- Katanning 08 98 · 68
- Katherine 08 89 · 79
- Katoomba 02 47
- Keilira 08 87 · 77
- Keith 08 87 · 77
- Kellerberrin 08 90 · 60
- Kelly 08 86 · 76
- Kelvin 02 67 · 57
- Kempsey 02 65 · 55 · 35
- Kempton 03 62 · 61
- Kenilworth 07 54 · 53 · 52
- Kennedys Creek 03 52 · 42
- Kerang 03 54 · 44
- Kerry 07 55 · 56
- Kia Ora 07 54 · 53 · 52
- Kiacatoo 02 68 · 58
- Kialla East 03 58 · 48
- Kiama 02 42
- Kidston 07 40 · 42 · 70
- Kikoira 02 69 · 59
- Kilbeggan 07 46 · 45 · 75
- Kilcoy 07 54 · 53 · 52
- Kilkivan 07 54 · 53 · 52
- Killarney 07 46 · 45 · 75
- Killawarra 03 57 · 47
- Killongbutta 02 63 · 53
- Kilmore 03 57 · 47
- Kimba 08 86 · 76
- King Valley 03 57 · 47
- Kingaroy 07 41 · 43
- Kinglake 03 57 · 47
- Kingscote 08 85 · 75
- Kingston Se 08 87 · 77
- Kingstown 02 67 · 57
- Kirk 07 47 · 44
- Kobyboyn 03 57 · 47
- Koetong 02 60 · 50
- Kojaneerup 08 98 · 68
- Kojonup 08 98 · 68
- Kondinin 08 98 · 68
- Kongorong 08 87 · 77
- Konnongorring 08 96 · 66
- Koo Wee Rup 03 59 · 49
- Koongawa 08 86 · 76
- Koorawatha 02 63 · 53
- Koorda 08 96 · 66
- Kooringal 07 34 · 30 · 31 +1
- Koppio 08 86 · 76
- Korbelka 08 90 · 60
- Korong Vale 03 54 · 44
- Korumburra 03 56
- Koumala 07 49 · 48
- Kowanyama 07 40 · 42 · 70
- Krambach 02 65 · 55 · 35
- Kronkup 08 98 · 68
- Kukerin 08 98 · 68
- Kulin 08 98 · 68
- Kulin West 08 98 · 68
- Kumbarilla 07 46 · 45 · 75
- Kumbia 07 41 · 43
- Kununurra 08 91 · 51
- Kupunn 07 46 · 45 · 75
- Kuranda 07 40 · 42 · 70
- Kuringup 08 98 · 68
- Kurrajong Heights 02 45
- Kyabram 03 58 · 48
- Kyalite 03 50 · 40
- Kyancutta 08 86 · 76
- Kyeamba 02 69 · 59
- Kyneton 03 54 · 44
- Kyogle 02 66 · 56

L · 93 areas

- Lachlan 02 69 · 59
- Laen 03 54 · 44
- Laffer 08 87 · 77
- Laguna 02 49 · 40 · 41
- Laharum 03 53 · 43
- Laheys Creek 02 63 · 53
- Laidley 07 54 · 53 · 52
- Lake Bolac 03 53 · 43
- Lake Cargelligo 02 68 · 58
- Lake Clifton 08 97 · 95 · 67
- Lake Grace 08 98 · 68
- Lake King 08 98 · 68
- Lake Magenta 08 98 · 68
- Lake Mason 08 99
- Lake Meran 03 54 · 44
- Lake Mundi 03 55 · 45
- Lake Oconnor 08 98 · 68
- Lake Toolbrunup 08 98 · 68
- Lakeland 07 40 · 42 · 70
- Lakes Entrance 03 51 · 41
- Lalalty 03 58 · 48
- Lalbert 03 54 · 44
- Lameroo 08 85 · 75
- Lancelin 08 96 · 66
- Landervale 02 69 · 59
- Landsborough 03 53 · 43
- Langhorne Creek 08 85 · 75
- Lara 03 52 · 42
- Latham 08 99
- Launceston 03 63 · 67
- Laura 08 86 · 76
- Lavers Hill 03 52 · 42
- Laverton 08 90 · 60
- Lawrence 02 66 · 56
- Lawson 02 47
- Leadville 02 63 · 53
- Learmonth 03 53 · 43
- Leeman 08 99
- Leeton 02 69 · 59
- Leeville 02 66 · 56
- Legume 07 46 · 45 · 75
- Leicester Park 02 60 · 50
- Leichhardt Range 07 47 · 44
- Leigh Creek South 08 86 · 76
- Leinster 08 90 · 60
- Leongatha 03 56
- Leonora 08 90 · 60
- Leopold 08 91 · 51
- Lethebrook 07 49 · 48
- Leyburn 07 46 · 45 · 75
- Licola 03 51 · 41
- Lightning Ridge 02 68 · 58
- Lilydale 03 63 · 67
- Limbri 02 67 · 57
- Limekilns 02 63 · 53
- Lindenow 03 51 · 41
- Linton 03 53 · 43
- Lismore (NSW) 02 66 · 56
- Lismore (Vic) 03 55 · 45
- Liston 07 46 · 45 · 75
- Lithgow 02 63 · 53
- Little Billabong 02 60 · 50
- Little Swanport 03 62 · 61
- Liverpool 02 96 · 97 · 98 +5
- Llanelly 03 54 · 44
- Loch Sport 03 51 · 41
- Lochaber 08 87 · 77
- Lochiel 08 88 · 78
- Lock 08 86 · 76
- Lockhart 02 69 · 59
- Lockhart River 07 40 · 42 · 70
- Lockington 03 54 · 44
- Logan 03 54 · 44
- Logie Brae 03 58 · 48
- Long Pocket 07 47 · 44
- Longford 03 63 · 67
- Longreach 07 46 · 45 · 75
- Longwood 03 57 · 47
- Lord Howe Island 02 65 · 55 · 35
- Lorne 03 52 · 42
- Lorquon 03 53 · 43
- Lost River 02 48 · 38
- Lowbank 08 85 · 75
- Lowmead 07 41 · 43
- Lowood 07 54 · 53 · 52
- Loxton 08 85 · 75
- Lucindale 08 87 · 77
- Lucindale South 08 87 · 77
- Lue 02 63 · 53
- Lumeah 08 98 · 68
- Lynd Range 07 46 · 45 · 75
- Lyndhurst 02 63 · 53
- Lynton 08 99

M · 225 areas

- Mabins Well 03 58 · 48
- Macalister 07 46 · 45 · 75
- Macarthur 03 55 · 45
- Mackay 07 49 · 48
- Macksville 02 65 · 55 · 35
- Maclean 02 66 · 56
- Maffra 03 51 · 41
- Magitup 08 98 · 68
- Magometon 02 68 · 58
- Maidenwell 07 41 · 43
- Maimuru 02 63 · 53
- Maitland (NSW) 02 49 · 40 · 41
- Maitland (SA) 08 88 · 78
- Makin 08 87 · 77
- Malanda 07 40 · 42 · 70
- Maldon 03 54 · 44
- Maleny 07 54 · 53 · 52
- Malinong 08 85 · 75
- Mallacoota 03 51 · 41
- Mallala 08 85 · 75
- Mallan 03 50 · 40
- Mallanganee 02 66 · 56
- Mambray Creek 08 86 · 76
- Manangatang 03 50 · 40
- Mandagery 02 68 · 58
- Mandurah 08 95 · 55
- Mangoplah 02 69 · 59
- Mangrove Mountain 02 43
- Manildra 02 63 · 53
- Manilla 02 67 · 57
- Manjimup 08 97 · 67
- Mannum 08 85 · 75
- Mannus 02 69 · 59
- Mansfield 03 57 · 47
- Mantung 08 85 · 75
- Manumbar 07 41 · 43
- Manypeaks 08 98 · 68
- Manypeaks North 08 98 · 68
- Marama 08 85 · 75
- Maranoa 07 46 · 45 · 75
- Marble Bar 08 91 · 51
- Marchagee 08 99
- Marcollat 08 87 · 77
- Mardale 07 49 · 48
- Mareeba 07 40 · 42 · 70
- Margaret River 08 97 · 67
- Margate 03 62 · 61
- Marion Bay 08 88 · 78
- Marla 08 86 · 76
- Marlborough 07 49 · 48
- Marnoo 03 53 · 43
- Marong 03 54 · 44
- Maroon 07 54 · 53 · 52
- Maroona 03 53 · 43
- Marple 02 67 · 57
- Marrawah 03 64
- Marsden 02 69 · 59
- Marulan 02 48 · 38
- Marvel Loch 08 90 · 60
- Maryborough (Qld) 07 41 · 43
- Maryborough (Vic) 03 54 · 44
- Marybrook 08 97 · 67
- Maryfarms 07 40 · 42 · 70
- Marysville 03 59 · 49
- Mathinna 03 63 · 67
- Mathoura 03 58 · 48
- Maude 02 69 · 59
- Maydena 03 62 · 61
- Mclaren Vale 08 83 · 84 · 82 +4
- Meadow Flat 02 63 · 53
- Meandarra 07 46 · 45 · 75
- Meckering 08 96 · 66
- Meekatharra 08 99
- Meerlieu 03 51 · 41
- Melbergen 02 69 · 59
- Melrose 08 86 · 76
- Mendel 08 99
- Mendooran 02 68 · 58
- Menindee 08 80
- Meningie 08 85 · 75
- Meningie East 08 85 · 75
- Meredith 03 52 · 42
- Merimbula 02 64
- Merino 03 55 · 45
- Merredin 08 90 · 60
- Merriganowry 02 63 · 53
- Merriwa 02 65 · 55 · 35
- Merriwagga 02 69 · 59
- Mettler 08 98 · 68
- Miamba 07 46 · 45 · 75
- Michelago 02 62 · 61 · 51
- Miclere 07 49 · 48
- Middlemount 07 49 · 48
- Miena 03 62 · 61
- Milang 08 85 · 75
- Milbrulong 02 69 · 59
- Mildura 03 50 · 40
- Miles 07 46 · 45 · 75
- Miling 08 96 · 66
- Millaa Millaa 07 40 · 42 · 70
- Millaroo 07 47 · 44
- Millicent 08 87 · 77
- Millmerran 07 46 · 45 · 75
- Millstream 08 91 · 51
- Millthorpe 02 63 · 53
- Miltalie 08 86 · 76
- Milton-Ulladulla 02 44
- Milvale 02 63 · 53
- Mingenew 08 99
- Minimay 03 53 · 43
- Minlaton 08 88 · 78
- Minnamoolka 07 40 · 42 · 70
- Minnipa 08 86 · 76
- Mintabie 08 86 · 76
- Minyip 03 53 · 43
- Mirboo North 03 56
- Miriam Vale 07 49 · 48
- Mirriadool 02 67 · 57
- Mitchell (Qld) 07 46 · 45 · 75
- Mitchell (WA) 08 91 · 51
- Mitiamo 03 54 · 44
- Mittyack 03 50 · 40
- Mole Creek 03 63 · 67
- Molloy 07 40 · 42 · 70
- Molong 02 63 · 53
- Moltema 03 63 · 67
- Monkoora 08 87 · 77
- Monogorilby 07 41 · 43
- Monteagle 02 63 · 53
- Monto 07 41 · 43
- Moodiarrup 08 98 · 68
- Moona Plains 02 67 · 57
- Moonambel 03 54 · 44
- Moonan Flat 02 65 · 55 · 35
- Moonford 07 41 · 43
- Moonie 07 46 · 45 · 75
- Moonta 08 88 · 78
- Moora 08 96 · 66
- Moore 07 54 · 53 · 52
- Moranbah 07 49 · 48
- Morawa 08 99
- Morchard 08 86 · 76
- Moree 02 67 · 57
- Morgan 08 85 · 75
- Mornington 03 59 · 49
- Mortlake 03 55 · 45
- Morundah 02 69 · 59
- Moruya 02 44
- Morven (Qld) 07 46 · 45 · 75
- Morwell 03 51 · 41
- Mossman 07 40 · 42 · 70
- Moulamein 03 58 · 48
- Moulyinning 08 98 · 68
- Mount Barker (SA) 08 83 · 84 · 81 +3
- Mount Barker (WA) 08 98 · 68
- Mount Beaumont 08 90 · 60
- Mount Beauty 03 57 · 47
- Mount Bruce 08 91 · 51
- Mount Buller 03 57 · 47
- Mount Coolon 07 49 · 48
- Mount Foster 02 68 · 58
- Mount Fox 07 47 · 44
- Mount Gambier 08 87 · 77
- Mount Gardiner 07 49 · 48
- Mount Garnet 07 40 · 42 · 70
- Mount George (NSW) 02 65 · 55 · 35
- Mount George (WA) 08 99
- Mount Hampton 08 90 · 60
- Mount Helena 08 95 · 55
- Mount Herring 02 68 · 58
- Mount Hope 08 86 · 76
- Mount Isa 07 47 · 44
- Mount Larcom 07 49 · 48
- Mount Madden 08 98 · 68
- Mount Magnet 08 99
- Mount Merivale 08 90 · 60
- Mount Morgan 07 49 · 48
- Mount Olive 02 65 · 55 · 35
- Mount Perry 07 41 · 43
- Mount Pleasant 08 85 · 75
- Mount Richmond 03 55 · 45
- Mount Stirling 08 90 · 60
- Mount Surprise 07 40 · 42 · 70
- Mount Taylor 03 51 · 41
- Mount Tyson 07 46 · 45 · 75
- Mount Walker South 08 90 · 60
- Mount Wallace 03 53 · 43
- Mount Wells 08 95 · 55
- Mount Wilson 02 47
- Moura 07 49 · 48
- Moyhu 03 57 · 47
- Moyston 03 53 · 43
- Mudamuckla 08 86 · 76
- Mudgee 02 63 · 53
- Mukinbudin 08 90 · 60
- Mulbring 02 49 · 40 · 41
- Mulgildie 07 41 · 43
- Mulgoa 02 47
- Mullaley 02 67 · 57
- Mullengudgery 02 68 · 58
- Mullewa 08 99
- Mullumbimby 02 66 · 56
- Mundubbera 07 41 · 43
- Mungery 02 68 · 58
- Mungindi 02 67 · 57
- Munglinup 08 90 · 60
- Munro 03 51 · 41
- Muntadgin East 08 90 · 60
- Muradup 08 98 · 68
- Murgon 07 41 · 43
- Murrabit 03 54 · 44
- Murray Bridge 08 85 · 75
- Murrayville 03 50 · 40
- Murringo 02 63 · 53
- Murrurundi 02 65 · 55 · 35
- Murtoa 03 53 · 43
- Murwillumbah 02 66 · 56
- Muswellbrook 02 65 · 55 · 35
- Mutarnee 07 47 · 44
- Mutchilba 07 40 · 42 · 70
- Muttaburra 07 46 · 45 · 75
- Myalup 08 97 · 67
- Myamley 02 68 · 58
- Mypolonga 08 85 · 75
- Myrtleford 03 57 · 47

N · 78 areas

- Nabawa 08 99
- Nagambie 03 57 · 47
- Nalyerlup 08 98 · 68
- Nambour 07 54 · 53 · 52
- Nanango 07 41 · 43
- Nandaly 03 50 · 40
- Nangetty 08 99
- Nangiloc 03 50 · 40
- Nangus 02 69 · 59
- Nannup 08 97 · 67
- Nantawarra 08 88 · 78
- Naracoorte 08 87 · 77
- Naradhan 02 68 · 58
- Narembeen 08 90 · 60
- Narembeen East 08 90 · 60
- Nariel 02 60 · 50
- Narooma 02 44
- Narrabri 02 67 · 57
- Narraburra 02 69 · 59
- Narrakine 08 98 · 68
- Narran 02 68 · 58
- Narrandera 02 69 · 59
- Narrogin 08 98 · 68
- Narromine 02 68 · 58
- Narrung 08 85 · 75
- Nathalia 03 58 · 48
- Nathan Gorge 07 49 · 48
- Natimuk 03 53 · 43
- Natya 03 50 · 40
- Navarre 03 53 · 43
- Nebo 07 49 · 48
- Neerim South 03 56
- Neilrex 02 68 · 58
- Nelshaby 08 86 · 76
- Nelson Bay 02 49 · 40 · 41
- Neridup 08 90 · 60
- Nerriga 02 48 · 38
- Neville 02 63 · 53
- New Norfolk 03 62 · 61
- New Well 08 85 · 75
- Newcastle 02 49 · 40 · 41
- Newdegate 08 98 · 68
- Newdegate East 08 98 · 68
- Newdegate North 08 98 · 68
- Newman 08 91 · 51
- Newstead 03 54 · 44
- Nhill 03 53 · 43
- Nhulunbuy 08 89 · 79
- Nimbin 02 66 · 56
- Nimmitabel 02 64
- Nirranda 03 55 · 45
- Nobby 07 46 · 45 · 75
- Nogoa 07 49 · 48
- Nomans Lake 08 98 · 68
- Noonamah 08 89 · 79
- Noosaville 07 54 · 53 · 52
- Normanton 07 47 · 44
- Norseman 08 90 · 60
- North Star 07 46 · 45 · 75
- Northam 08 96 · 66
- Northampton 08 99
- Northern Gully 08 99
- Nowa Nowa 03 51 · 41
- Nowendoc 02 67 · 57
- Nowra 02 44
- Nubeena 03 62 · 61
- Nullamanna 02 67 · 57
- Nullarbor 08 90 · 60
- Nullawil 03 54 · 44
- Numeralla 02 64
- Numurkah 03 58 · 48
- Nundle 02 67 · 57
- Nungarin 08 90 · 60
- Nunjikompita 08 86 · 76
- Nyabing 08 98 · 68
- Nyah 03 50 · 40
- Nyamup 08 97 · 67
- Nyngan 02 68 · 58

O · 24 areas

- Oakey 07 46 · 45 · 75
- Oakey Creek 02 67 · 57
- Oaklands 02 60 · 50
- Oatlands 03 62 · 61
- Oban 02 67 · 57
- Oberon 02 63 · 53
- Ogunbil 02 67 · 57
- Omanama 07 46 · 45 · 75
- Omeo 03 51 · 41
- Ongerup North 08 98 · 68
- Onslow 08 91 · 51
- Ooma 02 63 · 53
- Oombabeer 07 49 · 48
- Orange 02 63 · 53
- Orbost 03 51 · 41
- Ord 08 91 · 51
- Orford 03 62 · 61
- Orion 07 49 · 48
- Ormeau 07 55 · 56
- Orroroo 08 86 · 76
- Ournie 02 60 · 50
- Ouse 03 62 · 61
- Ouyen 03 50 · 40
- Ozenkadnook 03 55 · 45

P · 93 areas

- Pacific Palms 02 65 · 55 · 35
- Paddys River 02 48 · 38
- Padthaway 08 87 · 77
- Pakenham 03 59 · 49
- Palinyewah 03 50 · 40
- Pallamallawa 02 67 · 57
- Palm Island 07 47 · 44
- Pan Ban 03 50 · 40
- Panmure 03 55 · 45
- Pannawonica 08 91 · 51
- Pantapin 08 96 · 66
- Paraburdoo 08 91 · 51
- Parkes 02 68 · 58
- Parndana 08 85 · 75
- Paroo 07 46 · 45 · 75
- Parramatta 02 96 · 98 · 97 +7
- Paruna 08 85 · 75
- Paskeville 08 88 · 78
- Patchewollock 03 50 · 40
- Paynes Find 08 99 · 96 · 66
- Peak Hill 02 68 · 58
- Peake 08 85 · 75
- Peebinga 08 85 · 75
- Pegunny 07 49 · 48
- Pemberton 08 97 · 67
- Peninsula 07 40 · 42 · 70
- Penneshaw 08 85 · 75
- Penola 08 87 · 77
- Penong 08 86 · 76
- Penrith 02 47
- Penshurst 03 55 · 45
- Pentland 07 47 · 44
- Perenjori 08 99
- Perenjori East 08 99
- Perillup 08 98 · 68
- Perponda 08 85 · 75
- Peterborough 08 86 · 76
- Petermann 08 89 · 79
- Pialba 07 41 · 43
- Picola 03 58 · 48
- Picton 02 46
- Pikedale 07 46 · 45 · 75
- Pilliga 02 67 · 57
- Pimpara 08 80
- Pindar South 08 99
- Pine Creek 08 89 · 79
- Pine Point 08 88 · 78
- Pine Ridge 02 67 · 57
- Pingaring 08 98 · 68
- Pingelly 08 98 · 68
- Pingelly East 08 98 · 68
- Pingrup 08 98 · 68
- Pingrup East 08 98 · 68
- Pinjarra 08 95 · 55
- Pinkett 02 67 · 57
- Pinnaroo 08 85 · 75
- Pittsworth 07 46 · 45 · 75
- Plenty 08 89 · 79
- Plumthorpe 02 67 · 57
- Point Cook 03 93 · 92 · 83 +2
- Policemans Point 08 85 · 75
- Polkemmet 03 53 · 43
- Pomborneit 03 55 · 45
- Pomona 07 54 · 53 · 52
- Poochera 08 86 · 76
- Poolaijelo 03 55 · 45
- Pooncarie 03 50 · 40
- Poowong 03 56
- Porongurup 08 98 · 68
- Port Augusta 08 86 · 76
- Port Broughton 08 86 · 76
- Port Fairy 03 55 · 45
- Port Hedland 08 91 · 51
- Port Kenny 08 86 · 76
- Port Lincoln 08 86 · 76
- Port Macdonnell 08 87 · 77
- Port Macquarie 02 65 · 55 · 35
- Port Neill 08 86 · 76
- Port Pirie 08 86 · 76
- Port Victoria 08 88 · 78
- Port Wakefield 08 88 · 78
- Portland (NSW) 02 63 · 53
- Portland (Vic) 03 55 · 45
- Prairie 07 47 · 44
- Proserpine 07 49 · 48
- Proston 07 41 · 43
- Puckapunyal 03 57 · 47
- Pumphreys 08 98 · 68
- Purlewaugh 02 68 · 58
- Putty 02 65 · 55 · 35
- Pyalong 03 57 · 47
- Pyengana 03 63 · 67
- Pyramid Hill 03 54 · 44

Q · 10 areas

- Quairading 08 96 · 66
- Quambatook 03 54 · 44
- Quambone 02 68 · 58
- Quandialla 02 63 · 53
- Queenscliff 03 52 · 42
- Queenstown 03 64
- Quilpie 07 46 · 45 · 75
- Quindanning 08 98 · 68
- Quirindi 02 67 · 57
- Quorn 08 86 · 76

R · 71 areas

- Rainbow 03 53 · 43
- Rand 02 60 · 50
- Ranken River 08 89 · 79
- Rankins Springs 02 69 · 59
- Rannock 02 69 · 59
- Rappville 02 66 · 56
- Rathdowney 07 55 · 56
- Ravensbourne 07 46 · 45 · 75
- Ravenshoe 07 40 · 42 · 70
- Ravensthorpe 08 98 · 68
- Ravensthorpe West 08 98 · 68
- Ravenswood 07 47 · 44
- Ravensworth 02 65 · 55 · 35
- Rawdon Vale 02 65 · 55 · 35
- Raymond Terrace 02 49 · 40 · 41
- Raywood 03 54 · 44
- Red Hill 08 86 · 76
- Redcliffe 07 38 · 32 · 34 +4
- Redesdale 03 54 · 44
- Redhill 08 86 · 76
- Redridge 07 41 · 43
- Reedy Creek 08 87 · 77
- Regans Ford 08 96 · 66
- Reids Flat 02 63 · 53
- Reidsdale 02 48 · 38
- Rendelsham 08 87 · 77
- Renmark 08 85 · 75
- Rennie 02 60 · 50
- Richmond (Qld) 07 47 · 44
- Richmond (Tas) 03 62 · 61
- Ringarooma 03 63 · 67
- Ringwood 03 98 · 92 · 88 +1
- Riverton 08 88 · 85 · 75 +1
- Robe 08 87 · 77
- Robertson 02 48 · 38
- Robertstown 08 85 · 75
- Robinson Gorge 07 46 · 45 · 75
- Robinvale 03 50 · 40
- Rochester 03 54 · 44
- Rockhampton 07 49 · 48
- Rockingham 08 95 · 55
- Rockley 02 63 · 53
- Rocky Creek 02 67 · 57
- Rocky Glen 02 68 · 58
- Rocky Gully 08 98 · 68
- Rodinga 08 89 · 79
- Roebuck 08 91 · 51
- Rokewood 03 53 · 43
- Rolleston 07 49 · 48
- Rollingstone 07 47 · 44
- Roma 07 46 · 45 · 75
- Romsey 03 54 · 44
- Rookhurst 02 65 · 55 · 35
- Roper River 08 89 · 79
- Rosebery 03 64
- Rosebud 03 59 · 49
- Rosedale (Qld) 07 41 · 43
- Rosedale (Vic) 03 51 · 41
- Rosevale 07 54 · 53 · 52
- Rosewood 07 54 · 53 · 52
- Rossarden 03 63 · 67
- Rottnest 08 92 · 93 · 63 +3
- Rowena 02 67 · 57
- Roxby Downs 08 86 · 76
- Rudall 08 86 · 76
- Rufus River 03 50 · 40
- Rugby 02 48 · 38
- Running Stream 02 63 · 53
- Rushworth 03 58 · 48
- Russell Island 07 34 · 30 · 31 +1
- Rye Park 02 62 · 61 · 51

S · 92 areas

- Sale 03 51 · 41
- Salisbury 08 82 · 84 · 83 +5
- Salmon Gums 08 90 · 60
- Samford 07 32 · 38 · 34 +3
- San Remo 03 56
- Sanderston 08 85 · 75
- Sandfire 08 91 · 51
- Sandgate 07 32 · 38 · 36 +2
- Sandigo 02 69 · 59
- Sandleton 08 85 · 75
- Sandy Flat 02 67 · 57
- Sarina 07 49 · 48
- Savage River 03 64
- Scaddan West 08 90 · 60
- Scarsdale 03 53 · 43
- Scone 02 65 · 55 · 35
- Scotia 03 50 · 40
- Scottsdale 03 63 · 67
- Sea Lake 03 50 · 40
- Seaspray 03 51 · 41
- Sedan 08 85 · 75
- Serviceton 03 53 · 43
- Seymour 03 57 · 47
- Shackleton 08 90 · 60
- Shannons Flat 02 64
- Sheffield 03 64
- Shepparton 03 58 · 48
- Sheringa 08 86 · 76
- Short 08 87 · 77
- Silkwood 07 40 · 42 · 70
- Simpson 08 89 · 79
- Singleton 02 65 · 55 · 35
- Skipton 03 53 · 43
- Sleaford Mere 08 86 · 76
- Smithton 03 64
- Smithtown 02 65 · 55 · 35
- Snowtown 08 88 · 78
- Somerton 02 67 · 57
- Sorell 03 62 · 61
- South Bruny 03 62 · 61
- South Hummocks 08 88 · 78
- South Johnstone 07 40 · 42 · 70
- South Kumminin 08 90 · 60
- South Purrumbete 03 55 · 45
- South Quairading 08 96 · 66
- Southern Cross 08 90 · 60
- Southport 07 55 · 56
- Southwest 03 62 · 61
- Southwood 07 46 · 45 · 75
- Spalding 08 88 · 78
- Spearwood 08 94 · 92 · 64 +5
- Speddingup East 08 90 · 60
- Spier 07 49 · 48
- Spilsby 08 86 · 76
- Spring Plains 02 67 · 57
- Springdale 02 69 · 59
- Springsure 07 49 · 48
- St Albans 02 45
- St Arnaud 03 54 · 44
- St George 07 46 · 45 · 75
- St Helens 03 63 · 67
- St James 03 57 · 47
- St Lawrence 07 49 · 48
- St Marys 03 63 · 67
- Stanbridge 02 69 · 59
- Stanley 03 64
- Stanthorpe 07 46 · 45 · 75
- Stawell 03 53 · 43
- Stockinbingal 02 69 · 59
- Stoneleigh 03 53 · 43
- Strathalbyn 08 85 · 75
- Strathbogie 03 57 · 47
- Strathdownie 03 55 · 45
- Strathfieldsaye 03 54 · 44
- Strathgordon 03 62 · 61
- Streaky Bay 08 86 · 76
- Streatham 03 53 · 43
- Stroud 02 49 · 40 · 41
- Stuart Town 02 68 · 58
- Stuarts Point 02 65 · 55 · 35
- Studleigh 08 96 · 66
- Sunbury 03 97 · 92 · 99 +2
- Surat 07 46 · 45 · 75
- Sutherland 02 95 · 97 · 96 +5
- Swan Hill 03 50 · 40
- Swan Marsh 03 52 · 42
- Swan Reach 08 85 · 75
- Swanpool 03 57 · 47
- Swansea (NSW) 02 49 · 40 · 41
- Swansea (Tas) 03 62 · 61
- Swifts Creek 03 51 · 41
- Sydenham 03 93 · 92 · 94 +3

T · 141 areas

- Tabers 07 46 · 45 · 75
- Tablelands 08 89 · 79
- Tabulam 02 66 · 56
- Taggerty 03 57 · 47
- Tahara 03 55 · 45
- Tailem Bend 08 85 · 75
- Talbingo 02 69 · 59
- Talbot 03 54 · 44
- Talbot Brook 08 96 · 66
- Taldra 08 85 · 75
- Talgarno 02 60 · 50
- Tallangatta 02 60 · 50
- Tallangatta Valley 02 60 · 50
- Tallimba 02 69 · 59
- Talmalmo 02 60 · 50
- Talwood 07 46 · 45 · 75
- Tambar Springs 02 67 · 57
- Tambellup 08 98 · 68
- Tambo 07 46 · 45 · 75
- Tamborine Mountain 07 55 · 56
- Tammin 08 96 · 66
- Tamworth 02 67 · 57
- Tanami 08 89 · 79
- Tandora 07 41 · 43
- Tankerton 03 59 · 49
- Tansey 07 41 · 43
- Tantanoola 08 87 · 77
- Tanunda 08 85 · 75
- Taplan 08 85 · 75
- Tara 07 46 · 45 · 75
- Tarago 02 48 · 38
- Taralga 02 48 · 38
- Taratap 08 87 · 77
- Tarcoola 08 86 · 76
- Tarcutta 02 69 · 59
- Taree 02 65 · 55 · 35
- Targa 03 63 · 67
- Tarin Rock 08 98 · 68
- Taroom 07 46 · 45 · 75
- Tarpeena 08 87 · 77
- Tarraleah 03 62 · 61
- Tarwonga 08 98 · 68
- Tathra 02 64
- Tatong 03 57 · 47
- Tatura 03 58 · 48
- Taylors Arm 02 65 · 55 · 35
- Taylorville 08 85 · 75
- Tea Gardens 02 49 · 40 · 41
- Teelba 07 46 · 45 · 75
- Telegraph Point 02 65 · 55 · 35
- Telfer 08 91 · 51
- Telopea Downs 03 53 · 43
- Temora 02 69 · 59
- Tempy 03 50 · 40
- Tenindewa 08 99
- Tennant Creek 08 89 · 79
- Tennyson 03 54 · 44
- Tenterden (NSW) 02 67 · 57
- Tenterden (WA) 08 98 · 68
- Tenterfield 02 67 · 57
- Tepco 08 80
- Terang 03 55 · 45
- Teridgerie 02 68 · 58
- Terowie 08 86 · 76
- Terrey Hills 02 94 · 99 · 98 +3
- Texas 07 46 · 45 · 75
- Thallon 07 46 · 45 · 75
- Thargomindah 07 46 · 45 · 75
- The Caves 07 49 · 48
- The Darling 08 80
- The Gums 07 46 · 45 · 75
- The Monument 07 47 · 44
- The Mullion 02 62 · 61 · 51
- The Ranges 08 86 · 76
- The Rock 02 69 · 59
- Theodore 07 49 · 48
- Thistle 08 88 · 78
- Thomson 07 46 · 45 · 75
- Thoona 03 57 · 47
- Thora 02 66 · 56
- Thornlea 08 87 · 77
- Thornton 07 54 · 53 · 52
- Thredbo Village 02 64
- Three Springs 08 99
- Thursday Island 07 40 · 42 · 70
- Tiaro 07 41 · 43
- Tibooburra 08 80
- Tidal River 03 56
- Tieri 07 49 · 48
- Tilley Swamp 08 87 · 77
- Timboon 03 55 · 45
- Tingha 02 67 · 57
- Tintinara 08 87 · 77
- Tipton 07 46 · 45 · 75
- Tiwi 08 89 · 79
- Tocumwal 03 58 · 48
- Tom Price 08 91 · 51
- Tonebridge 08 97 · 67
- Tongala 03 58 · 48
- Toobeah 07 46 · 45 · 75
- Toodyay 08 95 · 55
- Toogoolawah 07 54 · 53 · 52
- Tooligie Hill 08 86 · 76
- Tooma 02 69 · 59
- Toora 03 56
- Tooraweenah 02 68 · 58
- Toorooka 02 65 · 55 · 35
- Toowoomba 07 46 · 45 · 75
- Torquay 03 52 · 42
- Torres 07 40 · 42 · 70
- Tottenham 02 68 · 58
- Townsville 07 47 · 44
- Trafalgar 03 56
- Trangie 02 68 · 58
- Traralgon 03 51 · 41
- Trayning 08 96 · 66
- Traynors Lagoon 03 54 · 44
- Trentham 03 54 · 44
- Trundle 02 68 · 58
- Truro 08 85 · 75
- Tuena 02 48 · 38
- Tullakool 03 54 · 44
- Tullamore 02 68 · 58
- Tullibigeal 02 69 · 59
- Tully 07 40 · 42 · 70
- Tumbarumba 02 69 · 59
- Tumby Bay 08 86 · 76
- Tumorrama 02 69 · 59
- Tumut 02 69 · 59
- Tungamah 03 57 · 47
- Tungamull 07 49 · 48
- Turkey Beach 07 49 · 48
- Turriff 03 50 · 40
- Tweed Heads 07 55 · 56
- Twelve Mile 02 63 · 53
- Two Wells 08 85 · 75
- Tyagong 02 63 · 53
- Tyalgum 02 66 · 56
- Tyrendarra 03 55 · 45
- Tyrie 02 68 · 58
- Tyringham 02 66 · 56

U · 18 areas

- Ubobo 07 49 · 48
- Ulong 02 66 · 56
- Ultima 03 50 · 40
- Ulverstone 03 64
- Undera 03 58 · 48
- Underbool 03 50 · 40
- Ungarie 02 69 · 59
- Ungarra 08 86 · 76
- Unicup 08 98 · 68
- Upper Gascoyne 08 99
- Upper Horton 02 67 · 57
- Upper Preston 08 97 · 67
- Upper Stone 07 47 · 44
- Upper Widgee 07 54 · 53 · 52
- Uralla 02 67 · 57
- Urana 02 69 · 59
- Urbenville 02 66 · 56
- Uriarra Forest 02 62 · 61 · 51

V · 6 areas

- Valley Downs 07 46 · 45 · 75
- Varley 08 98 · 68
- Victor Harbor 08 85 · 75
- Victoria River 08 89 · 79
- Victoria Valley 03 55 · 45
- Violet Town 03 57 · 47

W · 168 areas

- Wagga Wagga 02 69 · 59
- Wagin 08 98 · 68
- Wagoora 07 49 · 48
- Waikerie 08 85 · 75
- Waitchie 03 50 · 40
- Wakool 03 58 · 48
- Walcha 02 67 · 57
- Walcha Road 02 67 · 57
- Walgett 02 68 · 58
- Walkaway 08 99
- Walker 07 47 · 44
- Walker Flat 08 85 · 75
- Walkerston 07 49 · 48
- Walla Walla 02 60 · 50
- Wallacedale 03 55 · 45
- Wallanthery 02 69 · 59
- Wallendbeen 02 69 · 59
- Wallumbilla 07 46 · 45 · 75
- Walpole 08 98 · 68
- Walsh River 07 40 · 42 · 70
- Walwa 02 60 · 50
- Walyurin 08 98 · 68
- Wanbi 08 85 · 75
- Wandearah East 08 86 · 76
- Wandoan 07 46 · 45 · 75
- Wanganella 03 58 · 48
- Wangaratta 03 57 · 47
- Wanilla 08 86 · 76
- Wannamal 08 96 · 66
- Wanneroo 08 93 · 94 · 92 +4
- Wantabadgery 02 69 · 59
- Waratah 03 64
- Warburton 03 59 · 49
- Wards River 02 49 · 40 · 41
- Warialda 02 67 · 57
- Warooka 08 88 · 78
- Waroona 08 97 · 95 · 67
- Warra 07 46 · 45 · 75
- Warracknabeal 03 53 · 43
- Warradarge 08 99
- Warragul 03 56
- Warralakin 08 90 · 60
- Warralonga 02 69 · 59
- Warrawidgee 02 69 · 59
- Warrego 07 46 · 45 · 75
- Warren 02 68 · 58
- Warrington 02 68 · 58
- Warrnambool 03 55 · 45
- Warrumbungle 02 68 · 58
- Warwick 07 46 · 45 · 75
- Watchem 03 54 · 44
- Waterhouse 03 63 · 67
- Watheroo 08 96 · 66
- Wedderburn 03 54 · 44
- Wedge 08 88 · 78
- Wee Elwah 02 69 · 59
- Wee Waa 02 67 · 57
- Weelong 02 68 · 58
- Weemelah 02 67 · 57
- Weetaliba 02 68 · 58
- Weethalle 02 69 · 59
- Weipa 07 40 · 42 · 70
- Wellingrove 02 67 · 57
- Wellington 02 68 · 58
- Wemen 03 50 · 40
- Wenna 02 67 · 57
- Wentworth 03 50 · 40
- Werribee 03 97 · 92 · 99 +2
- Werrimull 03 50 · 40
- West River 08 98 · 68
- West Wyalong 02 69 · 59
- Westbury 03 63 · 67
- Western Flat 08 87 · 77
- Westgrove 07 46 · 45 · 75
- Westmar 07 46 · 45 · 75
- Westonia 08 90 · 60
- Westwood 07 49 · 48
- Whaleback 08 91 · 51
- Wharminda 08 86 · 76
- Whiporie 02 66 · 56
- White Cliffs 08 80
- Whitemark 03 63 · 67
- Whittlesea 03 97 · 92 · 87 +1
- Whorouly 03 57 · 47
- Whyalla 08 86 · 76
- Wialki North 08 90 · 60
- Wiangaree 02 66 · 56
- Wickepin 08 98 · 68
- Wickepin East 08 98 · 68
- Widden Valley 02 65 · 55 · 35
- Widgeland 02 68 · 58
- Wilcannia 08 80
- Wilga 08 97 · 67
- Wilgoyne 08 90 · 60
- Wilkur 03 53 · 43
- Willalooka 08 87 · 77
- Willandra Lakes 03 50 · 40
- Willaura 03 53 · 43
- Williams 08 98 · 68
- Willow Tree 02 67 · 57
- Willowie 08 86 · 76
- Willows 07 49 · 48
- Willunga 08 85 · 75
- Wilmington 08 86 · 76
- Wilpena 08 86 · 76
- Wiluna 08 99
- Winchelsea South 03 52 · 42
- Winchendon Vale 02 69 · 59
- Windera 07 41 · 43
- Windeyer 02 63 · 53
- Windsor (NSW) 02 45
- Windsor (SA) 08 85 · 75
- Wingeel 03 52 · 42
- Winnaleah 03 63 · 67
- Winton (Qld) 07 46 · 45 · 75
- Winton (Vic) 03 57 · 47
- Wirrega 08 87 · 77
- Wirrinya 02 68 · 58
- Wirrulla 08 86 · 76
- Wisemans Ferry 02 45
- Wittenoom 08 91 · 51
- Wollar 02 63 · 53
- Wollomombi 02 67 · 57
- Wollongong 02 42
- Wolvi 07 54 · 53 · 52
- Wombelano 03 55 · 45
- Wombeyan Caves 02 48 · 38
- Womboota 03 54 · 44
- Wonboyn Lake 02 64
- Wondai 07 41 · 43
- Wongan Hills 08 96 · 66
- Wonthaggi 03 56
- Woodanilling 08 98 · 68
- Woodbine 07 54 · 53 · 52
- Woodburn 02 66 · 56
- Woodbury 03 62 · 61
- Woodenbong 02 66 · 56
- Woodend 03 54 · 44
- Woodford 07 54 · 53
- Woodhouse 03 55 · 45
- Woodhouselee 02 48 · 38
- Woods Point 03 57 · 47
- Woodside (SA) 08 83 · 82 · 81 +5
- Woodside (Vic) 03 51 · 41
- Woodstock (NSW) 02 63 · 53
- Woodstock (Qld) 07 47 · 44
- Woogenilup 08 98 · 68
- Wooli 02 66 · 56
- Woolooga 07 54 · 53 · 52
- Woolsthorpe 03 55 · 45
- Woomelang 03 50 · 40
- Woomera 08 86 · 76
- Woorabinda 07 49 · 48
- Wootton 02 49 · 40 · 41
- Wowan 07 49 · 48
- Wrattonbully 08 87 · 77
- Wubin 08 96 · 66
- Wubin West 08 96 · 66
- Wudinna 08 86 · 76
- Wunkar 08 85 · 75
- Wyaga 07 46 · 45 · 75
- Wyalkatchem 08 96 · 66
- Wyanga 02 68 · 58
- Wycheproof 03 54 · 44
- Wynarka 08 85 · 75
- Wyndham 08 91 · 51
- Wynyard 03 64
- Wyong 02 43

Y · 49 areas

- Yaapeet 03 53 · 43
- Yabmana 08 86 · 76
- Yabulu 07 47 · 44
- Yackandandah 02 60 · 50
- Yakapari 07 49 · 48
- Yalca 03 58 · 48
- Yalgoo 08 99
- Yallalong 08 99
- Yambacoona 03 64
- Yanchep 08 95 · 55
- Yandanooka 08 99
- Yandaran 07 41 · 43
- Yankalilla 08 85 · 75
- Yarck 03 57 · 47
- Yaringa 08 99
- Yarrabandai 02 68 · 58
- Yarragrin 02 68 · 58
- Yarram 03 51 · 41
- Yarraman 07 41 · 43
- Yarrawonga 03 57 · 47
- Yarrie Lake 02 67 · 57
- Yarrowitch 02 67 · 57
- Yass 02 62 · 61 · 51
- Yaven Creek 02 69 · 59
- Yea 03 57 · 47
- Yealering 08 98 · 68
- Yeelanna 08 86 · 76
- Yelarbon 07 46 · 45 · 75
- Yelbeni 08 96 · 66
- Yenda 02 69 · 59
- Yeoval 02 68 · 58
- Yeppoon 07 49 · 48
- Yerecoin 08 96 · 66
- Yerrinbool 02 48 · 38
- Yetholme 02 63 · 53
- Yetman 07 46 · 45 · 75
- Yilgarn South 08 90 · 60
- Yinnar 03 51 · 41
- Yolla 03 64
- York 08 96 · 66
- Yorketown 08 88 · 78
- Yorkrakine 08 96 · 66
- Young 02 63 · 53
- Yulara 08 89 · 79
- Yuleba 07 46 · 45 · 75
- Yumali 08 85 · 75
- Yuna 08 99
- Yuna East 08 99
- Yunta 08 86 · 76

Z · 1 area

- Zamia Creek 07 49 · 48

Type a town or a prefix (like 02 67), or pick a letter.

Prefixes are the number ranges allocated to each area in ACMA’s Register of Numbers (December 2026), oldest first. New numbers usually come from a newer range, so the digits you are offered may differ.

## Porting an Existing Number

Source: https://www.click2call.com.au/help/how-to-port-number

These are the steps inside the Click2Call portal for moving your existing number, whether a [local number](https://www.click2call.com.au/business-phone-numbers/#local), an 04 mobile, or a 1300 or 1800 number, from your current provider. Your number stays the same; only the carrier changes. Still deciding? The [number porting guide](https://www.click2call.com.au/number-porting/) covers costs and timings by number type, eligibility and what happens at cutover.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Lodging a Port in the Portal

**Have these ready before you start:**

- **A recent bill** from your current provider that shows every number you're moving. Our team asks for a copy after you submit; the carrier needs it as proof the number is yours.

- **The account details exactly as the bill shows them:** the carrier's account number, the account-holder name and the service address (step 2 below).

- **Enough credit for the fee:** $100 + GST ($110 including GST) per number, any type, taken from your balance when the port completes. See [costs and timings by number type](https://www.click2call.com.au/number-porting/#costs).

- **A mobile number?** Eligibility depends on your current carrier, so ask support to confirm before you submit.

- **Your old service still running.** Don't cancel it until we confirm the port is complete. Cancelling first can permanently lose the number.

1

#### Navigate to the Number Porting Form

Log in to the portal, go to the **Voice** tab, and select **Numbers** from the left-hand menu. On the 'Add a new Number' page, click the **Port an existing number** button.

Before you open the form, have a recent bill from your current provider beside you. Copy every detail straight from it rather than from memory. If you are moving a Microsoft Teams number, mark the port request as a Teams line when prompted (see [Setting up Microsoft Teams calling](https://www.click2call.com.au/help/how-to-set-up-microsoft-teams)).

2

#### Submit Your Port Request Details

For an Australian number, tick This request is for International / Non New Zealand numbers and leave the Current Provider menu as it is. Then fill in your account details with your current provider and the port date you want. The details must exactly match the phone bill from your current provider.

Three details need the most care. The account number is the most common reason a port is rejected:

- **Account number.** It must be the account number your current carrier holds for the number. If you buy your phone service through an IT company or reseller, the number on your bill may be theirs, not the carrier's. Ask them for the carrier account number first.

- **Account-holder name.** For a business this is usually the registered entity name (for example "Smith Electrical Pty Ltd"), not the trading name on your van. For a mobile in a personal name, use that personal name.

- **Service address.** Use the service address exactly as it appears on the bill.

3

#### Add the Numbers to Port

At the bottom of the form, enter the phone number(s) you wish to port. You can add multiple numbers one by one, enter a list of numbers, or upload a CSV file for bulk porting. Once you have added your numbers, click **Continue** to submit the request. Our team will then contact you to obtain a copy of your phone bill. The bill must show the number being moved. If it doesn't, the carrier can refuse the request.

Numbers that belong together, such as a block of numbers on one account, can go on one request so they move as a group. If you are moving 100 or more numbers, email support before you lodge: the order is worth planning.

**What happens after you submit?**

- You will receive email notifications to keep you updated throughout the porting process.

- On the day of the port, your number will be **pre-provisioned** on your account. This gives you time to set up your call flow in advance, so the moment the number is ported it starts working on your call flow.

- Your number keeps ringing on your old service for the whole porting window. Nothing changes for your callers until cutover.

- If the carrier rejects the request, we email you. Reply with the corrected details or a bill that shows the number, and the port can go back in.

- Once the number has arrived, ring it from a mobile to check it reaches your call flow, then cancel the old service. You can then remove the temporary number.

### Build Your System on a Temporary Number First

The smoothest ports follow the same order. Sign up, [add a temporary Click2Call number](https://www.click2call.com.au/help/how-to-add-phone-number), and set up everything against it: your [call flow or IVR menu](https://www.click2call.com.au/help/how-to-set-up-call-flow), ring groups, users, voicemail, business hours and AI receptionist. Ring the temporary number from your mobile and check each path works, including after hours.

Only lodge the port once the flow behaves the way you want. Because the number is pre-provisioned on your account before cutover, you can point it at the same call flow in advance. On completion day calls start arriving on a system that is already tested. You can then remove the temporary number.

### If Your Port Is Rejected

A rejected port waits until the corrected details arrive, so reply to our email promptly. Most rejections come down to the account number (use the carrier's, not a reseller's), a trading name in place of the registered name, or a bill that doesn't show the number. The [number porting guide](https://www.click2call.com.au/number-porting/#what-slows-a-port) lists what slows a port down, from the ports we've handled.

### Porting a Mobile Number

A ported mobile number no longer lives on a SIM. It rings in the Click2Call app over data or Wi-Fi instead, and texts to it arrive in the portal and by email rather than in your phone's messaging app. Before the port completes:

- Get a new SIM for personal calls.

- Move bank alerts, myGov, WhatsApp and any two-factor login codes tied to the old number across to the new personal number.

- Install the Click2Call app on your phone so the number rings there from cutover.

The [electrician example setup](https://www.click2call.com.au/case-studies/tradie-port-personal-mobile-number/) walks through a mobile port from start to finish, with costs.

### What It Costs After the Port

The $100 + GST ($110 including GST) port fee is one-off. After that, a ported number runs on its own plan like any other number: $10 + GST a month as a Business Number, or $25 + GST a month as a Business Line with 300 outbound minutes. For example, a three-person office keeping its existing number pays $85 a month ($75 for three Business Lines plus $10 for the ported number), plus the $100 + GST port fee once. See [plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels) for how numbers and lines fit together, or the [number porting guide](https://www.click2call.com.au/number-porting/#costs) for costs and timings by number type.

# Extensions & Users

## Extension Numbers, Calling Groups and Remote Extension Options (*44)

Source: https://www.click2call.com.au/help/extension-numbers-and-groups

Every line on your account can have a short extension number and a name. Staff dial the extension instead of the full number, callers can enter it at your auto attendant, and the name shows on the other person's phone. Calling groups decide which lines can reach each other, and Remote Extension Options (*44) let one extension change another number's settings or call as it.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Setting extension numbers and names

- Go to **Voice → Line Manager**.
- In each row, set the **extension number** (2 to 5 digits) and the **name**.
- Save at the bottom of the page.
- Restart any desk phones so they show the new names.

If you use an auto attendant, plan your numbers so they're easy to say in the greeting, for example 11 to 19 for sales.

### Calling groups

Each line has a **calling group**. Parking, call pickup, intercom and extension dialling only work between lines in the same calling group. Most small businesses keep everyone in one group. Use separate groups to keep teams or sites apart.

For example, a business with a Brisbane office and a Gold Coast shop might put each site in its own group, so a call parked in the shop can only be picked up in the shop. If staff in different groups still need to dial each other’s extensions, turn on **Global Extension Dialing** in the line profile. See [line profiles](https://www.click2call.com.au/help/line-profiles-and-time-zone).

### Billing groups

The **billing group** sorts call costs by team or site in your reports. It doesn't change how calls work. It is also a filter in the call reports, so you can see one team's calls and costs on their own.

### Intercom

To let colleagues call a phone and have it answer on speaker, open that line's **Incoming Calls → Caller ID, Call Waiting & Intercom** and tick **Enable Intercom Feature on this line**. Others in the group then dial `*85` plus the extension.

### Remote extension options (*44): change another extension’s settings or call as it

Remote Extension Options let someone on one extension change another number’s settings with star codes, or make a call that shows the other number. A common use is switching the main office number’s settings from any desk, without logging in to the portal.

#### Allow it on the number

Turn this on for the line that will be changed or called from, not the phone doing the dialling.

- Go to **Voice → Line Manager** and click the number or extension. From the **Other Settings** menu, choose **Remote Extension Options**.
- Tick **Allow other extensions within the account and group to program settings against this line** to let them change its settings.
- Tick **Allow other extensions within the account and group to make outgoing calls from this number** to let them call as it.
- Tick **Global extension** if extensions in other groups of the account should reach it too.
- Save.

#### Use it

| Dial | Does |
| *44*XX*YY | Runs star code YY on number or extension XX. For example *44*23*78 turns on Do Not Disturb on extension 23, and *44*23*79 turns it off again. |
| *44*XX | Makes a call from XX: you are asked for the number to dial, and the call shows XX’s caller ID. |
| *44*XX*YY#… | Up to 5 star codes in one go, separated by #. Handy on a phone key. |

Here is how a typical office might use it. The receptionist is on extension 11 and the main number is extension 10. At lunch she dials `*44*10*78` to put the main line on Do Not Disturb, and `*44*10*79` when she is back. A manager who is out of the office can dial `*44*10` from their own extension so a call to a customer shows the main business number rather than their own line.

Any star code that works on a phone can be run this way. The full list is on [star codes](https://www.click2call.com.au/help/star-codes). To make it one press, put the code on a phone key. See [programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).

### If something isn’t working

- **An extension won’t connect.** Both lines must be in the same calling group, or Global Extension Dialing must be on in the line profile.
- **New names don’t show on desk phones.** Restart the phone so it picks up the change.
- **`*44` is refused.** Check the right boxes are ticked under Remote Extension Options on the target line, and that both lines are in the same group or Global extension is ticked.
- **A call made with `*44*`XX shows the wrong number.** The call uses XX’s own caller ID. See [setting outbound caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id) to change it.

## Adding a New Extension

Source: https://www.click2call.com.au/help/how-to-add-extension

Extensions are the internal numbers used within your phone system. Each user or device typically has its own extension. This guide walks you through adding a new extension in the Click2Call portal, using a real example with step-by-step screenshots.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

**Cost:** an extension has no monthly cost. Its calls out are charged per minute (10c a minute to landlines, 20c to mobiles, ex GST) and don't use a Business Line's 300 included minutes, even when they show your main number as the caller ID. If someone's calls should use those minutes, sign their app or Web Phone in to the Business Line instead. See [why included minutes are not being used](https://www.click2call.com.au/help/why-included-minutes-are-not-being-used).

### Adding an Extension, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your account credentials. Once logged in, you will land on the **Account Summary** page.

The Voice Numbers page after logging in

2

#### Go to Voice → Numbers

Click **Voice** in the top navigation bar. You will see the **Phone Numbers** and **User Extensions** table, along with three action buttons at the top: **Add Phone Number**, **Add Extension**, and **Add Channels**.

The Voice Numbers page showing the Add Extension button

3

#### Click “Add Extension”

Click the **Add Extension** button. The portal will navigate to the **User Details** page, where you can see all existing extensions and a **New User** entry ready to be configured.

User Details page — click “New User” to open the form

4

#### Click “New User” to open the form

Click **New User** at the top of the list. The **Add a new User** form will appear with all the fields required to set up the extension. The extension number is automatically pre-filled with the next available number (e.g. **102**).

The Add a new User form — extension number is pre-filled automatically

5

#### Fill in the user details

Complete the form fields for the new extension. The key fields are:

| Field | Description | Example |

| User Name * | Full name of the person using this extension | Sarah Mitchell |

| Extension Number * | Internal extension number (auto-filled) | 102 |

| Number Assignment | Choose Extension Only or assign a Business Number | Extension Only |

| Display Name | Name shown on outbound caller ID | Sarah Mitchell |

| Email Address | Used for voicemail-to-email delivery | sarah@yourbusiness.com.au |

| PIN Number | 4-digit PIN for voicemail access | 1234 |

| User Role | Optional label for the user’s role | Sales Manager |

| Password * | SIP/portal password — click “Generate” for a secure one | Auto-generated |

Example: form filled in for Sarah Mitchell, Ext. 102, Sales Manager

6

#### Generate a password and click “Add New User”

Click **Generate a random password** to create a secure SIP password automatically — the Password and Confirm Password fields will be filled in. Then click the **Add New User** button to save the extension.

**Important:** Make a note of the generated password before saving — you will need it to register a desk phone or softphone app to this extension. The password is not shown again after the form is submitted.

Password generated — click “Add New User” to create the extension

7

#### Extension created — next steps

Once saved, the new extension will appear in the **User Extensions** list on the Voice Numbers page. The extension is now active and ready to be assigned to a device. Your next steps are:

- Register a desk phone using the extension number and SIP password

- Or sign in to the [Web Phone](https://www.click2call.com.au/help/web-phone) in a computer browser with the extension’s username and password, or install a softphone app (e.g. [Zoiper](https://www.click2call.com.au/help/zoiper-setup) or [Bria Teams](https://www.click2call.com.au/help/bria-teams-setup)) and log in with the SIP credentials

- Add the extension to a ring group or call flow to receive inbound calls

## Adding a New User

Source: https://www.click2call.com.au/help/how-to-add-user

This guide explains how to create a new user in the Click2Call portal, configure their access level, and send them their login details. Each user gets their own secure login to the portal, allowing them to manage their own extension, view call recordings, and access features based on the permissions you assign.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

**A portal user doesn't decide which line a phone uses.** Assigning a user to a line in Line Manager does not change which line their app or Web Phone is signed in to. The app's SIP login decides that. For example, if a salesperson's app is signed in to extension 11, their calls are charged per minute even when you assign them as the user on (07) 5550 1234. To move their calls onto that Business Line and its 300 included minutes, sign their app in to (07) 5550 1234 with its QR code or SIP details from **Voice → Line Manager**. You don't need to delete the extension, and their portal login is unchanged. See [your three logins](https://www.click2call.com.au/help/plans-numbers-and-channels#three-logins).

### Adding a User, Step by Step

1

#### Navigate to Logins

Log in to the Click2Call portal, click the **Account** tab in the top navigation bar, and then select **Logins** from the left-hand navigation menu. This section lists all existing users on your account.

2

#### Add a New User

Click the **Add New User** button to open the user creation form. The user's email address will serve as their username for logging in to the portal.

Key fields to complete:

- **First Name & Last Name:** The user's full name as it will appear in the portal and on call records.

- **Email Address:** This becomes the user's login username. A welcome email with login instructions is sent to this address.

- **Access Level:** Controls what the user can see and do. Administrator provides full account access including billing and configuration. User restricts access to their own extension and call history only.

- **User Restrictions:** Tick this box to prevent the user from deleting call recordings — useful for compliance and quality assurance purposes.

- **Two-Factor Authentication (2FA):** When enabled, the user must verify each login via a one-time code sent to their email address, adding an extra layer of security.

Once all fields are completed, click the **Add New User** button to save. The new user will appear in the Logins list immediately.

3

#### User Receives Welcome Email

After the user is created, the system automatically sends a welcome email to the address you provided. This email contains a link for the user to set their own password and access the portal for the first time. If the user does not receive the email, ask them to check their spam or junk folder, or use the **Resend Welcome Email** option from the Logins list.

4

#### Assign an Extension (Optional)

Once the user login is created, you can link it to an extension. Navigate to **Extensions & Users** in the portal, select the relevant extension, and assign the new user's login from the dropdown. This lets the user see and manage that extension in the portal. It doesn’t sign in any phone: the app, Web Phone or desk phone uses the line’s own SIP login from Line Manager. See the [Adding a New Extension](https://www.click2call.com.au/help/how-to-add-extension) guide for full details.

### Frequently Asked Questions

How many users can I add to my account?

There is no limit on the number of user logins you can create. You can add as many users as your team requires at no additional cost.

What is the difference between an Administrator and a User?

An **Administrator** has full access to all account settings, including billing, call flows, phone numbers, and all other users' call recordings. A **User** can only access their own extension, their own call history, and any features you have not restricted.

The new user did not receive their welcome email — what should I do?

First, ask the user to check their spam or junk folder. If it is not there, go to **Account > Logins**, find the user, and use the **Resend Welcome Email** option. If the issue persists, verify the email address is correct and contact our support team.

Can I change a user's access level after they have been created?

Yes. Go to **Account > Logins**, click the edit icon next to the user, and update their Access Level. Changes take effect immediately on their next login.

How do I delete a user?

Go to **Account > Logins** and click the delete icon next to the user you wish to remove. Deleting a user does not affect their associated extension or any call recordings — it only removes their portal login access.

## Setting Outbound Caller ID

Source: https://www.click2call.com.au/help/how-to-set-outbound-caller-id

By default, when you make an outbound call from an extension, your main account number is presented to the person you are calling. The **Caller ID and Privacy** settings let you change this on a per-extension basis — presenting a different number from your account, a verified external number, or hiding your number entirely for private calls.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### How to Set Outbound Caller ID, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your account credentials.

2

#### Open the extension’s Call Flow

Click **Voice** in the top navigation bar, then click on the extension you want to configure. This opens the **Call Flow** page for that extension, which shows the incoming and outgoing call routing diagram.

3

#### Select “Caller ID and Privacy” from the Outgoing Calls menu

On the Call Flow page, click the teal **Incoming Calls** dropdown button. A menu will appear showing both Incoming and Outgoing call options. Under **Outgoing Calls**, select **Caller ID and Privacy**.

The Call Flow dropdown — select Caller ID and Privacy under Outgoing Calls

4

#### Choose your Caller ID type

The **Caller ID and Privacy** page will open. The first setting is a dropdown labelled **Select the type of Caller ID you wish to present on outbound calls**. The available options are:

| Option | What it does |

| Default | Presents the main account number (the default behaviour) |

| Present another phone number from my account | Choose a specific number from your account to display on outbound calls |

| Present a verified off-net number | Present an external number (e.g. a mobile) that has been verified as belonging to you |

| Random from a calling group | Rotate through multiple numbers from a defined calling group on each outbound call |

If you select **Present another phone number from my account**, a second dropdown will appear labelled **On-net Phone number selection**. Choose the number you want to present from the list of numbers on your account.

The Caller ID and Privacy settings page

5

#### Configure additional options

Below the Caller ID type dropdown, there are several additional options you can enable. Each is controlled by a checkbox:

Force Caller ID to be sent on all calls (including diverted calls)

When a call is diverted or forwarded to an external number such as a mobile, the caller ID can sometimes change. Ticking this option ensures your chosen caller ID is always presented, even when calls are diverted.

Enable persistent Call Privacy by hiding your Caller ID when making Outbound calls

Tick this to permanently suppress your number on all outbound calls from this extension. The person you call will see “Private Number” or “No Caller ID” on their screen.

Block Caller ID on an individual call by dialling *67 before the number

Enables the ***67** star code. Dial *67 followed by the number to hide your caller ID for that single call only, without changing the persistent setting. You can optionally require a confirmation prompt before the call connects.

Allow Caller ID on an individual call by dialling *65 before the number

Enables the ***65** star code. Useful when persistent privacy is enabled but you want to reveal your number for one specific call. Dial *65 followed by the number to show your caller ID for that call only.

**Microsoft Teams Users:** If this extension is assigned to a Microsoft Teams user, enter their Teams user details in the field at the bottom of the page. This is only required for Teams-enabled lines.

6

#### Verify an external number (optional)

If you want to present a mobile number or a number from another provider as your outbound caller ID, you first need to verify that the number belongs to you. Click the blue **“Click here if you wish to verify a new external Caller ID for your account”** button at the bottom of the page. The portal will guide you through the verification process, which typically involves receiving a call or SMS to confirm ownership.

Once verified, the number will appear in the **Verified Off-net number selection** dropdown and can be selected as your outbound caller ID.

7

#### Save your settings

Once you have configured your preferred options, click the **refresh / save** icon at the top right of the Caller ID and Privacy page to save your changes. The settings take effect immediately on the next outbound call made from this extension.

**Note:** You can only present numbers that belong to your Click2Call account, or external numbers that have been verified. You cannot present an arbitrary number that is not associated with your account.

### Frequently Asked Questions

What is outbound caller ID?

Outbound caller ID is the phone number that appears on the screen of the person you are calling. By default, Click2Call presents your account’s main number. You can change this per extension to show a different number from your account, or hide your number entirely.

Can I present a different number on outbound calls?

Yes. Select **Present another phone number from my account** and choose the number from the On-net Phone number selection dropdown. You can only present numbers that belong to your Click2Call account.

Can I make my number private or anonymous?

Yes. Tick **Enable persistent Call Privacy by hiding your Caller ID when making Outbound calls**. This suppresses your number on all outbound calls from that extension. You can also use ***67** before a number to hide your caller ID on a single call without changing the persistent setting.

What does “Force Caller ID on diverted calls” mean?

When a call is diverted or forwarded to an external number (such as a mobile), the caller ID can sometimes change. Ticking this option forces your chosen caller ID to be presented even on diverted calls, ensuring the caller always sees your business number.

What are the *67 and *65 star codes?

Dialling ***67** before a number hides your caller ID for that single call. Dialling ***65** before a number shows your caller ID for that single call — useful if persistent privacy is enabled but you want to reveal your number for one specific call. Both star codes must be enabled in the settings before they can be used.

What is a Verified Off-net number?

A Verified Off-net number is an external number — such as a mobile or a number from another provider — that has been verified as belonging to you. Once verified, you can present it as your outbound caller ID. Click the blue verification button at the bottom of the Caller ID and Privacy page to begin the verification process.

Can I set a different caller ID for each extension?

Yes. Each extension has its own independent Caller ID and Privacy settings. For example, your sales team could present the main business number while your support team presents a dedicated support line. Navigate to each extension’s Call Flow separately to configure them individually.

Does this setting affect incoming calls?

No. The Caller ID and Privacy settings only affect outbound calls made from this extension. Incoming call routing is configured separately in the **Incoming Calls** section of the Call Flow.

### Can a 1300 number be my caller ID?

Yes, but we do not recommend it. Some carriers do not support [1300 numbers](https://www.click2call.com.au/1300-numbers/) as caller ID and show the call as a **private number**, which many people will not answer. Show a local or mobile-style number for outgoing calls instead.

## Setting Up Global Contacts and Speed Dials

Source: https://www.click2call.com.au/help/how-to-set-up-speed-dials

The **Global Contacts** feature allows you to save names and numbers to your Click2Call account. Once saved, these contact names will automatically display on your phone screen when they call you. You can also assign a speed dial code to each contact, allowing you to call them quickly by dialling ** followed by their speed dial number from any phone on your account.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Setting Up Speed Dials, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your account credentials.

2

#### Navigate to Global Contacts

Click **Voice** in the top navigation bar, then select **External Contacts** from the left-hand menu. This will open the **Global Contacts and Speed Dials** page.

The Global Contacts and Speed Dials page

3

#### Add a contact manually

To add a single contact, use the form at the bottom of the contacts list. Enter the **Contact Name**, their **Contact Phone Number**, and an optional **Speed Dial** code (e.g., 123). Click the green **Add** button to save the contact.

**Tip:** Once a contact is saved, their name will automatically appear on your phone screen when they call you. To call them using their speed dial code, dial ****** followed by the code (e.g., **123).

4

#### Import contacts via CSV (optional)

If you have a large list of contacts, you can import them all at once using a CSV file. Scroll down to the **CSV Import** section.

The CSV Import section

Your CSV file must have exactly 3 columns with no header row: **Name**, **Number**, and **Speed Dial** (optional). You can import up to 1,000 entries per file. Click **Choose file** to select your CSV, then click the blue **Upload File** button.

5

#### Manage your contacts

You can search for existing contacts using the search bar above the contacts list. If you need to clear your entire contact list, scroll to the bottom of the page and click the red **Delete All Contacts** button. This action cannot be undone.

### Frequently Asked Questions

What is a Global Contact?

A Global Contact is a saved name and phone number that applies to your entire Click2Call account. When a saved contact calls any number on your account, their name will be displayed on the phone screen instead of just their phone number.

How do I use a speed dial code?

To call a contact using their speed dial code, pick up any phone on your account and dial ****** followed by the speed dial number you assigned to them. For example, if you assigned the speed dial code 123 to a contact, you would dial **123 to call them.

What format should my CSV file be in?

Your CSV file must have exactly 3 columns with no header row. The columns must be in this order: **Name**, **Number**, and **Speed Dial**. The Speed Dial column is optional, but the column itself must exist in the file. You can import up to 1,000 entries per file.

Can I delete all my contacts at once?

Yes. Scroll to the bottom of the Global Contacts and Speed Dials page and click the red **Delete All Contacts** button. Please note that this action is permanent and cannot be undone.

### One-digit speed dials on a number

Separately from the account-wide speed dial codes above, each number can have eight one-digit speed dials, for the digits 2 to 9.

- Go to **Voice → Line Manager**, click the number, and from **Outgoing Calls** choose **Speed Dial**.
- Enter a phone number against any of the digits 2 to 9, and save.

You can also program one from the phone: dial `*74` followed by the digit (2 to 9). See [Star Codes](https://www.click2call.com.au/help/star-codes).

## Line Profiles: Time Zone, Connection Type and Line-Wide Settings

Source: https://www.click2call.com.au/help/line-profiles-and-time-zone

A profile is a set of settings shared by lines: how a phone connects, its time zone, caller ID and which calls are blocked. Every line uses the **Default** profile unless you give it another.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Check your time zone

New accounts start on Australia, Brisbane time. That is right for Queensland. Brisbane has no daylight saving, so if you are in New South Wales, Victoria, the ACT, Tasmania, South Australia, the Northern Territory or Western Australia, change it to your own city.

Go to **Voice → Profiles**, choose your city under **Time Zone**, such as Australia, Sydney, Australia, Adelaide or Australia, Perth, and click **Save**.

Every time schedule (work hours, after hours, holidays) runs on this time zone, and public holidays are left out of work hours automatically only for a New Zealand time zone. If it is wrong, calls are routed as if you open and close at the wrong time.

**An example.** A Melbourne café sets its work hours to 08:00–17:00 and leaves the profile on Brisbane time. From October to April, Victoria is on daylight saving and Brisbane isn’t, so Victoria is an hour ahead. Work hours then run from 9 am to 6 pm Melbourne time, so calls between 8 and 9 am go to after hours. Setting the time zone to Australia, Melbourne fixes it, and the change follows daylight saving on its own each year.

The same time zone drives after-hours routing and call queue schedules, so check it before you build any schedule. Australian public holidays are not added automatically, whatever the time zone. Add them yourself on the Time Schedules page: see [configuring business hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

If you have staff in two states, for example a Sydney office and a Perth office, put each office’s lines on their own profile with its own time zone. Each line’s schedules then follow the profile it is on.

### What a profile controls

| Setting | What it does |
| Connection Type | How the line connects: an app or desk phone (SIP Registration), a PBX (SIP Trunk or SIP Peering), Microsoft Teams, or an AI voice platform. |
| Profile Caller ID | The number shown when lines on this profile call out. |
| BLF/Presence | Lets phone keys show whether a colleague is on a call. |
| Recording Enabled | Allows call recording on these lines. |
| Global Extension Dialing | Lets extensions in different groups of the account call each other. |
| Voicemail, Music On Hold, Inband Transfers, Video, Parking | Turn each feature on or off for every line on the profile. |
| Reject Private Callers | Refuses calls with a hidden number. |
| Overseas Calls Blocked / Block Expensive Calls | Stops international or premium calls. |
| Name Lookups for Incoming Calls | Looks up the caller’s name. |
| Disable Transcriptions / Sentiment Analysis | Turns off AI analysis for these lines. |
| Phone Reboots | Restarts provisioned phones daily, weekly or monthly at 2 am. |
| Limit Channels | Limits a line to 1 or 2 calls at once. |
| Number Format | How numbers are sent to a PBX: domestic, E.164 or +E.164. |
| Call Barring | Blocks call types for every line on the profile. See Call Barring. |

### More than one profile

Click **Create New Profile** to make another, for example one for desk phones and one for a PBX trunk. Then choose the profile for each line in **Voice → Line Manager**. New lines use the Default profile.

Think before you change the **Connection Type** on the Default profile. Every number on it changes at once. If you switch Default to a SIP trunk, for example, every number routes to your PBX, including any that ring the Click2Call apps today. If only some numbers should go to the PBX, Microsoft Teams or an AI voice agent, create a new profile for them and move just those lines across. See [connecting a PBX by SIP trunk](https://www.click2call.com.au/help/sip-trunk-pbx-setup) and [connecting an AI voice agent](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent) for those connection types.

Common reasons to have more than one profile:

- **Staff in different time zones.** One profile per office, each with its own time zone.
- **A mix of connections.** Apps and desk phones on one profile, and a PBX, Teams or AI agent on another.
- **Different call blocking.** For example, a profile with **Overseas Calls Blocked** for front-desk phones, and another without it for the manager who calls suppliers overseas.
- **Recording only for some lines.** Tick **Recording Enabled** on the profile used by the sales team and leave it off on the others.

### Security settings on a profile

If your phones always connect from the same fixed IP address, add it to the **Access Control List** in the profile, one address or subnet per line. Connections from anywhere else are then refused, which stops someone who learns a line password from using it elsewhere. Don’t do this for staff who use the app on a mobile or from home, because their address changes. Blocking overseas and expensive calls on the profile also limits the damage if a line is ever misused. See [toll fraud protection](https://www.click2call.com.au/help/toll-fraud-protection) for more.

**Good to know:** Settings on a single number’s call flow, such as its own call barring or recording, apply to that number on top of its profile.

# Phones & Devices

## Call Quality: Codecs, Your Connection and Starlink

Source: https://www.click2call.com.au/help/call-quality-and-starlink

Most call quality problems come from the internet connection, not the phone service. This guide covers the settings that affect quality, what your connection needs, and using Click2Call over Starlink.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What your connection needs

Each call uses about 100 kbps each way. More important than speed is a steady connection: low delay, no dropouts and no other traffic swamping the line. If calls break up when someone uploads large files or joins a video meeting, your router may need quality-of-service (QoS) settings that put voice first.

Worked example: an office with 8 staff, where up to 5 people are on the phone at once, needs about 500 kbps each way for calls. Almost any NBN plan has that to spare. The problems start when the same connection is full, for example a cloud backup running during the day, or several video meetings at once. Upload is usually the tight side, because NBN plans have far less upload than download.

Three things cause most poor calls:

- **Lost audio (packet loss).** Bits of the call never arrive, so words drop out or sound robotic.
- **Uneven delivery (jitter).** Audio arrives in bursts, which sounds choppy.
- **Delay (latency).** You talk over each other. Below about a quarter of a second, most people don't notice.

### Getting the most from your network

- **Plug desk phones in with a cable.** Wired is steadier than Wi-Fi. If you use Wi-Fi, stay close to the access point and avoid crowded 2.4 GHz networks.
- **Turn on QoS if your router has it.** Give priority to your phones, or to traffic to `sip.click2call.com.au`. Where the router offers it, set the limit a little below your real upload speed so the router, not the NBN, decides what waits.
- **Schedule big uploads after hours.** Cloud backups and large file syncs are the usual cause of daytime breakup.
- **Use a headset on computers.** Laptop microphones pick up fans and keyboard noise, which the other person hears as poor quality.
- **On a mobile,** if Wi-Fi is weak, switch it off and use 4G or 5G instead.

### Codecs

A codec is how your phone compresses the voice. Click2Call supports:

| Codec | Quality |
| G.722 | Best (HD voice) |
| G.711 A-law and µ-law | Excellent |
| G.729 | Good, uses less bandwidth |

Use a packet time (ptime) of 20 ms. 10 ms isn't supported. Phones set up through the portal already use the right settings.

To change this, open the number and choose **Other Settings → Voice Quality & Codecs**. Under **Select your voice quality preferences**, you can prefer excellent quality (more bandwidth) or good quality (less bandwidth). On a slow or busy connection, choose **Prefer good quality calls with low bandwidth requirements**. The codec tick boxes below are for advanced users, and most people should leave them alone. Restart your phone after changing anything here.

A lower-bandwidth codec helps when the connection is slow. It won't fix a connection that drops audio. Fix the connection first.

### Using Click2Call over Starlink

Click2Call works over Starlink like any other internet connection. Starlink has a little more delay than fibre, but calls are normally clear. It's a common choice for farms, remote sites and regional businesses beyond the reach of fixed NBN.

- To plug in a desk phone or adaptor, you'll need Starlink's Ethernet adapter. A Wi-Fi phone, the Web Phone or the mobile app needs nothing extra.
- Use TLS on your phones. It avoids problems caused by router features that interfere with calls.
- Expect short dropouts during heavy weather or when the dish's view is blocked.

Place the dish with a clear view of the sky. Trees, sheds and roof lines that block part of the view cause the short, regular dropouts people notice most on calls.

Plan for the times the connection goes down. Turn on **Forward when Offline** so calls go to a mobile when your phones lose internet, during a storm for example. See [Keeping calls coming in during an outage](https://www.click2call.com.au/help/calls-during-power-or-internet-outage). Staff out of the office can use the app on mobile data and still call out on the business number.

You can keep your existing number. See [Porting your number](https://www.click2call.com.au/help/how-to-port-number).

### Measuring a call

The [Web Phone](https://www.click2call.com.au/help/web-phone) shows you what's happening. Open **Settings → Diagnostics & self-test**. **Last call** shows the round-trip time, jitter, packet loss and codec of your most recent call, and **Run self-test** checks your microphone and connection. If packet loss shows on a call that sounded poor, the problem is the connection between you and Click2Call.

### Choppy or one-way audio?

Choppy or robotic audio, where both people can still hear, is the connection. One-way audio, silence on answered calls or phones that drop off are usually the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

If quality is still poor, contact support with the number, the time of a bad call, and whether it was on Wi-Fi, cable or mobile data. We can check that call from our side.

## Which Phones Can I Use? (And Alarm Systems)

Source: https://www.click2call.com.au/help/which-phones-can-i-use

Click2Call works with the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) on your mobile, the Web Phone in your computer's browser, other SIP apps such as Zoiper, IP desk phones, and ordinary analogue phones through an adaptor. Back-to-base alarm systems are the one thing we don't recommend connecting.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### The quick answer

You don't have to buy any hardware. Every Click2Call number works in the Web Phone on a computer and the Click2Call app on a mobile, at no extra charge. Add desk phones, cordless phones or adaptors where they suit the way your business works. Most businesses mix them.

| Option | Best for | Guide |
| Web Phone | Office staff and home offices on a Windows PC or Mac | Web Phone |
| Click2Call app | Tradies, sales staff and owners on the road | Setting up the app |
| IP desk phone | Reception and fixed desks, with BLF keys to see who is free | See the brand table below |
| Cordless (DECT) phone | Workshops, warehouses and shop floors | Yealink, Gigaset or Panasonic below |
| Analogue adaptor | Keeping an existing phone, cordless base or fax machine | See the adaptor section below |
| Your own PBX | Businesses keeping 3CX, FreePBX or Asterisk | Connecting your own PBX |
| Microsoft Teams | Businesses that already work in Teams | Setting up Teams calling |

Example: a plumbing business with an office manager and three tradies might put a desk phone at the office, the Click2Call app on each tradie's mobile, and a ring group that rings them all. Everyone answers the same business number from wherever they are.

### IP desk phones

Any standard SIP phone works. For the brands below, the portal sets the phone up for you, which is called auto-provisioning. You add the phone in **Voice → Phones** with its MAC address, choose its numbers and keys, then point the phone at Click2Call once. It downloads its settings and, for most brands, its firmware.

| Brand | Models | Set-up | Guide |
| Yealink | Desk phones, and W56P, W60P, W70B and W80DM cordless bases | Automatic | Adding a desk phone |
| Grandstream | GRP, GXP, GXV, GHP, DP and WP | Automatic | Grandstream desk phones |
| Polycom | VVX 101 to VVX 601 | Automatic | Polycom VVX phones |
| Fanvil | Desk phones | Automatic | Fanvil phones |
| Panasonic | KX-HDV, KX-UT, KX-TGP, KX-TPA and KX-HGT (not KX-NT) | Automatic | Panasonic SIP phones |
| Alcatel-Lucent | H3, H6, M3, M5, M7 and M8 | Automatic | Alcatel-Lucent phones |
| FlyingVoice | Several models | Automatic | FlyingVoice phones |
| Cisco SPA | SPA301 to SPA525G (no longer updated by Cisco) | Automatic | Cisco SPA phones |
| Gigaset | IP cordless bases | By hand | Gigaset IP phones |
| Any other SIP phone | Must support SIP version 2 | By hand | SIP settings for devices |

Auto-provisioning gives you more than a working line. You can program each key from the portal: BLF lamps that show when a colleague is on a call, speed dials, voicemail, call pickup and park. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys). It also enables [hot desking](https://www.click2call.com.au/help/hot-desking), so staff can log in to a shared phone with their own extension. When you change something later, you change it in the portal and the phone picks it up.

A phone set up by hand still makes and takes calls, and cloud features such as voicemail, call forwarding and star codes still work. You just won't get keys or a phonebook pushed to it.

### Apps for your mobile or computer

On a Windows PC or Mac, the [Web Phone](https://www.click2call.com.au/help/web-phone) turns your computer into a business line in the browser, with nothing to download and no extra charge. It works in Chrome, Edge, Safari or Firefox. On your mobile, the free Click2Call app does the same. Calls ring like normal phone calls even when the app is closed or the phone is locked, and your business number shows as caller ID. You sign in by scanning the QR code on the line's page in the portal. See the [iPhone app guide](https://www.click2call.com.au/help/iphone-app) or the [Android app guide](https://www.click2call.com.au/help/android-app).

Other SIP apps work too, such as [Zoiper](https://www.click2call.com.au/help/zoiper-setup), using your SIP username and password. If an app won't log in, see [Setting up a softphone and fixing registration problems](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting).

Each person should have their own number or extension. Two devices logged in with the same details can knock each other offline. A Business Line is $25 + GST a line a month and includes 300 outbound minutes. See [Extension numbers and groups](https://www.click2call.com.au/help/extension-numbers-and-groups).

### An existing analogue phone or fax

Ordinary phones plug into an analogue telephone adaptor (ATA). The adaptor connects to your router and gives each phone its own Click2Call number.

- [Grandstream HT801 or HT802](https://www.click2call.com.au/help/grandstream-ht801-ht802): one or two phone ports. A good first choice.
- [Yeastar TA100, TA200, TA400 or TA800](https://www.click2call.com.au/help/yeastar-ta-adaptors): one to eight ports, for sites with several analogue phones.
- [FRITZ!Box phone port](https://www.click2call.com.au/help/fritzbox-phone-port): if your router is a FRITZ!Box with a FON port, you may not need an adaptor at all.
- [Cisco SPA112 and SPA122](https://www.click2call.com.au/help/cisco-spa-phones): older adaptors that still work, but read the security note first.

For fax, [Faxmail](https://www.click2call.com.au/help/faxmail) is usually better than a fax machine on an adaptor. Faxes arrive by email, and you send one by emailing a PDF.

### Your own phone system or Microsoft Teams

If you already have a PBX, keep it and connect it with a SIP trunk. There are step-by-step guides for [3CX](https://www.click2call.com.au/help/3cx-sip-trunk) and [Asterisk or FreePBX](https://www.click2call.com.au/help/asterisk-freepbx-pjsip). If your staff work in Microsoft Teams, a Teams Line ($25 + GST a line a month) puts a real phone number in Teams.

### Before you buy a phone

- Check the model appears in the **Phone Type** list in **Voice → Phones**, or in one of the guides above.
- Make sure it's a SIP phone. Phones built for one brand's phone system, such as Panasonic KX-NT, won't register.
- A phone without its own power adaptor needs a PoE switch.
- Second-hand phones should be factory-reset before you start, so another provider's settings can't get in the way.
- Don't buy Cisco SPA devices new. Cisco no longer releases security updates for them.

Rather not do it yourself? Done-for-you set-up is a one-off $300 ex GST, whatever the size of your team.

### When the power or internet goes out

Desk phones, adaptors and the Web Phone all need power and internet. Your phone system itself runs in the cloud, so turn on **Forward when Offline** to send calls to a mobile if the office goes down. See [Keeping calls coming in during an outage](https://www.click2call.com.au/help/calls-during-power-or-internet-outage).

### Alarm systems

We don't recommend running a monitored alarm over any internet phone service, including Click2Call. Alarm diallers send tones that internet calls can't always carry reliably. Ask your alarm company about an IP or 4G alarm communicator instead. Do this before you move your phone line, so the alarm is never left without a way to report.

## Protecting Your Account from Toll Fraud

Source: https://www.click2call.com.au/help/toll-fraud-protection

Toll fraud is when someone breaks into a phone account and uses it to make expensive overseas calls. It's the biggest security risk for any internet phone service, and a few simple settings stop almost all of it.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### How it happens

Attackers scan the internet for phones and phone systems with weak passwords or open ports. Once in, they call premium numbers in high-cost countries, often overnight or at the weekend, when nobody is watching.

### How Click2Call protects you

Click2Call runs its own fraud detection on every account:

- Calls to high-risk overseas destinations are watched in real time. An unusual call, such as one in the middle of the night to a country you've never called, is ended and further attempts are blocked.
- Hourly and daily spending limits catch sudden jumps in call costs.
- Connections that keep guessing passwords, or that come from known hacking tools, are blocked automatically.

Sometimes a staff member misdials an international prefix and the system blocks it as a precaution. If that happens, contact support and we'll unblock the account once we've spoken with you. If your account was blocked for suspected fraud, change your line passwords before we turn calling back on.

These checks limit the damage, but they can't replace securing your own phones. The steps below stop most attacks before they start.

### Five steps to protect your account

- **Use strong line passwords.** Each line password in **Voice → Line Manager** should be long and random. Never use simple passwords like 1234 or the phone number.
- **Don't forward ports to your phones.** Click2Call works behind your router without port forwarding. Opening ports exposes your phones to the internet.
- **Use TLS.** It encrypts your phone's sign-in details. See [SIP settings for desk phones, adapters and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx).
- **Restrict overseas calls.** If you don't call overseas, open each number, choose **Outgoing Calls → Call Barring**, tick **Enable the call Barring feature for this line** and tick **Block all All Overseas Calls**. If only some staff do, require a PIN. See [PIN codes and call assignment](https://www.click2call.com.au/help/outgoing-call-pin-and-call-assignment).
- **Lock your account to your office.** If your phones always connect from the same fixed IP address, add it to the **Access Control List** in your [profile](https://www.click2call.com.au/help/line-profiles-and-time-zone) under **Voice → Profiles** (one address or subnet per line), so connections from anywhere else are refused.

If you use remote dial tone or remote call back, they place calls billed to your account too. Always set a PIN and list only your own numbers. See [calling through your business number while away](https://www.click2call.com.au/help/remote-call-back-and-dial-tone).

### Using your own PBX

Prefer a registered SIP trunk to IP peering. If you do use peering, only allow SIP traffic from Click2Call's addresses through your firewall. See [Connecting your own PBX with a SIP trunk](https://www.click2call.com.au/help/sip-trunk-pbx-setup).

### Protect your portal login

Turn on two-factor login so a stolen password isn't enough. See [Two-factor login](https://www.click2call.com.au/help/how-to-add-portal-logins).

### If you think you've been hacked

Change every line password, check **Reports** for calls you don't recognise, and contact support straight away.

## Setting Up Zoiper

Source: https://www.click2call.com.au/help/zoiper-setup

Zoiper is a free SIP softphone for Windows, Mac, Linux, iPhone and Android. It works with Click2Call as a standard SIP app. Click2Call recommends the Web Phone on a computer and the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) on a mobile, but Zoiper is a good alternative if you already use it.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### What you need

You need two things from the portal, both in **Voice → Line Manager**:

- **The username.** For a number, it's the number exactly as the Phone Numbers table shows it, for example 61370500989: no +, no leading 0, no spaces. For an extension, it's the extension's Login from the User Extensions table, for example 832800190001.
- **The line password.** This is the password in the Password box on that row, not the password you use to log in to the portal. New numbers have no password. If the box is empty, type a long, random password, click **Save Changes** and use that.

See [Setting up a softphone and fixing registration problems](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting) if you're not sure where these are, or [Account and line passwords](https://www.click2call.com.au/help/account-and-line-passwords) to reset one.

Give each person their own number or extension. When two devices log in with the same number, the one that registered last can take the calls. If you want Zoiper on your computer and your mobile at once, that works, but expect both to ring and either to answer.

### Zoiper on a computer

Zoiper's desktop app runs on Windows, Mac and Linux. Open **Preferences → Accounts**, add a SIP account and enter:

| Setting | What to enter |
| Domain | sip.click2call.com.au |
| Username | Your number as shown in Line Manager, e.g. 61370500989 |
| Password | The line password |
| Caller ID name | Your name or business name |
| Auth. username | Leave blank, or the same as the username |
| Outbound proxy | Leave blank |

Save. The account shows as registered within a few seconds.

The **Caller ID name** only labels the account inside Zoiper. The number your callers see is set in the portal, not in the app. See [Setting your outbound caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id) to show a different number on your account.

#### Transport and port

Click2Call supports TLS, TCP and UDP. TLS is recommended: it encrypts the sign-in and stops your router from rewriting the call set-up, which is the most common cause of one-way audio. Use these pairs, and make sure the transport and port match:

| Transport | Port |
| TLS (recommended) | 5061 |
| TCP or UDP | 5060 |
| UDP alternative | 50600 |

Most versions of Zoiper take the port on the end of the domain, for example `sip.click2call.com.au:5061`. If your version of Zoiper doesn't offer TLS, use TCP on 5060, or UDP on 50600 if calls lose audio.

#### Audio settings

Leave codecs on Zoiper's defaults. Click2Call supports G.722 (HD voice), G.711 A-law and µ-law, and G.729. If you change Zoiper's keypad tone setting, use **RFC 2833**. See [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working) if menus don't respond when you press a number.

### Zoiper on iPhone or Android

- Install Zoiper from the App Store or Google Play.
- Open **Settings → Accounts** and tap **Add account**.
- Answer **Yes** to "Do you already have an account?", then choose **Manual configuration** and **SIP**.
- Set **Account name** to Click2Call, **Host** to `sip.click2call.com.au`, and enter your **Username** and **Password**.
- Under **Network settings → Transport type**, choose **TLS**.
- Go back. A green tick means the account is ready.

Allow the microphone and notifications when Zoiper asks. Without notifications, incoming calls can't reach the app while it's in the background.

#### Calls when the app is closed

iPhone suspends apps that aren't on screen. A softphone can only ring while closed or locked if push notifications are working for it. If Zoiper rings while open but goes quiet in the background, that's the cause. The [softphone troubleshooting guide](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting) explains the options. The Click2Call app is the recommended mobile app, and having your number ring your mobile at the same time is the most reliable backup.

### Making your first calls

Call your Click2Call number from another phone to check incoming calls. Then call out from Zoiper. Dial Australian numbers the normal way, for example 0412 345 678 or 07 5555 1234. Calls are billed exactly like calls from any other device on your line, and incoming calls are free.

### Not registering?

Work through these in order:

- Check the username is the number or Login exactly as Line Manager shows it, with no + or leading 0.
- Check you used the line password, not your portal login. If you changed the line password recently, update it in Zoiper too.
- Check the transport matches the port: TLS on 5061, TCP or UDP on 5060.
- If TLS won't connect, switch to TCP. If that works, contact support and we'll check TLS for you.
- Try mobile data instead of Wi-Fi. If it works on mobile data, the office router is the problem.

In the portal, the number's status dot in **Voice → Line Manager** turns from red to online once Zoiper registers, and the line's page shows the **Last Registered** time and IP address. If calls connect but you can't hear each other, see [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

Zoiper is a third-party app that Click2Call hasn't tested, so we can't configure it for you. The settings above work for any standard SIP app. If you'd rather not touch settings at all, the [Web Phone](https://www.click2call.com.au/web-phone/) signs in with the same username and password and needs nothing installed.

## Setting Up Bria Teams

Source: https://www.click2call.com.au/help/bria-teams-setup

Bria Teams is a paid softphone from CounterPath that lets an administrator set up calling for the whole team from one web dashboard. It connects to Click2Call as a standard SIP service.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Before you start

Bria Teams is a CounterPath subscription, billed by CounterPath, not Click2Call. The Click2Call side is your normal line plan, for example a Business Line at $25 + GST a line a month. Before you open the Bria dashboard, get these ready:

- **A line for each person.** Each team member needs their own number or extension on your Click2Call account. See [Adding an extension](https://www.click2call.com.au/help/how-to-add-extension) if you need more.
- **A line password on each one.** In **Voice → Line Manager**, every number and extension has its own Password box. New numbers have none. Type a long, random password into each row that Bria will use and click **Save Changes**. This is not your portal login.
- **The usernames.** For a number, it's the number exactly as Line Manager shows it, for example 61370500989, with no + and no leading 0. For an extension, it's the Login from the User Extensions table, for example 832800190001.

Bria Teams sends the same service settings to every member, so you set the server details once and only the username and password change per person.

### Step 1: add Click2Call as a voice service

- Log in to the Bria Teams dashboard at teams.softphone.com.
- Go to **Voice and Video** and click **Add Voice Configuration**.
- Choose **Configure SIP Settings** and enter the settings in the table below.
- Click **Save and Close**.

| Setting | What to enter |
| Service label | Click2Call |
| Domain | sip.click2call.com.au |
| Port | Auto (or 5061 for TLS) |
| Register with domain and receive calls | Ticked |
| Transport | TLS |

**Register with domain and receive calls** is what makes incoming calls ring in Bria. Without it, people can call out but their number won't ring.

TLS encrypts the sign-in and stops office routers from rewriting the call set-up, which is the usual cause of one-way audio. If TLS won't connect for your team, set Transport to TCP and the port to 5060, then contact support so we can check TLS for you. Keep the transport and port matched: TLS uses 5061, TCP and UDP use 5060.

### Step 2: give each team member their line

- Go to **Team Members** and edit a user.
- Enter their **SIP username** (the number or extension Login from **Voice → Line Manager**) and their **SIP password** (that line's password).
- Save. Repeat for each person.

The settings reach each person's Bria app the next time it signs in.

Example: a Brisbane accounting firm has a main 07 number and three staff on extensions. Each person's Bria account uses their own extension Login and password. The main number rings everyone through a ring group or call queue set up in the portal, not in Bria. See [Creating a ring group](https://www.click2call.com.au/help/how-to-create-ring-group).

Don't give two people the same line. When two devices log in with the same credentials, the one that registered last can take the calls.

### Step 3: test it

Ask one person to sign in to Bria and check their account shows as registered. Then:

- In **Voice → Line Manager**, check their line's status dot has turned from red to online. Click the line to see the **Last Registered** time and IP address.
- Call their number or extension from another phone. Bria should ring.
- Call a mobile from Bria. The person you call sees the caller ID set for that line in the portal.
- Call a menu, for example your own auto attendant, and press a number to check keypad tones work.

### If something doesn't work

- **Won't register:** the username or line password is wrong, or no password has been set on the line. Check the user's details in Team Members against Line Manager.
- **Registers, but incoming calls don't ring:** check **Register with domain and receive calls** is ticked, and that no other device is signed in with the same line.
- **Calls connect with no audio, or one-way audio:** this is almost always the office router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Menus don't respond to keypad presses:** check the keypad tone setting is RFC 2833. See [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working).

If you change a line password in the portal, update it in Team Members too, or that person stops registering.

Bria Teams is a third-party app, so Click2Call can help with the server settings above but not with Bria's own dashboard or licensing. If your team doesn't need Bria's central management, the free [Web Phone](https://www.click2call.com.au/web-phone/) on computers and the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) on mobiles use the same usernames and passwords. See [Setting up a softphone and fixing registration problems](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting) for every app that works with Click2Call.

## Busy Lamp Field (BLF): Watching Lines, Queues and Voicemail

Source: https://www.click2call.com.au/help/busy-lamp-field-blf

A BLF key is a button on a desk phone with a light that shows what another line is doing. Green means free, red means on a call, and flashing red means ringing, so you can press it to pick the call up. BLF keys can also watch call queues and voicemail boxes.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

| Light | Meaning |
| Green | Free. Press to call. |
| Solid red | On a call, or on do not disturb |
| Flashing red | Ringing. Press to answer it. |

### Before you start

- **A phone with spare programmable keys.** Most desk phones from the brands supported under **Voice → Phones** have them.
- **BLF turned on for the profile.** The **BLF/Presence** setting in **Voice → Profiles** lets phone keys show whether a colleague is on a call. See [Line profiles and time zone](https://www.click2call.com.au/help/line-profiles-and-time-zone).
- **Everyone in the same calling group.** Call pickup, parking, intercom and extension dialling only work between lines in the same calling group. Most businesses keep everyone in one group. See [Extension numbers and groups](https://www.click2call.com.au/help/extension-numbers-and-groups).

### Watching a colleague's line

- In the portal, open the line you want to watch and choose **Other Settings → Line Monitoring**. Tick **Enable Monitoring for the Line** and save.
- In **Voice → Phones**, edit the phone that will do the watching. Set a spare key to **BLF** and choose the line. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).
- Save and restart the phone.

If you set up phones by hand, set the key type to BLF and the value to the full number or the extension's Login, not the short extension number.

Add a **Label** to each key, such as the person's first name, so it shows on the phone's screen. To apply changes straight away, tick **Send a reboot request to the handset to force a provisioning update** when you save. Otherwise the phone picks them up at its next scheduled check.

Example: a Gold Coast real estate office has a receptionist and four agents. The reception phone has a BLF key for each agent. Before putting a call through, the receptionist glances at the keys. Green means transfer it. Red means take a message or send the caller to voicemail.

### What pressing a BLF key does

| When the light is | Pressing the key |
| Green | Calls that person |
| Flashing red | Picks up the call ringing on their phone |
| Any colour, during a call | Transfers your current call to them, or starts a new call (see below) |

What happens when you press a key during a call is set by **DSS Key Transfer Mode** on the phone's page in **Voice → Phones**: blind transfer, attended transfer, or a new call. Attended transfer lets you announce the caller first.

Phones without BLF keys can still pick up a colleague's ringing call. Dial ***88** to answer the latest call ringing anywhere in your group, or ***89** and the extension, for example *8912, for a specific phone. Pickup is on for every line by default. See [Parking, picking up and transferring calls](https://www.click2call.com.au/help/call-parking-pickup-transfers).

### Watching a voicemail box

A mailbox key flashes red when there are new messages. Press it to listen.

With a phone set up through the portal, choose **Mailbox Monitoring** as the key type and pick the mailbox. The portal turns on monitoring for that mailbox for you.

By hand, open the number's **Voicemail** settings and tick **Enable mailbox monitoring through SUBSCRIBE events**. Then set a BLF key with `VM` after the number, for example 61370500989VM.

This suits a shared mailbox, such as the main number's after-hours voicemail, so whoever is in first can see there are messages waiting.

### Watching a call queue

Open the queue's settings and tick **Support BLF monitoring and call pickup directly from the queue**. The queue must use the Ring All strategy. A BLF key for the queue flashes when callers are waiting, and pressing it answers the longest-waiting caller.

With any other strategy, the option has no effect. See [Setting up a call queue](https://www.click2call.com.au/help/how-to-set-up-call-queue).

#### A hold slot you can see

Parked calls time out and can't be watched from a phone key. For a hold slot you can see, create a spare extension, turn on a call queue for it, and tick the same BLF option. Program a BLF key for that extension on each phone. Transfer callers to the key to hold them, and press the key on any phone to pick them up.

### Do not disturb

Lines on do not disturb show solid red. See [Do not disturb and call screening](https://www.click2call.com.au/help/do-not-disturb-and-call-screening).

This only works when the DND time schedule is **At all times**. You can use it to show forwarding too: set a DND forwarding number instead of normal call forwarding. The DND key then turns forwarding on and off, and colleagues see the red light while it's on.

### Not lighting up?

Wait a minute, or restart the phone to make it ask for the status again.

If it still doesn't light:

- Check **Enable Monitoring for the Line** is ticked on the line being watched.
- Check the key's value is the full number or extension Login, not the short extension number.
- Check the **BLF/Presence** setting on the profile.
- For a queue key, check the queue uses Ring All.
- For a mailbox key set up by hand, check the value ends in `VM`.

## Hot Desking: Logging In to Any Phone

Source: https://www.click2call.com.au/help/hot-desking

Hot desking lets anyone log in to a shared desk phone with their own extension using a short code. The phone reloads with their number and keys, then goes back to its usual number when they log out.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Who it suits

Hot desking suits any place where people share desks on different days. Think of an allied health clinic where practitioners use whichever consulting room is free, an office where staff work from home part of the week, or a front counter covered by a roster. Each person keeps one extension and one number, and their calls follow them to whichever phone they log in to.

### Before you start

Hot desking only works on phones set up through **Voice → Phones**. Each hot desk phone needs its own default number or extension, which it uses when nobody is logged in.

A free extension named after the desk, such as Room 3 or Front Counter, makes a good default. The phone can still make and take internal calls when nobody is logged in, and colleagues can see which desk it is. On Yealink and Grandstream phones, internal calls can also [ring differently](https://www.click2call.com.au/help/distinctive-ring-internal-calls). See [Adding a new extension](https://www.click2call.com.au/help/how-to-add-extension). Each person who hot desks also needs their own extension.

### Setting up a hot desk phone

- In **Voice → Phones**, add or edit the phone.
- Turn on **Hot Desk Facility**.
- Optionally, add keys for hot desk log in and log out so people can use one button.
- Save.

To apply the change straight away, tick **Send a reboot request to the handset to force a provisioning update** when you save. Otherwise the phone picks it up at its next scheduled check. The one-button keys are the **Hot Desk Login** and **Hot Desk Logout** key types in the phone's DSS Keys. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).

### Logging in

- Dial `*45` on the hot desk phone.
- Enter your extension (for example 12) or your full number, then press #.
- If your extension has a PIN, enter it and press #.

The phone reloads with your settings in 10 to 20 seconds. Some models restart to do this, which takes a little longer. You can also dial `*45` followed by your extension in one go.

Logging in on one phone logs you out of any other hot desk phone.

### Logging out

Dial `*46`. The phone goes back to its default number. To log yourself out of a phone you've left, dial `*46` followed by your extension from any phone.

Make logging out part of the end-of-day routine. Until you log out, calls to your extension keep ringing that desk, even after you've gone home.

### If it doesn't work

- **You hear a connection error:** the phone isn't set up as a hot desk phone. Check that **Hot Desk Facility** is on, and that the phone has picked up the change.
- **The phone doesn't reload:** give it a minute, as some models restart. If it still shows the old number, restart it.
- **Someone else's name is still on the screen:** they didn't log out. Dial `*46` followed by their extension to log them out, then log in as yourself.
- **The phone isn't in Voice → Phones:** a phone set up by hand can't hot desk. Add it through the portal first.

### Other ways to share phones

If people work from a laptop, the [Web Phone](https://www.click2call.com.au/help/web-phone) may be simpler. Anyone can sign in to their own extension in a browser, with no shared handset at all. If a shared phone only needs to know who made each call for billing and reports, use call assignment mode instead. It asks for the caller's extension before each outgoing call. See [PIN codes and call assignment](https://www.click2call.com.au/help/outgoing-call-pin-and-call-assignment).

## Different Ringtones for Internal Calls (Yealink and Grandstream)

Source: https://www.click2call.com.au/help/distinctive-ring-internal-calls

You can make your desk phones ring differently when a colleague calls, so you know it's an internal call before you answer. Click2Call tags internal calls with a word you choose, and the phone plays a different ringtone when it sees that word.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### How it works

When a call reaches a number or extension, Click2Call can add a short tag to it, such as `Internal`. The tag travels with the call in a part of the call set-up called Alert-Info. Your desk phone looks for that word and, when it finds it, plays the ringtone you've picked instead of the normal one.

So there are two halves: the tag, set in the portal on the number or extension that receives the call, and the ringtone match, set on the phone. Both must use exactly the same word. Type it the same way in both places, including capital letters.

Example: at a physio clinic, reception hears its normal ring for patients calling in, and a softer ring when a practitioner calls from a treatment room. Reception knows straight away whether to answer with the clinic greeting or just "Hi".

### Step 1: tag internal calls in the portal

- Go to **Voice → Line Manager** and click the number or extension.
- From the **Incoming Calls** menu, choose **Caller ID, Call Waiting & Intercom**.
- In **Distinctive Ring Identifier**, enter a word such as `Internal`.
- Save. Repeat for each number or extension that should hear the different ring.

By default the tag is only added to internal calls, meaning calls from another number or extension on your own account. Tick **Apply Distinctive Ring to ALL calls** only if you want every call to use it. That's useful for a second number that rings the same phone, so it always sounds different.

The same settings page has **Incoming Call Identifier**, which shows text such as Sales or Support on the phone's screen. Use it with distinctive ring if several numbers ring the same phones. See [Call waiting, intercom and caller ID options](https://www.click2call.com.au/help/call-waiting-intercom-and-caller-id-options).

### Step 2: choose the ringtone on a Yealink phone

The easiest way is through the portal, so the setting survives a factory reset. Edit the phone in **Voice → Phones** and add these lines to **Custom Configuration**:

```
distinctive_ring_tones.alert_info.1.text = Internal
distinctive_ring_tones.alert_info.1.ringer = Resource:Ring5.wav
```

Change **Ring5.wav** to the ringtone you want, save, and restart the phone. On most models the built-in choices are Ring1.wav to Ring8.wav. You can also set it by hand in the phone's web page under **Settings → Ring**. A setting made by hand on the phone is lost if the phone is reset, so the portal is the better place. See [Adding a desk phone](https://www.click2call.com.au/help/how-to-add-desk-phone) for how Yealink phones are provisioned.

### Step 2: choose the ringtone on a Grandstream phone

Edit the phone in **Voice → Phones** and add these lines to **Custom Configuration** for account 1:

```
<P1488>Internal</P1488>
<P1489>7</P1489>
```

P1488 is the word to match and P1489 is the ringtone number from the phone's list (7 means the seventh ringtone). Save and restart the phone. By hand, it's under **Accounts → Call Settings → Matching Rule** in the phone's web page.

For other accounts on the same phone, use these setting numbers:

| Account | Word to match | Ringtone |
| 1 | P1488 | P1489 |
| 2 | P1494 | P1495 |
| 3 | P1500 | P1501 |
| 4 | P1506 | P1507 |
| 5 | P1512 | P1513 |
| 6 | P1518 | P1519 |

The account number is the account on the phone, as set under **Accounts** when you added the phone, not the extension number. See [Setting up Grandstream desk phones](https://www.click2call.com.au/help/grandstream-desk-phones).

### Step 3: test it

- Restart the phone after saving, so it downloads the new settings.
- From another phone or extension on your account, call the tagged number or extension. You should hear the new ringtone.
- Call the same number from a mobile. You should hear the normal ringtone, unless you ticked **Apply Distinctive Ring to ALL calls**.

### If it still rings normally

- **The words don't match.** Check spelling and capitals in the portal and in the phone setting.
- **The tag is on the wrong line.** It goes on the number or extension that receives the call, not the one making it.
- **The phone hasn't picked up the change.** Tick **Send a reboot request to the handset to force a provisioning update** when you save the phone, or restart it.
- **The phone was set up by hand.** Custom Configuration only reaches phones provisioned through **Voice → Phones**. Set the ringtone in the phone's web page instead.

### Other phones

Most SIP phones can pick a ringtone from the Alert-Info header. If you're not sure where the setting is on yours, contact support and we'll check for you.

## Setting Up Fanvil Phones

Source: https://www.click2call.com.au/help/fanvil-phones

Click2Call sets up Fanvil desk phones for you. Add the phone in the portal, point it at our provisioning server once, and it downloads your numbers and keys automatically.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Step 1: connect the phone

Plug the handset cord into the port with the phone icon. Plug the network cable into the port marked **Internet** (or **LAN**) and into your router or switch. If your phone doesn't use a power adaptor, it needs a PoE switch. The phone shows a welcome screen once it has started.

Most Fanvil phones also have a **PC** port. You can run your computer's network cable through the phone, which saves a cable run to each desk.

### Step 2: add the phone in the portal

- Go to **Voice → Phones** and click **Add a new phone**.
- Choose **Fanvil** as the manufacturer, then your model as the **Phone Type**.
- Enter the **MAC address** from the sticker on the back of the phone.
- Enter a description so you can recognise the phone. A **VLAN ID** is optional.
- Under **Account 1**, choose the phone number for the first line. Add more accounts if your model has more lines.
- Set up any line keys you want (speed dials, voicemail, pickup, BLF). See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).
- Save the phone. Keep the page open: it shows the provisioning settings and your **Configuration File Encryption Key** for the next step.

Only fill in **VLAN ID** if your network puts phones on their own VLAN. A wrong VLAN ID can stop the phone reaching the network at all. If you're not sure, leave it blank.

Example for a three-person office: each phone has its own number or extension on Account 1, BLF keys for the other two people, and a **Pickup** key so anyone can answer a colleague's ringing phone. See [Busy Lamp Field (BLF)](https://www.click2call.com.au/help/busy-lamp-field-blf).

### Step 3: enter the provisioning settings on the phone

#### Log in

On the phone, press **Menu → Status** and note the IPv4 address. Enter that address in a browser on the same network and log in as **admin** (default password **admin**).

#### Set the upgrade server

Open the **Upgrade** tab, set the upgrade server to `fanvil.securevoip.nz` and click **Apply**. This lets the phone download firmware from Click2Call.

#### Set auto provisioning

Open the **Auto Provision** tab and enter:

| Setting | What to enter |
| Configuration File Encryption Key | The key shown in the portal for your account |
| Static Provisioning Server | fanvil.securevoip.nz |
| Config File Name | $mac.xml |
| Protocol Type | HTTP |
| Update Mode | Update after reboot |

Click **Apply**. When the page reloads, click **Autoprovision Now**, then restart the phone. It registers when it comes back up.

The encryption key protects your settings file, which includes your line passwords. Only a phone with the key can read it. That's why the protocol can be HTTP without exposing your details. **$mac** tells the phone to ask for the file named after its own MAC address.

### Step 4: check it worked

- Your number or label shows on the first line key.
- In **Voice → Line Manager**, the number's status dot is no longer red.
- Call the phone from a mobile, then call a mobile from the phone, and check the audio both ways.
- Press a BLF key while a colleague is on a call to check the light follows their line.

### Making changes later

Edit the phone in **Voice → Phones**, save, then restart the phone to pick up the changes. You can also tick **Send a reboot request to the handset to force a provisioning update** when you save, so you don't need to touch the phone.

### Troubleshooting

- **The phone doesn't pick up its settings:** check the encryption key was copied in full, and that the MAC address in the portal matches the sticker.
- **Used before with another provider:** factory-reset the phone first so old settings can't interfere. The method varies by model, so check the Fanvil manual.
- **One-way audio or dropped registrations:** usually the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Model not in the Phone Type list:** set it up by hand with the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx), or contact support.

Comparing brands? See [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Setting Up Panasonic SIP Phones

Source: https://www.click2call.com.au/help/panasonic-sip-phones

Click2Call auto-provisions Panasonic SIP phones, including the KX-HDV, KX-UT, KX-TGP, KX-TPA and KX-HGT ranges. Panasonic's KX-NT phones only work with Panasonic phone systems, so they can't be used with Click2Call.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Check your phone first

Panasonic sells two kinds of phone that look alike. SIP models work with Click2Call. KX-NT and KX-DT phones talk only to Panasonic phone systems, so they can't register. The model number is on the label under the phone.

| Range | Works with Click2Call? |
| KX-HDV, KX-UT | Yes. SIP desk phones |
| KX-TGP with KX-TPA handsets | Yes. SIP cordless: provision the base unit |
| KX-HGT | Yes. SIP desk phone |
| KX-NT, KX-DT | No. Panasonic phone systems only |

For a cordless system, add the base unit in the portal and use the base's MAC address, not a handset's. You need a computer on the same network as the phone, and about 20 minutes.

### Step 1: open the phone's web interface

Web access is off by default on Panasonic phones. On the phone, press **Menu** and go to **System Settings → Network Settings → Embedded Web**, change it to **On** and press **OK**.

Then find the phone's address: **Menu → System Settings → Status → IPv4 Settings → IP Address**. Enter it in a browser on the same network, for example http://192.168.1.123. Log in as **admin** with the default password **adminpass**.

### Step 2: factory reset the phone

Open the **Maintenance** tab, choose **Reset to Defaults**, click **Reset to Carrier Defaults** and confirm. The phone restarts with its settings wiped. Repeat step 1 to log back in. A reset clears settings left by another provider, which is the most common reason a Panasonic phone won't provision.

### Step 3: add the phone in the portal

- Go to **Voice → Phones** and click **Add a new phone**.
- Choose **Panasonic** and then your model as the **Phone Type**.
- Enter the phone's MAC address. It's on the back of the phone, or under **Status → Network Status** in the web interface.
- Choose the numbers for each account and set up any line keys. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).
- Save the phone.

Copy the **Standard File URL** shown under **Phone Type**. It looks like `https://panasonic.securevoip.nz/{MAC}-xxxxxxxx.cfg`. The long part at the end is a private key for your account, so don't share it.

Example: a KX-HDV230 on an office manager's desk could have Account 1 as their own extension and Account 2 as the main office number, with BLF keys for the rest of the staff. See [Busy Lamp Field (BLF)](https://www.click2call.com.au/help/busy-lamp-field-blf).

### Step 4: enter the URL on the phone

In the phone's web interface, open **Maintenance → Provisioning Maintenance**. Paste the address into **Standard File URL**, replacing anything already there. You can leave the **Product File** and **Master File URL** fields as they are. Click **Save** and check the save is confirmed.

### Step 5: restart and wait

Go to **Maintenance → Restart**, click **Restart** and confirm. The phone downloads its settings after it restarts. This can take several minutes, even after the phone looks ready. Be patient before deciding it hasn't worked.

### Step 6: test

- Check your number or label shows on the screen.
- In **Voice → Line Manager**, the number's status dot should no longer be red. Click the number to see the phone's **IP Address** and **Last Registered** time.
- Call the phone from a mobile, then call out. Check the audio both ways.
- Dial `*55` to reach voicemail.

### Making changes later

Edit the phone in **Voice → Phones** and save. Tick **Send a reboot request to the handset to force a provisioning update**, or restart the phone, to apply the change. If you replace the phone, update the MAC address in the portal and copy the new Standard File URL to the new phone.

### Troubleshooting

- **Settings never arrive:** check the whole Standard File URL was pasted, with no space at either end, and that the save was confirmed.
- **You can't reach the web page:** check **Embedded Web** is still **On** in the phone's menu, and that your computer is on the same network as the phone.
- **Registers but calls are silent one way:** see [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

### Model not listed?

Contact support with your model number and we'll check whether it can be added. In the meantime, a SIP model can be set up by hand with the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx). For other brands, see [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Setting Up Alcatel-Lucent Enterprise H and M Series Phones

Source: https://www.click2call.com.au/help/alcatel-lucent-phones

Click2Call auto-provisions Alcatel-Lucent Enterprise H3, H6, M3, M5, M7 and M8 phones. Provisioning keeps the firmware up to date and sets up your lines, line keys and phonebook. The phone must be on the latest firmware, which provisioning installs for you on the first run.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What provisioning sets up

When the phone provisions from Click2Call, it downloads everything you chose in the portal: the number on each line, line keys such as BLF and speed dials, the phonebook of your extensions, and the admin password. It also keeps the phone's firmware up to date. Later changes are made in the portal, not on the phone.

You need the phone plugged into your network, a computer on the same network, and about 15 minutes. Allow longer if the phone needs a firmware update, because it restarts during the upgrade.

### Step 1: find the phone's address and MAC

On the phone's keypad menu, open **Network Status** to find its IP address. Enter it in a browser and log in as **admin** (default password **123456**). Copy the MAC address from **Status → Network**. Copying it avoids typing errors: one wrong character and the phone asks for a file that doesn't exist.

### Step 2: add the phone in the portal

- Go to **Voice → Phones** and click **Add a new phone**.
- Choose **Alcatel-Lucent** and your model (for example **H3G**) as the **Phone Type**.
- Paste the MAC address, choose the numbers for each line and set up any line keys. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).
- Set your own **Web Admin Password**. If you leave it blank, it defaults to admin.
- Save the phone.

Example: a reception phone on an M7 might have Account 1 as the main office number, then BLF keys for each staff extension so reception can see who is free before transferring a call. See [Busy Lamp Field (BLF)](https://www.click2call.com.au/help/busy-lamp-field-blf) for what the lights mean.

### Step 3: point the phone at the provisioning server

In the phone's web interface, open **Provision → Auto Provision**. Enter `http://al.securevoip.nz` in the **DM URL** field and click **Submit**. Then click **Auto Provision Now**.

If the phone needs new firmware, it upgrades and restarts. Wait for it to finish. Don't unplug the phone while it updates.

The first run uses http so a phone on older firmware can still connect. After that first run, the phone switches itself to the secure address.

### Step 4: provision securely

Log back in and open **Auto Provision** again. The address should now read `https://al.securevoip.nz`. Click **Auto Provision Now** once more. After a couple of minutes the phone is set up and ready.

The phone's admin password changes to the one set in the portal after provisioning. Use that password the next time you log in to the phone's web page.

### Step 5: test

- Check your number or label shows on the phone's screen.
- In **Voice → Line Manager**, the line's status dot should no longer be red.
- Call the phone from a mobile, then call out to a mobile. Check you can hear each other both ways.
- Press a BLF key while a colleague is on a call to check the light follows their line.

### Making changes later

Edit the phone in **Voice → Phones** and save. Tick **Send a reboot request to the handset to force a provisioning update** to apply it straight away. Otherwise the phone picks up changes at its next scheduled check, which you set with **Reboot request to phone**.

### If something goes wrong

- **The address still shows http after Step 3.** The firmware update may not have finished. Wait a few minutes, log back in and click **Auto Provision Now** again.
- **You can't log in with 123456 any more.** The phone has provisioned and taken the portal's **Web Admin Password**.
- **The phone registers but calls have no sound one way.** Your router is the likely cause. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Your model isn't in the Phone Type list.** Use the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx) to set it up by hand, or contact support.

Looking at other brands? See [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Setting Up FlyingVoice Phones

Source: https://www.click2call.com.au/help/flyingvoice-phones

Click2Call auto-provisions several FlyingVoice phones. Add the phone in the portal, enter a few provisioning settings on the phone, and it downloads your numbers and keys.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### How provisioning works

With auto-provisioning, the portal holds the phone's settings and the phone downloads them. You choose the numbers and keys in **Voice → Phones**, and the phone collects them from Click2Call's provisioning server. You enter a few settings on the phone once. After that, every change is made in the portal.

Before you start, check your model appears in the **Phone Type** list when you choose FlyingVoice. If it isn't there, you can still set it up by hand with the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx), or contact support with the model number.

### Step 1: add the phone in the portal

- Go to **Voice → Phones** and click **Add a new phone**.
- Choose **FlyingVoice** and your model as the **Phone Type**.
- Enter the **MAC address** from the back of the phone or the sticker on its box. It's 12 characters, letters A–F and numbers 0–9.
- Choose the numbers for each account and set up any line keys. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).
- Save the phone.

A typical set-up for a small office: Account 1 is the person's own number or extension, one key is a BLF for each colleague, and one key is voicemail. A BLF key lights up when that colleague is on a call, and you press it to call them or pick up their ringing call.

### Step 2: enter the provisioning settings on the phone

Find the phone's IP address. On most models it's under **Menu → Status** on the phone. Enter it in a browser on a computer on the same network.

Log in to the phone's web interface as **admin** (default password **admin**). Open **Administration → Provision** and set:

| Setting | What to enter | Why |
| Provision Enable | Enable | Turns on downloading settings from a server |
| Option 66 | Disable | Stops your router handing the phone a different server |
| Option 67 | Disable | Same as above, for the file name |
| Config File Name | $(MA) | The phone fills in its own MAC address, so it collects its own file |
| Profile Rule | https://flyingvoice.securevoip.nz/ | Click2Call's provisioning server |
| Enable Upgrade | Enable | Lets the phone download firmware updates from Click2Call |
| Upgrade Rule | https://flyingvoice.securevoip.nz/ | Where the firmware comes from |

Click **Save & Apply**. If the phone doesn't pick up its settings, turn it off and on again.

### Step 3: check it worked

- The phone's screen shows your number or label on the first line key.
- In **Voice → Line Manager**, the number's status dot is no longer red. Click the number to see the phone's **IP Address** and **Last Registered** time.
- Call the phone from a mobile, then call a mobile from the phone. Check you can hear each other both ways.

### Making changes later

Edit the phone in **Voice → Phones** and save. To push the change straight away, tick **Send a reboot request to the handset to force a provisioning update**. Otherwise the phone picks it up at its next scheduled check. Don't change line settings in the phone's own web page: the next update from the portal overwrites them.

### Not provisioning?

Older firmware can't use the secure provisioning certificate. Update the phone to the latest firmware from flyingvoice.com first. Or set the **Upgrade Rule** to `http://flyingvoice.securevoip.nz` (without the s) to download our latest firmware, then change it back to https.

Other things to check:

- **The MAC address.** A single wrong character means the phone asks for a file that doesn't exist. Compare the sticker with the portal.
- **Option 66 and 67.** If they're still enabled, your router can send the phone somewhere else.
- **The phone was used elsewhere before.** Old settings from another provider can get in the way. Factory-reset it first; the method varies by model, so check the FlyingVoice manual.
- **It registers but audio is one-way.** That's usually SIP ALG on the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

If your model isn't listed in the portal, contact support with the model number. For other brands, see [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Setting Up Yeastar TA Analogue Adaptors

Source: https://www.click2call.com.au/help/yeastar-ta-adaptors

The Yeastar TA100, TA200, TA400 and TA800 connect ordinary analogue phones to Click2Call. The portal builds the adaptor's settings for you, so you only enter the server address and a key.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Which model do you need?

Each phone port on the adaptor connects one ordinary analogue phone, cordless base or fax machine. Pick the model by how many you need to plug in:

| Model | Phone ports | Typical use |
| TA100 | 1 | A single cordless phone at home or in a shop |
| TA200 | 2 | Two phones, or a phone and a fax machine |
| TA400 | 4 | A small office keeping its existing handsets |
| TA800 | 8 | Larger sites, such as a motel or a building with many analogue extensions |

Each port can have its own Click2Call number or extension, so each phone rings separately and shows its own caller ID when it calls out. For more than a few phones, compare the cost with IP desk phones: they add line keys, BLF lamps and a screen. See [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

### Step 1: add the adaptor in the portal

- Go to **Voice → Phones** and click **Add a new phone**.
- Choose **Yeastar** and your model as the **Phone Type**.
- Enter the **MAC address** from the label on the back of the unit.
- Enter a description, an admin password for the adaptor, and whether you want call waiting.
- Choose the number for each phone port and save.
- Copy the **AES Key** shown on the page. You need it in step 4.

The AES key encrypts the adaptor's settings file, so only your adaptor can read your line passwords. Treat it like a password and don't share it.

Turn call waiting off on any port with a fax machine or an answering machine. The beep of a second call can break a fax part-way through.

### Step 2: reset and connect the adaptor

If the adaptor has been used before, log in and choose **System → Reset and Reboot → Reset to Factory Defaults**. Old settings from another provider can stop it provisioning. Connect it to your network and power, and plug a phone into the phone port.

### Step 3: find the adaptor's address

Pick up the phone and dial `***1`. The adaptor reads out its IP address. Enter that address in a browser on the same network and log in as **admin** (default password **password**).

### Step 4: enter the provisioning settings

Open the **System** page and scroll to **Auto Provision Settings**:

| Setting | What to enter |
| Provisioning Method | Server URL |
| Server URL | http://yeastar.securevoip.nz |
| AES Key | The key you copied from the portal |

Click **Save**, then **Apply Settings**, then restart the adaptor. It downloads its settings, updates its firmware if needed, and your numbers register. Make a test call each way.

### Step 5: test every port

- Lift each handset and check for dial tone.
- Call each port's number from a mobile and check the right phone rings.
- Call out to a mobile and a landline. Dial the full number with the area code.
- In **Voice → Line Manager**, each number's status dot should no longer be red.

### Making changes later

Change numbers or call waiting by editing the adaptor in **Voice → Phones**, then restart the adaptor to download the new settings. After provisioning, the adaptor uses the admin password you set in the portal.

### Fax machines

A fax machine on an adaptor sends faxes over the internet using T.38. Most go through, but it isn't as reliable as an old copper line, and machine-to-machine faxing misses the retries of the email gateway. [Faxmail](https://www.click2call.com.au/help/faxmail) sends and receives faxes by email instead, and is usually the better choice.

### Troubleshooting

- **No dial tone:** check the phone is in a phone port, not the network port, and that the adaptor has finished starting up.
- **Ports don't register:** check the AES key was copied in full and the MAC address in the portal matches the label.
- **One-way audio or calls that go silent:** usually SIP ALG on the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Menu choices not heard by automated systems:** see [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working).

Don't connect a back-to-base alarm dialler to the adaptor. Alarm tones can't always be carried reliably over internet calls; ask your alarm company about an IP or 4G communicator.

## Setting Up Gigaset Cordless IP Phones

Source: https://www.click2call.com.au/help/gigaset-ip-phones

Gigaset IP cordless phones aren't in the portal's auto-provisioning list, so you set them up by hand in the base station's web page. It takes about five minutes per handset.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Before you start

Gigaset bases aren't in the portal's auto-provisioning list. That means nothing is pushed to the phone for you: no line keys, no phonebook and no firmware updates. If you're still choosing a cordless system and want it configured from the portal, a [Panasonic KX-TGP base with KX-TPA handsets](https://www.click2call.com.au/help/panasonic-sip-phones) is auto-provisioned. You type the connection details into the base station once, and the base then logs in to Click2Call like any other SIP device. The settings below are the same ones listed in [SIP settings for desk phones, adapters and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx).

You need:

- The number you want on the handsets, exactly as shown in **Voice → Line Manager**, for example 61370500989 (no +, no leading 0). For a staff extension, use its Login from **Voice → User Extensions** instead.
- A line password. New numbers have none until you type one in the **Password** box on the number's row and click **Save Changes**. This is not your portal login.
- A computer on the same network as the Gigaset base.

Each number or extension should be logged in on one device at a time. If the same details are already in a desk phone or app, the two can knock each other offline. Give the Gigaset its own number or extension if several people share the office.

### Step 1: find the base station's address

On the handset, press the control button on the right, open **Settings** (the spanner icon) and choose **Registration**. Note the IP address shown. Enter it in a browser on the same network, for example http://192.168.2.2. Log in with the default PIN **0000**. Some models ask you to change the PIN the first time you log in. Write the new one down.

If the menu path is different on your handset, check the Gigaset manual for your model. Menus vary between the consumer range and the PRO range.

### Step 2: add your number

Go to **Settings → Telephony → Connections** and click **Edit** on the connection you want to use. Most bases can hold several connections, so you can put more than one Click2Call number on the same base. Enter:

| Setting | What to enter |
| Authentication Name | Your number as shown in Line Manager, e.g. 61370500989 |
| Authentication Password | The line password from Line Manager |
| User Name | Same as the authentication name |
| Domain | sip.click2call.com.au |
| Proxy Server Port | 5060 (or 50600 if 5060 is blocked) |
| Registration Server | sip.click2call.com.au |
| Registration Refresh Time | 180 seconds |

Click **Set** to save. Gigaset bases are slow to show the status. Allow 30 seconds for it to change to Registered.

The short refresh time makes the base check in every three minutes. That keeps the path through your router open, so incoming calls can find the handsets.

### Step 3: choose which handsets use the number

On most Gigaset bases, **Settings → Telephony → Number Assignment** controls which connection each handset uses to make calls, and which connections ring it. Pick the Click2Call connection as the sending connection for every handset that should call out on it, and tick it for receiving. A handset that isn't assigned to the connection won't ring when the number is called.

### Step 4: test

- In the portal, open **Voice → Line Manager**. The number's status dot should no longer be red. Click the number to see the **IP Address** and **Last Registered** time.
- Call the number from a mobile. Every assigned handset should ring.
- Call out to a mobile and a landline. Dial the full number with the area code, for example 0731234567.
- Dial ***55** to check you can reach your voicemail and that keypad presses work.

Because the Gigaset isn't provisioned by the portal, features that live on phone keys, such as BLF lamps, aren't available. Cloud features still work: voicemail, call forwarding, ring groups and [star codes](https://www.click2call.com.au/help/star-codes) all run on Click2Call's side.

### Still not registering?

- **Authentication failed:** the number or line password is wrong, or no password has been saved yet. Retype the password in both places.
- **Registers, then drops:** this is usually the router. Try port 50600, which routers don't treat as a phone port, or turn off SIP ALG. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Calls connect but there's no sound:** the same router feature is the most common cause. Follow the same guide.
- **Keypad choices in menus aren't heard:** see [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working). Click2Call expects RFC 2833 tones.

Your handsets need power and internet. Turn on **Forward when Offline** so calls still reach a mobile during an outage: see [Keeping calls coming in during an outage](https://www.click2call.com.au/help/calls-during-power-or-internet-outage). For other phones and apps, see [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Setting Up the Phone Port on a FRITZ!Box

Source: https://www.click2call.com.au/help/fritzbox-phone-port

Many FRITZ!Box routers have a built-in phone port. You can register a Click2Call number on it and plug an ordinary analogue phone straight in. This guide covers the phone settings only.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### When this is a good fit

A FRITZ!Box with a phone port (marked FON) does the job of an analogue adaptor. It suits a home office or a small shop that wants to keep using an ordinary phone or cordless base without buying extra hardware. Most FRITZ!Box models also have a built-in DECT base, so a compatible cordless handset can register to the router itself. If you'd rather use a cordless base that connects to Click2Call on its own, see [Gigaset cordless IP phones](https://www.click2call.com.au/help/gigaset-ip-phones).

You won't get line keys, BLF lamps or a phonebook pushed from the portal, because the FRITZ!Box isn't provisioned by Click2Call. Cloud features still work: voicemail, call forwarding, ring groups and the auto attendant all run on Click2Call's side. This guide covers the phone settings only.

### Before you start

In **Voice → Line Manager**, note the number and set a line password for it. New numbers have no password until you type one in the **Password** box and click **Save Changes**. This is the line password, not your portal login. If the FRITZ!Box screens misbehave in Chrome, try another browser.

### Step 1: log in

Connect to the FRITZ!Box network and open http://192.168.178.1 (or http://fritz.box). Log in with the FRITZ!Box password. It's usually printed on the label under the router unless someone has changed it.

### Step 2: add a telephone number

Go to **Telephony → Telephone Numbers**. Delete any number you aren't using. Click **New Telephone Number**, choose **IP-based Line**, and click **Next**. Enter:

| Setting | What to enter |
| Telephony Provider | Other Provider |
| Telephone number for registration | Your number as shown in Line Manager, e.g. 61370500989 |
| Internal telephone number | The same number |
| User name | The same number |
| Authentication name | The same number |
| Password | The line password from Line Manager |
| Registrar | sip.click2call.com.au |
| Proxy server | sip.click2call.com.au |
| DTMF transmission | RTP/AVP |
| Use telephone number for registration | Ticked |
| Connect via | IPv4 only |
| Country code and area code prefixing | None for both |

Click **Next** twice. The FRITZ!Box tests the connection, and a green light appears next to the number when it registers.

Two settings matter most. **RTP/AVP** sends keypad tones the way Click2Call expects, so menu choices like "press 1 for accounts" work. **None** for prefixing stops the FRITZ!Box adding its own country or area code to the numbers you dial, which makes calls fail. Always dial the full number with the area code, for example 0731234567.

### Step 3: assign the number to your phone

A new number doesn't always ring a phone straight away. Under **Telephony → Telephony Devices**, edit the device on FON 1 (or your DECT handset). Choose the Click2Call number for outgoing calls, and tick it under the numbers the phone should ring for. Save.

### Step 4: test

Plug your phone into phone port 1 (FON 1). Call a landline and a mobile, then call your number to check incoming calls. In the portal, the number's status dot in **Voice → Line Manager** should no longer be red.

### Star codes on a FRITZ!Box

The FRITZ!Box uses star codes of its own. To use a Click2Call code, put `*#` in front. For example, dial `*#*55` for voicemail, or `*#*78` to turn on do not disturb. See [Star codes](https://www.click2call.com.au/help/star-codes) for the full list.

### Avoid two answering machines

If the FRITZ!Box answering machine is turned on, it can answer before Click2Call voicemail does. Callers then leave messages in two places. Use one or the other: Click2Call voicemail emails messages to you and keeps working when your internet is down. See [Setting up voicemail](https://www.click2call.com.au/help/how-to-set-up-voicemail).

### Troubleshooting

- **No green light:** check the number is in the 61 format and the line password matches Line Manager exactly. Then check no other phone or app is using the same number and password.
- **Calls drop or audio is one-way:** see [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio). Don't forward ports to the FRITZ!Box for phone calls; Click2Call doesn't need it.
- **Outgoing calls fail with a strange tone:** check prefixing is set to None and dial the full number.
- **Internet drops take the phone with it:** turn on **Forward when Offline** so calls reach your mobile. See [Keeping calls coming in during an outage](https://www.click2call.com.au/help/calls-during-power-or-internet-outage).

For a device with no step-by-step guide, use the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx). For other phones, see [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Programming Phone Keys (BLF, Speed Dial, Pickup and More)

Source: https://www.click2call.com.au/help/programming-phone-keys

When you add a desk phone under Voice → Phones, you can also decide what each programmable key on the phone does — a second line, a busy lamp for a colleague, a speed dial, call pickup and more. The settings are pushed to the phone automatically, so you never touch the phone's own menus.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Which phones does this work for?

Any phone added under **Voice → Phones** — Alcatel-Lucent, Cisco, Fanvil, [FlyingVoice](https://www.click2call.com.au/help/flyingvoice-phones), Grandstream, [Panasonic](https://www.click2call.com.au/help/panasonic-sip-phones), Polycom, Yealink and Yeastar models. The portal lists every supported model when you choose the manufacturer.

### Step 1: choose which numbers the phone uses (Accounts)

In the **Accounts** section, pick a number or extension for **Account 1**. Add more under Account 2, 3 and so on if the phone should handle several numbers. Each account is a separate line the phone can make and receive calls on.

### Step 2: set up each key (DSS Keys)

Below the accounts is the **DSS Keys** section, with one row per key (Key 01, Key 02 and so on). For each key choose the **type**, the **account** it belongs to, then either pick a **Number** from the list or type one under **or value**, and add a **Label** to show on the phone's screen.

| Key type | What it does |
| Phone Line | Another line appearance for one of the phone's accounts |
| BLF | Lights up when a colleague's line is busy or ringing. Press it to call them, or to pick up their ringing call |
| Speed Dial | Calls a saved number with one press |
| Mailbox Monitoring | Lights up when a voicemail box has new messages |
| Voice Mail | Opens your voicemail |
| Pickup / Group Pickup | Answers a call ringing on another phone, or anywhere in your pickup group |
| Call Park | Parks the current call so someone else can pick it up |
| Intercom | Calls a colleague's phone, which answers on speaker |
| Conference / Transfer / Hold / Forward | One-press call controls |
| Do not Disturb | Turns DND on and off |
| Start Manual Recording / Pause Recording / Resume Recording | Controls recording on the current call |
| Hot Desk Login / Hot Desk Logout | Signs a user in or out of a shared phone |
| Multicast Paging | Broadcasts an announcement to a group of phones. To set up a page that starts when someone dials an extension, see group calls and paging |
| DTMF | Sends a set of keypad digits during a call |

### Step 3: save and push it to the phone

Click **Add Phone** (or save the phone's settings if you're editing it). To apply changes straight away, tick **Send a reboot request to the handset to force a provisioning update**. Otherwise the phone picks them up at its next scheduled check, which you can set with **Reboot request to phone** (never, daily, weekly or monthly at 2 am).

### Other handy settings on the same page

- **Transport** — leave on **TLS (recommended)**.
- **Web Admin Password / Web User Password** — set your own; they default to admin and user if left blank.
- **Call Waiting** and **Call Waiting Tones** — whether a second call can come in while you're on one.
- **DSS Key Transfer Mode** — what the phone does when you press a BLF key during a call: blind transfer, attended transfer, or a new call.
- **Remote Phonebook** — shows your internal extensions and [external contacts](https://www.click2call.com.au/help/how-to-set-up-speed-dials) in the phone's directory. Tip: a line or extension with "Virtual" in its name won't appear in the phonebook.
- **Hot Desk Facility** — lets different people log in to the same phone.

## Setting Up Grandstream Desk Phones

Source: https://www.click2call.com.au/help/grandstream-desk-phones

Click2Call can set up most Grandstream desk, cordless and conference phones for you — GRP, GXP, GXV, GHP, DP and WP models. You add the phone in the portal, point the phone at Click2Call's provisioning server, and it configures itself.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Step 1: add the phone in the portal

#### Open the Phones page

Log in to the portal and go to **Voice → Phones → Add a new phone**.

#### Choose the model

Set **Phone Manufacturer** to **Grandstream** and pick your model under **Phone Type**.

#### Fill in the details

Enter the phone's **MAC Address** (on a sticker on the back of the phone or on its box), a **Description** so you can recognise it, and choose the number for **Account 1**. Leave **Transport** on **TLS (recommended)**. Set up any extra keys — see [Programming Phone Keys](https://www.click2call.com.au/help/programming-phone-keys). Click **Add Phone**.

### Step 2: point the phone at Click2Call

#### Find the phone's IP address

On the phone, open the menu and look under **Status** or **Network** for its IP address.

#### Log in to the phone

On a computer on the same network, type that IP address into a browser and log in as **admin** (the default password is admin, or the one printed on the phone). Use Firefox, Edge or Safari — some GXP firmware won't let Chrome log in.

#### Set the provisioning server

Go to **Maintenance → Upgrade and Provisioning**:

- **Config Upgrade Via:** HTTPS, **Config Server Path:** gs.securevoip.nz
- **Firmware Upgrade Via:** HTTPS, **Firmware Server Path:** gs.securevoip.nz
- **Allow DHCP Option 43 and Option 66 to Override Server:** No

The portal shows the same server address on the phone's settings page, so you can copy it from there.

#### Provision

Save, then click **Provision** at the top of the page. The phone downloads its settings and any firmware it needs. A firmware update can take several minutes and several restarts — don't unplug it.

To change a setting later, edit the phone in **Voice → Phones** and restart it. Extra phone settings go in its **Custom Configuration** box, for example to [play a different ringtone for internal calls](https://www.click2call.com.au/help/distinctive-ring-internal-calls).

### Older GXP phones that won't provision

Older GXP phones need up-to-date firmware before they can provision, and the update has to be done in stages. Check the current firmware on the phone's **Status** page, then go to **Maintenance → Upgrade and Provisioning**, set **Firmware Upgrade via** to **HTTP** (not HTTPS) and use the path for your version:

| Firmware below 1.0.7 | gs.securevoip.nz/107 |
| Firmware 1.0.7 | gs.securevoip.nz/108 |
| Firmware 1.0.8 | gs.securevoip.nz/109 |
| Firmware 1.0.9 | gs.securevoip.nz |

Save and restart after each step, and repeat until the phone is on the latest firmware (1.0.11 or later). Then set **Firmware Upgrade via** back to **HTTPS** and follow Step 2 above.

## Connecting an Analogue Phone or Fax with a Grandstream HT801 / HT802

Source: https://www.click2call.com.au/help/grandstream-ht801-ht802

A Grandstream HT801 or HT802 (an analogue telephone adaptor, or ATA) lets you plug an ordinary home or office phone — or a fax machine — into Click2Call. Adding the adaptor in the portal isn't enough on its own: you also log in to the adaptor once and point it at Click2Call (Steps 2–4). After that, Click2Call configures it for you.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Before you start

The HT801 has one phone port and the HT802 has two. For four or eight ports, use a [Yeastar TA400 or TA800](https://www.click2call.com.au/help/yeastar-ta-adaptors). Each port takes one ordinary phone, cordless base or fax machine, and can have its own number. The adaptor also has a network port that plugs into your router. You need the adaptor powered on, a phone to plug in, and a computer on the same network.

Typical uses: a cordless phone at a front counter, a phone in a shed or workshop where a desk phone would get knocked about, or an existing fax machine. If you're buying new for an office, IP desk phones give you line keys and BLF lamps that an adaptor can't. See [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

### Step 1: add the adaptor in the portal

Go to **Voice → Phones → Add a new phone** and set:

- **Phone Manufacturer:** Grandstream
- **Phone Type:** Grandstream HT801 (one phone port) or HT802 (two ports) — or your HT81x model
- **MAC Address:** from the sticker on the bottom of the adaptor
- **Description:** a name you'll recognise, e.g. Reception fax
- **Account 1** (and **Account 2** on an HT802): the number for each phone port
- **Call Waiting:** Disabled if a fax machine is connected

Click **Add Phone**. In **Voice → Line Manager** the number will still show **Not Registered** at this point. That's expected: the adaptor doesn't know about Click2Call until you finish Step 4.

Turning call waiting off matters for fax and answering machines. The beep of a second call can break a fax part-way through. For people, call waiting is usually handy, so leave it on for a port used by staff. It can also be turned off for the number itself: see [call waiting, intercom and caller ID options](https://www.click2call.com.au/help/call-waiting-intercom-and-caller-id-options).

### Step 2: find the adaptor's IP address

If the adaptor has been used before, was set up by another provider, or you can't log in to it, factory-reset it first: hold the **Reset** button on the back for about 10 seconds with a paperclip. Plug a phone into the **Phone** port and the adaptor into your router. Lift the handset and dial `***02` — a voice reads out the adaptor's IP address.

### Step 3: log in and set the provisioning server

On a computer on the same network, enter the IP address in a browser and log in as **admin** (default password **admin**, or the password printed on the bottom of the adaptor). Go to the **Upgrade** section:

- **Firmware** tab: Firmware Upgrade via HTTPS, Firmware Server Path `gs.securevoip.nz`
- **Config File** tab: Config Upgrade via HTTPS, Config Server Path `gs.securevoip.nz`
- **Provision** tab: untick **Allow DHCP Option 43 or 66 or 160 to Override Server**

On older HT801/HT802 firmware the same settings are under **Advanced Settings** instead of separate tabs.

Unticking the DHCP option stops your router sending the adaptor to a different provisioning server, which can happen with routers supplied by other providers.

### Step 4: save and restart

Click **Save and Apply**, then **Reboot** if the adaptor doesn't restart by itself. It downloads its settings from Click2Call and the phone port is ready to use. Lift the handset and check for dial tone, then make a test call.

### Step 5: test both ways

- Call the port's number from a mobile and check the phone rings.
- Call out to a mobile and a landline, dialling the full number with the area code.
- Dial `*55` to reach voicemail and check keypad presses work.
- In **Voice → Line Manager**, the number's status dot should no longer be red. Click it to see the adaptor's **IP Address** and **Last Registered** time.

### Using a fax machine

Fax over the internet uses T.38, which resends lost data. Most faxes go through, but it isn't as reliable as a copper line, and fax-machine-to-fax-machine skips the retries of the email gateway. If you can, use [Faxmail](https://www.click2call.com.au/help/faxmail) to send and receive faxes by email instead. If you keep the machine, send in black and white, and set it to a standard speed if it lets you.

### Making changes later

Edit the adaptor in **Voice → Phones** and save. Tick **Send a reboot request to the handset to force a provisioning update** to apply the change straight away.

### Troubleshooting

- **No dial tone:** check the phone is in the **Phone** port, not the network port, and that the adaptor has finished restarting.
- **Can't log in:** newer adaptors use the password printed on the bottom, not admin. If neither works, someone has changed the password: factory-reset the adaptor (Step 2), which puts the original password back, then carry on from Step 3.
- **Calls go silent or audio is one-way:** usually the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Still Not Registered:** check you've done Step 3 on the adaptor itself, and that the MAC address in the portal matches the sticker exactly. Then edit the adaptor in **Voice → Phones**, tick **Send a reboot request to the handset** and save.

Don't connect a back-to-base alarm to the adaptor: alarm diallers send tones that internet calls can't always carry reliably. For devices without a guide, see [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx).

## Setting Up Polycom VVX Phones

Source: https://www.click2call.com.au/help/polycom-vvx-phones

Click2Call can set up Polycom VVX phones (VVX 101 to VVX 601) for you. Add the phone in the portal, point it at Click2Call's provisioning server, and it configures itself.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What you need

You need the phone connected to your network and powered (by its power adaptor or a PoE switch), a computer on the same network, and about 15 minutes. If the phone is on very old firmware, allow extra time for updates.

Once provisioned, the phone gets everything from the portal: its numbers and line keys, including BLF lamps. You make later changes in **Voice → Phones**, not on the phone.

### Step 1: add the phone in the portal

Go to **Voice → Phones → Add a new phone**, set **Phone Manufacturer** to **Polycom**, pick your VVX model, and enter the **MAC Address** (on the back of the phone, on the box, or in the phone's menu under Network settings), a **Description** and the number for **Account 1**. Set up any extra keys (see [Programming Phone Keys](https://www.click2call.com.au/help/programming-phone-keys)) and click **Add Phone**.

Example: on a VVX 411 at reception, Account 1 is the main number, and the spare keys are BLF keys for each staff extension plus a **Call Park** key. Reception can see who is free, and park a call for someone to pick up from any phone. See [Call parking, pickup and transfers](https://www.click2call.com.au/help/call-parking-pickup-transfers).

### Step 2: factory-reset the phone (recommended)

Start from factory settings so old configuration can't interfere. This matters most for second-hand phones or phones moved from another provider. In the phone's web interface (Step 3 explains how to log in), go to **Utilities → Global Settings** and click **Restore**.

### Step 3: log in to the phone's web interface

#### Find the IP address

Press **Home → Settings → Status → Network → TCP/IP Parameters**. The address is next to **IPv4 Addr**.

#### Change the admin password if asked

After a reset the phone may not let you log in with the default password **456**. On the phone, go to **Settings → Advanced**, enter 456, then **Administration Settings → Change Admin Password** and set a new one.

#### Log in

On a computer on the same network, enter the IP address in a browser and log in as **Admin** with that password. On newer firmware the browser may warn about the phone's security certificate. That's expected for a phone on your own network, so continue to the page.

### Step 4: set the provisioning server

Go to **Settings → Provisioning Server** and set:

- **Server Type:** HTTPS
- **Server Address:** polycom.securevoip.nz

Click **Save**. The phone downloads its settings from Click2Call and restarts. It may restart more than once if it also downloads firmware. Don't unplug it while it does.

### Step 5: check it worked

- Your number or label shows next to the first line key.
- In **Voice → Line Manager**, the number's status dot is no longer red.
- Call the phone from a mobile, then call a mobile from the phone. Check the audio both ways.
- Dial `*55` to reach your voicemail and check the keypad works in the menu.

### Old firmware

Phones on firmware 3.3 or older can't use web provisioning. Update the firmware first under **Utilities → Software Upgrade → Check for Update**; some older models need two updates to reach version 4.1.1 or later. The current version is usually shown on the home page of the phone's web interface.

### Making changes later

Edit the phone in **Voice → Phones** and save. Tick **Send a reboot request to the handset to force a provisioning update** to apply it now. Otherwise the phone picks up changes at its next scheduled check. Changes made in the phone's own web page can be overwritten by the next update, so make them in the portal.

### Handset volume

Polycom phones normally reset the handset volume after every call. Phones set up through Click2Call keep the volume you choose.

### Troubleshooting

- **The phone never picks up its settings:** check the MAC address in the portal matches the phone, and that **Server Type** is HTTPS.
- **It registers but audio is one-way, or calls drop:** see [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).
- **Your model isn't listed:** use the [SIP settings for desk phones and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx), or contact support with the model.

For other brands and apps, see [Which phones can I use?](https://www.click2call.com.au/help/which-phones-can-i-use)

## Cisco SPA Phones and SPA112 / SPA122 Adapters

Source: https://www.click2call.com.au/help/cisco-spa-phones

Older Cisco SPA phones (SPA301 to SPA525G) and the SPA112 and SPA122 phone adaptors still work with Click2Call, and the portal can configure them for you. Cisco no longer updates these devices, so read the security note before you start.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Before you start: security

Cisco stopped releasing updates for the SPA range years ago, and they have known security weaknesses. Keep them behind your router — never make them reachable from the internet, and don't forward ports to them. If you're buying new equipment, choose a supported model instead, such as a Grandstream HT801 or HT802 adaptor ([Connecting an Analogue Phone or Fax with a Grandstream HT801 / HT802](https://www.click2call.com.au/help/grandstream-ht801-ht802)).

### Step 1: add the device in the portal

Go to **Voice → Phones → Add a new phone**, set **Phone Manufacturer** to **Cisco**, pick your model, and enter the **MAC Address** (on the back of the device, in the phone's menu, or in its web interface), a **Description** and the number for **Account 1**.

On SPA phones, every account you want active needs its own **Phone Line** key. Use spare keys for BLF, speed dials and so on (see [Programming Phone Keys](https://www.click2call.com.au/help/programming-phone-keys)). Click **Add Phone**.

### Step 2: copy your Profile Rule

The phone's settings page in the portal shows **Provision Enable: Yes** and a **Profile Rule** — a web address starting http://cisco.securevoip.nz/ followed by a long code. The code is unique to your account and protects your configuration, so copy it from the portal rather than typing it.

### Step 3: factory-reset the device

On a phone, use the menu key and scroll to **Factory Reset**. On an SPA112/122 adaptor, use the reset option in its web interface.

### Step 4: enter the Profile Rule on the device

#### Log in

Find the IP address — on SPA504G: menu option 9, **Network → Current IP**; on SPA525G: **Settings → Status → Network Status**; on an SPA112/122, plug in a phone and dial `****` then `110#`. Enter the address in a browser and log in as **admin** (default password admin). Choose **admin** / **advanced** to see all settings.

#### Set provisioning

Open **Voice → Provisioning** and set:

- **Provision Enable:** Yes
- **Profile Rule:** the address you copied from the portal
- **Resync Periodic:** 60 (makes the first update quicker; Click2Call sets it back to an hour afterwards)

Click **Submit All Changes**. The device downloads its settings within about a minute — restart it if it doesn't.

### Adaptors set up manually, without the portal

If an SPA112 or SPA122 was configured by hand, it needs a certificate before it can use TLS, because its built-in certificate list is out of date. Under **Voice → Provisioning → CA Settings**, set **Custom CA URL** to http://www.securevoip.nz/sip.securevoip.nz-rootca-2023.pem, save and restart. Devices set up through the portal don't need this.

## Connecting Your Own PBX with a SIP Trunk

Source: https://www.click2call.com.au/help/sip-trunk-pbx-setup

If you already have a PBX — 3CX, FreePBX, Asterisk or another SIP-capable system — you can keep it and use Click2Call for your phone numbers and calls. One registration from your PBX carries every number on the account. This guide sets that up.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Which connection type should I use?

Connection types are set on the **Voice → Profiles** page, in the **Connection Type** list.

- **Registered SIP Trunk** — your PBX logs in once, with one of your numbers (the pilot number), and every other number on the profile is delivered over that login. Right for most PBXs.
- **SIP Peering (Direct IP)** — no login: Click2Call and your PBX trust each other by IP address. Needs a static public IP. Suits larger installations that route many numbers.
- **IAX2 Registration** — for Asterisk-based systems that prefer the IAX2 protocol.

If you're not sure, use **Registered SIP Trunk**.

### How do I set up a Registered SIP Trunk?

#### 1. Decide whether to use the Default profile or a new one

Every number on the Default profile will route to your PBX once you change it. If some numbers should stay on Click2Call's apps and phones, click **Create New Profile** and set up the trunk on the new profile instead.

#### 2. Set the connection type

On **Voice → Profiles**, set **Connection Type** to **Registered SIP Trunk** and choose your **pilot number** — usually your main number. This is the number your PBX will log in with.

#### 3. Save the profile

Click **Save 'Default' Profile** (or save the new profile). If you created a new profile, go to **Voice → Line Manager** and choose that profile in the **Profile** column for each number that should go to the PBX.

#### 4. Set a line password on the pilot number

In **Voice → Line Manager**, type a password into the Password box on the pilot number's row and click **Save Changes**. This is the password your PBX uses — not your portal login.

#### 5. Register your PBX

Create a SIP trunk on your PBX with:

- Username / authentication ID: the pilot number exactly as shown in Line Manager, e.g. 61370500989
- Password: the line password from step 4
- Registrar / proxy: sip.click2call.com.au
- Port: 5060 (UDP or TCP), 50600 as an alternative, or 5061 for TLS

#### 6. Check it's online

In **Voice → Line Manager** the pilot number's status turns online, and the line page shows **Last Registered** with your PBX's IP address. Make a test call in and out.

### How are my other numbers delivered?

Every number on the profile now behaves as a direct-dial (DDI) number. Calls arrive over the trunk with the dialled number in the SIP request, so your PBX can route each number to the right extension, queue or menu. Numbers you add to the account later are routed to the trunk automatically.

### Caller ID from your PBX

Over a Registered SIP Trunk, your PBX can present any number on your Click2Call account as the caller ID — set it per extension or per route in the PBX. You don't need to register each number separately.

### Limiting simultaneous calls

The **Limit Channels** setting on the profile caps how many calls the trunk can carry at once (No limit, 1 or 2 channels). It can only lower the cap: the most calls the trunk can carry at once is the number of channels on your account (2 included with a SIP Trunk, plus any you add at $3 + GST a month each). Leave it on **No limit** unless you want a lower cap.

### What does a SIP trunk cost?

Changing the connection type does **not** change your billing. To get SIP trunk pricing, change the pilot number's line plan to **SIP Trunk** yourself in **Account → Plan → Line Plans**. The SIP Trunk plan is $50 per month ex GST and includes 500 outbound minutes, free incoming calls to local numbers and 2 channels (2 calls at once). Add more channels in the portal for $3 + GST a month each; there is no upper limit, so one trunk can carry 20 or more calls at once. If you're unsure which plan your other numbers should be on, contact support and we'll check for you.

### Troubleshooting

If the PBX won't register, or calls connect with no audio, see [SIP Settings for Desk Phones, Adapters and PBX Systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx) and [Fixing One-Way Audio and Dropped Registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio). Don't forward ports 5060 or 5061 to your PBX — see [Stopping Ghost and Spam Calls](https://www.click2call.com.au/help/ghost-and-spam-calls).

## Connecting Asterisk or FreePBX (PJSIP)

Source: https://www.click2call.com.au/help/asterisk-freepbx-pjsip

Asterisk and systems built on it (FreePBX, Issabel and similar) connect to Click2Call as a Registered SIP Trunk using the PJSIP channel driver. Set up the trunk in the portal first — see [Connecting Your Own PBX with a SIP Trunk](https://www.click2call.com.au/help/sip-trunk-pbx-setup) — then add the configuration below.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Before you start

You need your pilot number exactly as shown in **Voice → Line Manager** (e.g. 61370500989) and the line password set on that row. In the examples, replace PILOTNUMBER and LINEPASSWORD with yours.

On the Click2Call side, the profile's **Connection Type** in **Voice → Profiles** must be **Registered SIP Trunk**, with your pilot number chosen. Every number on that profile is then delivered over the one registration. If some numbers should stay on Click2Call's apps and desk phones, put the trunk on a new profile instead of the Default one. The [SIP trunk guide](https://www.click2call.com.au/help/sip-trunk-pbx-setup) covers this, and the SIP Trunk line plan.

Use a long, random line password. A PBX with a weak password is the most common target for toll fraud. See [Protecting your account from toll fraud](https://www.click2call.com.au/help/toll-fraud-protection).

### Example: pjsip.conf over UDP

```
[transport-udp]
type=transport
protocol=udp
bind=0.0.0.0

[click2call-reg]
type=registration
outbound_auth=click2call-auth
server_uri=sip:sip.click2call.com.au
client_uri=sip:PILOTNUMBER@sip.click2call.com.au
retry_interval=60

[click2call-auth]
type=auth
auth_type=userpass
username=PILOTNUMBER
password=LINEPASSWORD

[click2call]
type=aor
contact=sip:sip.click2call.com.au:5060

[click2call]
type=endpoint
context=from-external
disallow=all
allow=g722,alaw,ulaw
outbound_auth=click2call-auth
aors=click2call
from_user=PILOTNUMBER

[click2call]
type=identify
endpoint=click2call
match=sip.click2call.com.au
```

What each section does:

- **transport** opens the port Asterisk uses to talk to Click2Call.
- **registration** logs your PBX in with the pilot number, so calls to your numbers are sent to it. `retry_interval` makes it try again every 60 seconds if a registration fails.
- **auth** holds the pilot number and line password. Both the registration and outgoing calls use it.
- **aor** tells Asterisk where to send outgoing calls.
- **endpoint** sets the codecs and the dialplan context that incoming calls land in (`from-external` here).
- **identify** matches incoming calls from Click2Call to this endpoint, so they aren't rejected as unknown.

If the PBX can't use TLS and calls lose audio, use port 50600 instead of 5060 in the aor contact and the registration's server_uri (for example `sip:sip.click2call.com.au:50600`). Routers don't treat 50600 as a SIP port, so they leave it alone.

### Example: pjsip.conf over TLS (recommended)

Use a TLS transport and port 5061, and point the registration and endpoint at it. Everything else is the same as the UDP example.

```
[transport-tls]
type=transport
protocol=tls
bind=0.0.0.0:5061
method=tlsv1_2

[click2call-reg]
type=registration
transport=transport-tls
server_uri=sip:sip.click2call.com.au:5061;transport=tls
client_uri=sip:PILOTNUMBER@sip.click2call.com.au
outbound_auth=click2call-auth
retry_interval=60

[click2call]
type=aor
contact=sip:sip.click2call.com.au:5061;transport=tls

; and in the [click2call] endpoint section add:
; transport=transport-tls
```

TLS encrypts the call set-up, so office routers can't rewrite it. That avoids the most common cause of one-way audio and dropped registrations.

### Incoming calls: routing your numbers

Every number on the trunk's profile arrives as a direct-dial (DDI) number, with the dialled number in the SIP request. Asterisk sees it as `${EXTEN}` in the `from-external` context. Log one test call first to see the exact format that arrives, then match on it:

```
[from-external]
exten => _X.,1,NoOp(Call to ${EXTEN} from ${CALLERID(num)})
same => n,Dial(PJSIP/100,30)
same => n,Hangup()
```

Replace the catch-all with one pattern per number when you want each number to reach a different extension, queue or menu. Numbers you add to the Click2Call account later are routed to the trunk automatically.

### Outgoing calls

Send calls out through the endpoint, dialling Australian numbers in the normal national format:

```
exten => _0X.,1,Set(CALLERID(num)=YOUR_CLICK2CALL_NUMBER)
same => n,Dial(PJSIP/${EXTEN}@click2call,60)
```

Over a registered trunk, the PBX can present any number on your Click2Call account as caller ID, per extension or per route. You don't need to register each number separately.

### FreePBX

In FreePBX, go to **Connectivity → Trunks → Add Trunk → Add SIP (chan_pjsip) Trunk** and enter the same values: username and authentication username = pilot number, secret = line password, SIP server = `sip.click2call.com.au`, port 5060 (or 5061 with TLS), registration = Send. Codecs: G.722, then G.711 A-law, then G.711 µ-law. Set your inbound routes against the DDI numbers.

- **pjsip Settings tab:** set **Authentication** to Outbound and **Registration** to Send. Choose the TLS transport if you've set one up in the SIP settings.
- **Inbound routes:** in **Connectivity → Inbound Routes**, add one route per number with its DID, and choose the extension, ring group or IVR it should reach. A route with no DID catches anything else.
- **Outbound routes:** in **Connectivity → Outbound Routes**, add the Click2Call trunk and set the route's caller ID to one of your Click2Call numbers.

Issabel and other Asterisk-based systems use the same values in their own trunk screens.

### Checking the trunk

From the Asterisk console:

```
asterisk -rx "pjsip show registrations"
asterisk -rx "pjsip show endpoints"
```

The registration should show as Registered. In the portal, the pilot number's status in **Voice → Line Manager** turns online, and the line's page shows **Last Registered** with your PBX's public IP address. Then make a test call in and out.

- **Rejected (401 or 403):** the username or line password is wrong, or no password is set on the pilot number.
- **Registers, but incoming calls fail:** check the identify section matches, and that the context exists in your dialplan.
- **Calls connect with no audio:** usually the router. See [Fixing one-way audio and dropped registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

You don't need to forward ports 5060 or 5061 to the PBX. If your firewall blocks outbound traffic, allow the PBX to reach `sip.click2call.com.au` (52.63.154.234) on the ports above. Call audio uses UDP to the same address.

### Notes

- Use a packet time (ptime) of 20 ms; 10 ms isn't supported.
- Keypad tones: use RFC 2833 (the PJSIP default, `dtmf_mode=rfc4733). See [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working).
- To present a different number on your account as caller ID, set it in the outbound route or with CALLERID(num)` in the dialplan.
- Click2Call also supports IAX2 Registration for Asterisk; choose it under **Voice → Profiles** if you prefer IAX2 to SIP. IAX2 uses one port for signalling and audio, which can make firewalls simpler.
- The profile's **Limit Channels** setting caps how many calls the trunk carries at once. Leave it on No limit unless you want a cap.

## Connecting 3CX

Source: https://www.click2call.com.au/help/3cx-sip-trunk

3CX connects to Click2Call as a Registered SIP Trunk. These steps are for 3CX version 20 and later.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Step 1: set up the trunk in the Click2Call portal

#### Use a separate profile if some numbers should stay on Click2Call

On **Voice → Profiles**, numbers on the Default profile will all route to 3CX once you change it. If any should stay on Click2Call's apps or phones, click **Create New Profile** and use that for 3CX.

#### Set the connection type and number format

Set **Connection Type** to **Registered SIP Trunk** and choose your pilot number (usually your main number). Set the number format to **+E.164 Format (+CountryCode Number)** — 3CX v20 expects numbers like +61370500989. Save the profile.

#### Set the pilot number's line password

In **Voice → Line Manager**, type a password into the Password box on the pilot number's row and click **Save Changes**.

### Step 2: add the trunk in 3CX

#### 1. Open trunk settings

Log in to the 3CX admin console and go to **Voice & Chat → Add Trunk**.

#### 2. Choose a provider template

3CX v20 doesn't offer a generic trunk. Choose **Australia** and any provider template, then replace its server details with Click2Call's in the next step.

#### 3. Enter the trunk details

- Name: anything, e.g. Click2Call
- Main Trunk Number: your pilot number in +E.164, e.g. +61370500989
- Authentication ID (SIP User ID): the pilot number exactly as shown in Line Manager, without the + (e.g. 61370500989)
- Authentication Password: the line password from Line Manager
- Registrar / Server: sip.click2call.com.au, port 5060

#### 4. Add your other numbers

On the **DIDs** tab, add each of your other Click2Call numbers in +E.164 format (e.g. +61370500990). Route them to extensions as you normally would in 3CX.

#### 5. Set codec priority

On the **Options** tab, put **G.722** first, then **G.711 A-law**, then **G.711 U-law**.

#### 6. Pass the original caller ID on forwarded calls (recommended)

Still on **Options**, open **Caller ID Control** and set the **P-Asserted-Identity Display Name** to **OriginatorCallerID**, so forwarded calls show the original caller's number.

#### 7. Save and check

Click **Save**, wait a few seconds and refresh **Voice & Chat**. A green icon next to the trunk means it has registered. Make a test call in and out.

### If the trunk won't register

Check the Authentication ID has no + and matches Line Manager exactly, and that the password is the line password, not your portal login. For network problems see [Fixing One-Way Audio and Dropped Registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio).

## SIP Settings for Desk Phones, Adapters and PBX Systems

Source: https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx

Any SIP-compatible desk phone, analogue adapter or PBX can connect to Click2Call. Use the settings below for any device we don't have a step-by-step guide for. Devices set up by hand that do have one include the [FRITZ!Box phone port](https://www.click2call.com.au/help/fritzbox-phone-port) and [Gigaset cordless IP phones](https://www.click2call.com.au/help/gigaset-ip-phones). The device must support SIP version 2.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What settings do I enter?

| Setting | What to enter |
| Username / User ID / Login | Your number exactly as shown in Voice → Line Manager, e.g. 61370500989 (no +, no leading 0). For an extension, use its Login from the User Extensions table. |
| Authentication name | Same as the username |
| Password | The line password from the Password box on that number's row in Voice → Line Manager — not your portal login. New numbers have no password until you set one and click Save Changes. |
| SIP server / Proxy / Domain / Registrar | sip.click2call.com.au |
| Outbound proxy | sip.click2call.com.au (or leave blank if your device doesn't need one) |
| Transport | TLS (recommended), TCP or UDP |
| Port | 5060 for UDP or TCP · 50600 as an alternative to 5060 · 5061 for TLS |
| DTMF (keypad tones) | RFC 2833 (sometimes called AVT or out-of-band). SIP INFO also works. |
| Voice codecs | G.722 (best quality), G.711 A-law, G.711 µ-law, G.729 |
| Packet time (ptime) | 20 ms. 10 ms is not supported. |
| STUN server | Not required |

#### Why TLS is recommended

TLS encrypts the call setup between your device and Click2Call. Routers can't read or rewrite encrypted traffic, so TLS avoids the most common cause of one-way audio and failed registrations (a router feature called SIP ALG — see [Fixing One-Way Audio and Dropped Registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio)). If your device can't use TLS, try port 50600 instead of 5060: routers don't recognise it as a SIP port, which has a similar effect.

#### Where the port goes

Most devices take the port on the end of the server address, e.g. sip.click2call.com.au:50600. Some have a separate Port field. Enter Click2Call's port there, not your device's own local SIP port. A browser app connects differently, over a secure WebSocket: see [browser calling with WebRTC](https://www.click2call.com.au/help/webrtc-sip-over-websocket).

### Do I need firewall rules?

Usually not. Click2Call handles devices behind NAT and most firewalls, and you should never need to forward ports 5060 or 5061 to your phone or PBX. If your firewall blocks outbound traffic by default, allow your devices to reach sip.click2call.com.au (52.63.154.234) on the ports above. Call audio uses UDP to the same address.

### Can I encrypt the audio too? (Secure RTP)

TLS encrypts the call setup; Secure RTP (SRTP) encrypts the voice itself. To require it on a line: Voice → Line Manager → click the number → Other Settings → Voice Quality & Codecs → turn on Secure Encrypted RTP → Save. Only do this if your device is set up for SRTP — calls will fail otherwise. The same page lets you force a particular transport or restrict codecs. Leave codecs alone unless you have a reason; the defaults suit nearly everyone.

### Registration, peering or IAX2 — which connection type?

Each line's connection type is set in Voice → Profiles.

- **SIP Registration** (the default): your phone or PBX logs in with the username and password above. Right for almost everyone.
- **SIP Peering (Direct IP)**: your PBX and Click2Call trust each other by IP address instead of a login. Needs a static public IP. Useful for PBXs that route many numbers.
- **IAX2**: for Asterisk-based systems (FreePBX and similar). Uses one port for signalling and audio, which can make firewalls simpler and uses less bandwidth per call.

Not sure which you need? Use SIP Registration.

### Still not registering?

See [Setting Up a Softphone and Fixing Registration Problems](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting) for the checklist, and [Fixing One-Way Audio and Dropped Registrations](https://www.click2call.com.au/help/sip-alg-one-way-audio) if calls connect but audio fails.

## Fixing One-Way Audio and Dropped Registrations (SIP ALG and NAT)

Source: https://www.click2call.com.au/help/sip-alg-one-way-audio

If calls connect but you can't hear the other person (or they can't hear you), if incoming calls ring but go silent when answered, or if your phone keeps dropping its registration, the cause is almost always your router — specifically a feature called SIP ALG. This guide explains the fix.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What is SIP ALG and why does it cause problems?

SIP ALG (Application Layer Gateway) is a router feature meant to help phone calls get through NAT. There is no standard for it, so many routers rewrite the call setup messages incorrectly. The result is one-way audio, silence on answered calls, or phones that stop registering. It is often intermittent and clears for a while after a router restart, which makes it hard to pin down. Every VoIP provider recommends turning it off.

NAT is how your router shares one public internet address between every device in the office. A phone call needs the audio to find its way back to the right phone. When SIP ALG rewrites the addresses in the call set-up wrongly, the audio is sent to the wrong place, so one or both of you hear nothing.

### Is it my router? A quick test

| What you see | Likely cause |
| Calls connect, but one person hears nothing | SIP ALG or a firewall blocking audio |
| Incoming calls ring, then go silent when answered | SIP ALG |
| Calls drop after exactly 30 seconds or so | SIP ALG or a firewall |
| Phone shows registered, but incoming calls stop after a while | NAT timeout (Fix 3) |
| Works for a while after a router restart, then fails again | SIP ALG |
| Choppy or robotic audio, but both people can hear | Your connection, not SIP ALG. See call quality |

To confirm it, take the router out of the picture:

- Put the Click2Call app on a mobile on mobile data (Wi-Fi off) and make the same call. If it works there, the office router is the cause.
- Or sign in to the [Web Phone](https://www.click2call.com.au/help/web-phone) on a computer in the office. It uses secure web connections and a relay, so SIP ALG can't touch it. If the Web Phone works and the desk phone doesn't, it's the router.

### Fix 1: switch your phone to TLS (no router access needed)

TLS encrypts the call setup, so the router can't interfere with it. On your phone or PBX set:

- Server / proxy: `sip.click2call.com.au`
- Transport: TLS
- Port: 5061

If your device doesn't support TLS, use port 50600 instead of 5060 (`sip.click2call.com.au:50600`). Routers don't treat 50600 as a SIP port, so they leave it alone.

Desk phones added in the portal under **Voice → Phones** use TLS by default. For phones you set up by hand, see [SIP settings for desk phones, adapters and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx). Make sure the transport and port match: TLS on 5061, TCP or UDP on 5060 or 50600. A mismatch shows as a registration error, not one-way audio.

This is the fix we recommend first, because it works even when the router is supplied by your internet provider and you can't change its settings.

### Fix 2: turn off SIP ALG on your router

Look in your router's settings under Advanced, WAN, NAT, Firewall or VoIP for "SIP ALG", "SIP Helper", "SIP Transformations" or "SIP passthrough", and turn it off. Restart the router and your phones afterwards. The exact steps depend on your router. Your router's manual or manufacturer can tell you where the setting is. If you can't change the router, use Fix 1.

Where it usually lives on some common brands (menus vary by model and firmware):

| Router | Where to look |
| TP-Link | Advanced → NAT Forwarding → ALG → untick SIP ALG |
| Netgear | Advanced → Setup → WAN Setup → tick Disable SIP ALG |
| MikroTik | IP → Firewall → Service Ports → disable sip |
| DrayTek | Often only from the command line: sys sip_alg 0, then restart |

If you have two routers, for example an internet provider's modem plus your own router or firewall, check both. Some routers have no switch for SIP ALG at all. Use Fix 1 for those.

### Fix 3: phones that keep dropping registration (NAT timeout)

Some routers forget a phone's connection after a short idle time, so incoming calls can't find it. If your router lets you set a UDP NAT timeout, set it to 60 seconds or more. Otherwise, set the phone's registration expiry (often "Registration Timeout" or "Expires") to 60 seconds so it checks in every minute and keeps the connection open. TLS and TCP also avoid this, because they hold the connection open.

You can see this in the portal. In **Voice → Line Manager**, click the number. The status panel shows the **IP Address** and **Last Registered** time. If Last Registered is minutes old when it should be recent, or the line flicks between online and Not Registered, the phone is losing its connection.

### Don't forward ports to your phone

You don't need port forwarding for Click2Call, and forwarding 5060 or 5061 to a phone or PBX exposes it to internet scanners (see [Stopping Ghost and Spam Calls](https://www.click2call.com.au/help/ghost-and-spam-calls)). Remove any such rules.

If your firewall blocks outbound traffic by default, allow your phones to reach `sip.click2call.com.au` (52.63.154.234) on ports 5060, 50600 and 5061. Call audio uses UDP to the same address. That's all the firewall needs.

### Still not fixed?

Contact support with the number, the time of an affected call, which person couldn't hear, and whether it happens on mobile data too. That lets us check the call from our side. While we look into it, setting [Forward when Offline](https://www.click2call.com.au/help/calls-during-power-or-internet-outage) to a mobile means calls still reach you if the phones drop off.

## Keypad Presses Not Recognised (DTMF Problems)

Source: https://www.click2call.com.au/help/dtmf-keypad-presses-not-working

If callers press options in your auto attendant and nothing happens, or you can't enter a PIN or menu option when you call a bank or another business, your phone or PBX is probably sending keypad tones (DTMF) the wrong way.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### What DTMF is

Every time someone presses a key during a call, the phone sends a keypad tone, known as DTMF. Your auto attendant uses those tones to know a caller pressed 1 for sales. A bank uses them to read your PIN. Click2Call also uses them for in-call codes: **##** for a blind transfer, **#0** for an attended transfer and ***1** to record a call.

On an internet call, there are three ways to send those tones. Only one of them is reliable, which is why the setting matters.

| Method | Also called | How it sends the key press | Use it? |
| RFC 2833 | AVT, RTP Event, Telephone Event, out-of-band | As a separate signal alongside the voice | Yes, always first choice |
| SIP INFO | INFO | As a message in the call set-up channel | If RFC 2833 fails |
| Inband | In-audio | As an ordinary sound in the voice | No |

### Which DTMF setting should I use?

Set your phone or PBX's DTMF mode to **RFC 2833** (some devices call it AVT, RTP Event, Telephone Event or out-of-band). It's the standard and works in almost every case. If it still fails, try **SIP INFO**. Avoid **Inband**: it sends the keypad tones as ordinary audio, and on internet calls they get distorted and often aren't recognised. It's the usual cause of the problem.

Inband tones are squeezed by the voice codec and damaged by any lost audio. On a compressed codec like G.729, or on a busy connection, a clean "1" can arrive as noise or not at all.

Avoid **Auto** or settings that send more than one method at once if you see digits doubled. When a phone sends both RFC 2833 and inband tones, a menu can hear each press twice, so a PIN of 1234 arrives as 11223344.

### Common symptoms

- **Callers press an option in your menu and nothing happens,** or the menu repeats: the caller's phone, or your PBX in front of Click2Call, isn't sending RFC 2833.
- **You can't get through a bank's or a government department's phone menu** from your desk phone, but your mobile works: your phone's DTMF setting is wrong.
- **Digits are doubled,** or a PIN is always rejected: the phone is sending two methods at once.
- **## or #0 doesn't transfer the call,** and ***1** doesn't start recording: these in-call codes are keypad tones too, so the same fix applies.

### Where is the setting?

It's in your phone or PBX, not the Click2Call portal. It's usually under Account, Line, Codecs or Advanced, labelled "DTMF", "DTMF Type" or "DTMF Mode". On the Click2Call apps and the [Web Phone](https://www.click2call.com.au/help/web-phone) it's already set correctly. Phones set up through the portal under **Voice → Phones** use Click2Call's recommended settings, so check phones you set up by hand first.

Where to look on common devices (menus vary by model and firmware, so check the manual if yours differs):

| Device | Where to look | Set it to |
| Yealink | Account → Advanced → DTMF Type | RFC2833 |
| Grandstream | Account → Audio Settings → Send DTMF | Via RTP (RFC2833) only |
| Cisco SPA | Voice → Ext → DTMF Tx Method | AVT |
| FRITZ!Box | Telephony → Telephone Numbers → your number → DTMF transmission | RTP/AVP |
| Asterisk (PJSIP) | dtmf_mode on the endpoint | rfc4733 (the default) |

For other desk phones and adaptors, see [SIP settings for desk phones, adapters and PBX systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx). For Asterisk and FreePBX, see [Connecting Asterisk or FreePBX](https://www.click2call.com.au/help/asterisk-freepbx-pjsip).

Save the change and restart the phone. Some phones only apply new audio settings after a restart.

### Testing the fix

- From the phone you changed, call a menu you know works. Your own auto attendant is ideal. Press each option and check it goes where it should.
- Call your auto attendant from a mobile as well, so you hear what callers hear.
- During a test call, press **##** and dial another extension to check transfers work.

If you need to enter the same digits every time, such as a conference PIN, a **DTMF** key on a desk phone sends a saved set of digits with one press. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).

### Only some callers have the problem?

If your own phones are fine but certain callers can't use your menu, the problem is at their end. Their phone or their provider is sending tones the menu can't read. Keep your greeting short so callers can press an option without waiting. See [Setting up a call flow](https://www.click2call.com.au/help/how-to-set-up-call-flow).

If it affects your auto attendant generally, contact support with a few example call times and the numbers that called, and we'll check for you.

## Setting Up a Softphone and Fixing Registration Problems

Source: https://www.click2call.com.au/help/softphone-setup-and-troubleshooting

If your softphone won't log in, or calls stop arriving when the app is closed, this guide covers the fix. It lists the apps that work with Click2Call, shows exactly which credentials to use, explains why calls can stop arriving in the background on iPhone and Android, and how to check whether a line is registering. For calls on a computer with nothing to install, see the [Web Phone](https://www.click2call.com.au/web-phone/).

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

The short version

Most registration problems are one of three things: the line has no password set, the app is using the portal login instead of the line password, or the username is not the number exactly as Line Manager shows it. Check those first.

### Which softphones work with Click2Call?

| App | Platforms | Status |

| Web Phone | Windows, Mac (in the browser) | Recommended for computers — guide |
| Click2Call app | iPhone, Android | Recommended for mobiles — iPhone guide, Android guide |
| Telephone | Mac | Supported — setup guide |
| Zoiper | iPhone, Android, Windows, Mac | Supported — setup guide |
| Groundwire | iPhone, Android | Not tested — should work as a standard SIP app |
| Other SIP softphones (e.g. MicroSIP) | Various | Not tested — standard SIP apps generally work |

Any standard SIP softphone can usually connect with the same credentials, but Click2Call can only help configure the apps above. If you want someone else to set up a third-party app for you, done-for-you set-up is available — see [Pricing](https://www.click2call.com.au/pricing/). Using simPRO? It has its own guide: [Connecting simPRO](https://www.click2call.com.au/help/how-to-connect-simpro).

### Where are my SIP credentials?

Log in to the portal, open **Voice → Line Manager**. Every number is in the Phone Numbers table and every extension in the User Extensions table.

| Field in your app | What to enter |

| Username | The number exactly as Line Manager shows it, e.g. 61370500989 — no +, no leading 0, no spaces. For an extension, use its Login from the User Extensions table, e.g. 832800190001 |
| Password | The line password from the Password box on that row — not your portal login password |
| Domain / SIP server | sip.click2call.com.au |
| Transport | TLS (recommended), TCP or UDP — all three are supported. TCP and UDP use port 5060. If your app won't connect over TLS, switch it to TCP or UDP, then contact support and we'll check for you |
| Authentication ID, outbound proxy | Leave blank |

#### What the password field means
Each number and extension has its own **line password**, separate from the password you use to log in to the portal. New numbers have no password: the box is empty, which is why the app cannot log in. Type any password into the box on that number's row and click **Save Changes** (bottom right). The eye icon under the Password heading shows or hides the saved value. If you change it later, every device using that number must be updated, or it will stop registering.
One set of credentials per device is the safest setup. When two devices log in with the same number, the one that registered last can take the calls.

### Why do calls stop arriving when the app is closed on iPhone?

iOS suspends apps that are not on screen. A phone app can only ring while it is closed or the iPhone is locked if it uses Apple's VoIP push notifications: a push server wakes the app when a call arrives. If push is not working for an app, it rings while open and goes quiet as soon as it is in the background — the exact symptom most people report.
The Click2Call app uses Apple’s VoIP push, so calls ring like normal iPhone calls even when the app is closed or the iPhone is locked. If it stops ringing in the background, work through these in order.

#### What to check

- •**The app’s own settings** — in the app’s **Settings**, check **Ring when the app is closed** is on, the line’s **Ring on this phone** is on, and **Do not disturb** is off. Then tap **Test ringing** and lock the iPhone: a test call rings within about 10 seconds. The [Click2Call iPhone app guide](https://www.click2call.com.au/help/iphone-app) covers every setting.
- •**Focus and silent mode** — if it rings with no sound, check the silent switch (or Action button) and volume. If a Focus mode such as Sleep or Work is on, allow calls from Click2Call in Settings → Focus.
- •**Ring your mobile as well** — if you can’t afford to miss a call while you’re out of coverage, have the number ring your mobile at the same time as the app. See [Ring Your Mobile and Still Get Voicemail](https://www.click2call.com.au/help/call-flow-ring-mobile-then-voicemail).

### Why does the app miss calls on Android? Battery and background settings

Android phones save battery by putting apps to sleep. The Click2Call app is woken by a push notification when a call comes in, but some phones’ battery savers block that. The sign is the same as on iPhone: calls ring when the app is open, but are missed or go to voicemail when the phone is locked or the app has been closed for a while. A few settings fix it.

#### Let the app run in the background

- Open your phone’s **Settings → Apps** and choose **Click2Call**.
- Open **Battery** and choose **Unrestricted** (on some phones, **Don’t optimise** or **Allow background activity**).
- Check **Notifications** are allowed for the app.
- On a Samsung phone, check Click2Call isn’t in the **Sleeping apps** or **Deep sleeping apps** list. On Xiaomi, Oppo and Huawei phones, remove it from any battery-saver list. Menu names vary by brand and Android version, so check your phone’s manual if you can’t find them.
- In the app’s **Settings**, check **Ring when the app is closed** is on, then tap **Test ringing**. The [Click2Call Android app guide](https://www.click2call.com.au/help/android-app) has the rest.

#### Test it
Close the app, lock your phone, and call your number from another phone. If it rings, you’re set. If it doesn’t, check the settings above again. As on iPhone, the most reliable back-up is to have the number ring your mobile directly at the same time, with a [ring group](https://www.click2call.com.au/help/how-to-create-ring-group), or to get a [missed call alert](https://www.click2call.com.au/help/how-to-set-up-missed-call-alerts) so you can call back.

### How do I check whether a line is registering?

1

#### Look at the app

A registered app shows a green or Registered status, usually on the main screen or in its account settings. An error such as Registration failed or Disconnected means the app could not log in.

2

#### Look at Line Manager

In **Voice → Line Manager**, each line has a status dot. Red means the line is offline or not registered.

3

#### Open the line's page

Click the number. The call-flow diagram shows the registration state (Not Registered, Offline or online), and the status panel shows the **IP Address** and **Last Registered** time. If Last Registered is recent and the IP address is yours, the device is connecting.

4

#### Make a test call both ways

Call the number from another phone, then call out from the app. Registration problems usually stop incoming calls; outgoing problems are often the number format you dialled.

If outgoing calls to mobiles fail, try dialling the same mobile three ways: 04xx xxx xxx, +614xx xxx xxx and 00614xx xxx xxx. Let us know which ones work.

#### Can support see failed registration attempts?
Yes — contact support with the number or extension and the time of a failed attempt, and we'll check for you. Noting the exact time makes it much quicker to trace.

#### What common errors mean

- •**Login refused or authentication failed** — the username or line password is wrong, or no password has been set yet.
- •**Registration failed: Disconnected** — usually the transport or port does not match. Check the transport setting, or switch to TCP or UDP on port 5060.
- •**A chirping or Morse-code-like tone when you dial out** — the number was not dialled in a format the network accepts. Try the full number with the area code.

### Before you contact support: a quick checklist

- •A password is set on the line in Voice → Line Manager, and the app uses that password — not your portal password
- •The username is the number (or extension Login) exactly as Line Manager shows it
- •The domain is sip.click2call.com.au and the transport matches the port
- •No other device is using the same credentials
- •Notifications are allowed for the app, and **Test ringing** in the Click2Call app rings with the phone locked. On Android, the app’s battery use isn’t restricted
- •You have tried mobile data instead of Wi-Fi, to rule out the office router
- •You have tried a second app with the same details (for example the [Web Phone](https://www.click2call.com.au/help/web-phone)), to rule out the app
- •You have uninstalled the app, reinstalled it, and logged in to your number again
- •To check that incoming calls reach your number, you have diverted it to your mobile for a moment (see [Forwarding Calls to Your Mobile](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile)) and called it from another phone
Still stuck? Email support@click2call.com.au with your account number, the number or extension, the app and version, your device and operating system, the time of a failed attempt, and a screenshot of any error. Never send your password.

### “Offline” or “No registration recorded” in the portal

The **Your Services** card on the portal’s Account Overview shows **Offline** and **No registration recorded** for a number that no phone or app has logged in with yet. The line itself shows **Not Registered** in **Voice → Line Manager**.

- To make and receive calls on it, log in to an app or desk phone with the number and its password: see [Setting Up the Click2Call App and Web Phone](https://www.click2call.com.au/help/how-to-set-up-softphone).
- A number that only forwards calls to a mobile, or is answered by the AI Receptionist or Answer Agent, works without a phone logged in, so “Offline” is normal for it.

## Registering a Desk Phone

Source: https://www.click2call.com.au/help/how-to-add-desk-phone

Phones & Devices
4 min read

## Adding & Provisioning a Desk Phone

This guide covers two methods for connecting a physical desk phone to your Click2Call account. If you have a Yealink phone, follow the Auto Provisioning steps below for the fastest setup. Several other brands are also set up from the portal and have their own guides, including [Alcatel-Lucent](https://www.click2call.com.au/help/alcatel-lucent-phones), [Fanvil](https://www.click2call.com.au/help/fanvil-phones), [FlyingVoice](https://www.click2call.com.au/help/flyingvoice-phones) and [Polycom VVX](https://www.click2call.com.au/help/polycom-vvx-phones) phones. For any other phone, skip to the Manual SIP Setup section.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Option 1 — Yealink Auto Provisioning

Recommended for Yealink phones — fastest setup method

Click2Call has a fully automated Yealink device provisioning process to take the hard work out of configuring these phones. Follow the steps below to get your Yealink phone registered and ready to use in minutes.

1

#### Unbox and assemble the phone

When opening your Yealink phone box, you will find the main phone unit, one handset cord, one handset, one phone stand, and one Ethernet cable. Flip the phone over and attach the stand to the back slots above the cable ports. Connect the larger end of the handset cord into the port marked with a phone icon on the unit, and the smaller end into the handset.

2

#### Connect to your network and power on

Plug one end of the Ethernet cable into the port labelled **Internet** on the back of the phone, and the other end into your internet modem or router. Once connected, the phone will power on and display a welcome message on screen.

3

#### Add the phone in the Click2Call portal

Log in to your Click2Call account and navigate to **Voice > Phones**. Click **Add New Phone** and fill in the following details:

- **Phone model:** select your Yealink model from the drop-down menu

- **MAC address:** found on the sticker on the back of the phone

- **Description:** a label to identify this phone line (e.g. Reception, Sales)

- **VLAN ID:** optional — only required if your network uses VLANs

- **Web admin password:** set a password for the phone's web interface. If left blank, the default will be admin (admin) and user (user)

- **Accounts:** assign a phone number from the drop-down. If your Yealink model has multiple line keys, you can also configure speed dials, voicemail buttons, pickup, and transfer keys on the spare keys

Once complete, click **Add New Phone** to save.

4

#### Find the phone's IP address

On the Yealink phone, press **Menu** and then select **Status**. The field labelled **IPv4 Address** shows the phone's current IP address on your network. Note this down — you will need it in the next step.

5

#### Log in to the phone's web interface

Open a web browser on a computer connected to the same network and type the phone's IP address into the address bar (e.g. http://192.168.1.100). You will be redirected to the Yealink login page. Enter admin for both the username and password fields.

6

#### Trigger Auto Provisioning

Once logged in, go to the **Settings** tab and select **Auto Provision**. In the **Server URL** field, enter:

http://yea.nz

Press **Confirm** at the bottom of the page. Once the page reloads, press **Auto Provision Now**. The phone screen will begin the auto-provisioning process. If a firmware upgrade is required, the phone will display a firmware update message.

7

#### Wait for provisioning to complete

The provisioning process may take up to five minutes. The phone may reboot several times during this period — this is normal. **Do not power off the phone during this process.** Once finished, your Yealink handset will be ready to use. If you need to make any changes in future, update your settings in the Click2Call portal and reboot the phone to download the new configuration.

### Yealink cordless (DECT) phones

Yealink cordless systems are set up the same way as desk phones. In **Voice > Phones**, choose the base station model, such as **W56P**, **W60P/W60B**, **W70B** or **W80DM**, and enter the MAC address of the base, not the handset. Give each handset its own account in the form.

To find the base's IP address, press the button on the front of the base. Its address appears on a registered handset. Then follow steps 5 and 6 above to enter http://yea.nz as the Server URL.

Manual SIP Setup — All Brands

### Option 2 — Manual SIP Setup

For any SIP phone you'd rather set up by hand

### SIP Credentials Reference

Enter these values exactly as shown into your phone's SIP account settings.

| Username / Login / User ID | Your Click2Call phone number including country codee.g. 61234567890 |

| Authorisation Name / Display Name | Your Click2Call phone number including country codee.g. 61234567890 |

| Password | The password saved in the Password box on that number’s row in Voice → Line Manager (new numbers have none by default — type one and click Save Changes) |

| Host / Proxy / Domain | sip.click2call.com.au |

| Outbound Proxy | sip.click2call.com.au |

| SIP Transport | UDP, TCP, or TLS — TLS preferred |

| SIP Port | 5060 or 50600 (UDP/TCP)  •  5061 (TLS) |

| DTMF Mode | RFC 2833 (also listed as AVT or Out-of-Band) |

| STUN Server | Not required |

1

#### Connect the phone to your network

Plug the desk phone into your network using an Ethernet cable. If your switch supports PoE (Power over Ethernet), the phone will power on automatically. Otherwise, connect the included power adapter. Wait for the phone to fully boot before proceeding.

Screenshot placeholder — Step 1

2

#### Access the phone's web interface

Find the phone's IP address — this is usually displayed on the phone screen under **Menu > Status > Network**. Open a web browser on a computer on the same network and navigate to that IP address (e.g. http://192.168.1.100). Log in with the phone's admin credentials (default is often admin / admin — check your phone's manual if this does not work).

Screenshot placeholder — Step 2

3

#### Enter your SIP account settings

Navigate to the **Account** or **SIP Account** section in the phone's web interface. Enter the values from the SIP Credentials Reference table above. The field names vary by brand, but the mapping is consistent:

- **Username / User ID / Account Name:** your phone number including country code (e.g. 61234567890)

- **Authorisation Name / Auth ID:** same as username — your phone number including country code

- **Password:** the password saved in the Password box on the number’s row in Voice → Line Manager (new numbers have none by default — type one and click Save Changes)

- **SIP Server / Host / Domain / Proxy:** sip.click2call.com.au

- **Outbound Proxy:** sip.click2call.com.au

- **SIP Port:** 5060 or 50600 (UDP/TCP), or 5061 (TLS)

- **DTMF Mode:** RFC 2833 (also shown as AVT or Out-of-Band)

- **STUN:** leave blank or disabled — not required

Screenshot placeholder — Step 3

4

#### Configure audio codecs

In the codec or audio settings section, enable the following codecs in order of preference. Disable any codecs not listed below to ensure the best call quality.

| Type | Supported Codecs |

| Voice (Audio) | G.711 alaw  •  G.711 ulaw  •  G.722  •  G.729a |

| Video | H.264  •  H.263 |

**Important:** Set the media packet time (ptime) to **20ms**. A ptime of 10ms is not supported and will cause audio issues.

5

#### Save settings and confirm registration

Save the account settings. The phone will reboot and attempt to register with the Click2Call network. A successful registration is confirmed by a **green line key light**, a **Registered** status on the phone screen, or a dial tone when you pick up the handset. This typically takes 30–60 seconds after saving.

Screenshot placeholder — Step 5

6

#### Test a call

Dial another extension on your system or call your own number from a mobile to confirm the phone is working correctly. Check that audio is clear in both directions. If the phone fails to register, see the Firewall Rules section below and verify your credentials are entered exactly as shown.

Screenshot placeholder — Step 6

### Firewall Rules

If your phone sits behind a business firewall or router, allow the following traffic to ensure SIP registration and audio work correctly.

| Direction | Protocol | Port / Range | Purpose |

| Allow all traffic from | UDP | 1024 – 50000 | RTP media (voice audio) |

| Allow all traffic from | TCP | 5060 | SIP signalling (TCP) |

| Allow all traffic from | TCP | 5061 | SIP signalling (TLS) |

Apply these rules for traffic from subnet 52.63.154.234. No STUN server is required.

## Click2Call Web Phone: Calls from Your Browser

Source: https://www.click2call.com.au/help/web-phone

The Click2Call Web Phone lets you make and take calls on your business number from a web browser, with nothing to download. Open phone.click2call.com.au, sign in with your line's SIP username and password, and you're ready to call. This guide covers every feature, the best setups, and what the Web Phone can't do. For an overview, see the [Web Phone page](https://www.click2call.com.au/web-phone/). Developers building calling into their own web app should see [browser calling with WebRTC](https://www.click2call.com.au/help/webrtc-sip-over-websocket) instead.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Open the Web Phone

### What you need

- **Your line's SIP username and password.** Find them in the portal under **Voice → Line Manager**. The username is your number starting with 61 and no plus (for example 61712345678), or an extension line ID (for example 832800190000). See [account and line passwords](https://www.click2call.com.au/help/account-and-line-passwords) if you need to reset it.

- **A current browser:** Chrome, Edge, Safari or Firefox on Mac or Windows. Chrome or Edge is best if you want to install it as an app.

- **A microphone and speaker.** A USB or Bluetooth headset gives the clearest calls.

- **A steady internet connection.** NBN, office broadband or a good 4G/5G signal all work.

**Cost:** there's no extra charge for the Web Phone. Calls are billed exactly like calls from any other device on your line, and incoming calls are free.

### Signing in

1

#### Open the Web Phone

Go to phone.click2call.com.au in your browser.

2

#### Choose the Business Line, not an extension

Choose the Business Line, not an internal extension, if you want calls to use your 300 included minutes. Use that line's QR code or SIP details from **Voice → Line Manager**. A Web Phone signed in to an extension pays per minute for every call out (10c a minute to landlines, 20c to mobiles, ex GST), even when it shows your main number as the caller ID. For example, if your Business Line is (07) 5550 1234, sign in to 61755501234, not to extension 11. The line you sign in to here decides which line your calls use. Assigning yourself as the user on a number in Line Manager doesn't change it. See [your three logins](https://www.click2call.com.au/help/plans-numbers-and-channels#three-logins).

3

#### Enter your SIP username and password, or scan the QR code

Type them exactly as Line Manager shows them. Or tap **Scan QR code** and point your camera at the QR code on the line's page in Line Manager (the same one the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) uses). The Web Phone reads it and signs you in, with nothing to type. This is quickest on a mobile while Line Manager is open on your computer. The code is read on your device and the camera image isn't sent anywhere. Scan it from inside the Web Phone: your phone's own camera app opens a different app. The QR code contains your line's password, so don't share a screenshot of it. Leave **Keep me signed in on this computer** ticked on your own computer, so next time it opens straight to the keypad. Untick it on a shared computer.

4

#### Allow the microphone and notifications

Your browser asks for microphone access the first time. Choose **Allow**. If it also asks about notifications, allow those too so you see incoming calls when the window is behind others.

5

#### Check for the green dot

The status line under the logo shows a green dot and **Ready** with your number. You can now make and receive calls.

### Features

#### Making a call

Type the number on the keypad or your keyboard and press the green call button (or Enter). Dial Australian numbers as you would on any phone, for example 0412 345 678, 07 5555 1234 or 1300 numbers. A number starting with +61 is converted for you. Your Click2Call number shows as the caller ID.

#### Answering a call

When a call comes in, the Web Phone rings and shows the caller's number with **Answer** and **Decline** buttons. If the window is hidden, you also get a desktop notification. Click it to bring the phone forward. Declining sends the caller straight to your line's busy settings (usually voicemail), and stops the call ringing on your other phones too.

#### During a call

- **Mute:** the other person can't hear you until you tap it again.

- **Keypad:** sends touch tones, for menus like "press 1 for accounts". You can also type the digits on your keyboard.

- **Hold:** puts the caller on hold. Tap again to return.

- **Transfer:** type a number in Transfer to…, then choose:

- **Transfer** hands the call straight over (blind transfer).
- **Talk first** puts your caller on hold and rings the other person so you can introduce the call. Press **Complete transfer** to connect them, or **Cancel** to go back to your caller.

- **Call waiting:** if another call comes in while you're talking, you hear a soft beep and see it under your call. **Hold & answer** puts your first caller on hold, and **Swap** moves between the two calls. A third call gets a busy signal.

- **Call timer and connection warning:** the timer shows how long you've been talking. A Poor connection warning appears if your internet is dropping audio.

#### Recents

The **Recents** tab lists your calls with the time and duration, like the call list on a mobile. Missed calls show in red, and a red badge counts any you haven't seen. Tap the phone icon to call back, or tap the number to put it on the keypad first. **Clear** empties the list. Recents only shows calls made or received in this browser on this computer. For your full account history, see call records in the portal.

#### Click-to-call from other apps

In Chrome or Edge, open **Settings** and press **Use Web Phone for phone number links**, then choose Allow. When you click a phone number in your CRM, email or on a website, a small Call …? screen opens. Press **Call** and the call opens in a new tab, while the page you were on stays open in its own tab, so you can keep reading it during the call. When you hang up, the call tab closes by itself and the call is added to Recents. It never dials until you press Call. If you're not signed in on that computer, the full Web Phone opens instead with the number ready.

#### Settings

Click the gear icon to:

- **Choose your microphone and speaker,** for example a headset rather than the laptop speakers. Choosing a speaker works in Chrome and Edge. Safari and Firefox always use your computer's default output.

- **Turn on Do not disturb.** The Web Phone stops ringing and logs incoming calls as missed. Your other phones on the line, such as a desk phone or the Click2Call app, keep ringing as normal. If nothing answers, the call goes to your voicemail or forward rules after about a minute. An orange tag shows while it's on.

- **Install the app** and see the steps to open it at login (below).

- **Sign out.** This disconnects the line and forgets your saved sign-in on this computer.

#### Keep me signed in

With this ticked, the Web Phone opens straight to the keypad each time. Your password is encrypted and saved only in this browser on this computer, and never on our servers. The encryption key can't be copied off the computer, so copying the browser's files elsewhere won't reveal your password. Like an unlocked desk phone, anyone using that computer can make calls, so untick it on shared computers. If your SIP password changes, the Web Phone asks you to sign in again.

### Ring me when the app is closed

Turn on **Settings → Set up this computer → Rings when the app is closed** and calls reach you even when the Web Phone isn't open. You get an **Incoming call** notification with **Answer** and **Decline**. Press Answer and the Web Phone opens and connects the call by itself.

- **It keeps you signed in on that device,** so a notification can open the phone straight into the call. On an installed app, the Web Phone also offers to turn this on once after you sign in.

- **Your browser must be running.** On Windows and Mac, that means Chrome or Edge is open, even if the Web Phone isn't. On Android it works even when Chrome is closed. On iPhone it only works from the home-screen app, as a notification.

- **The alert repeats every 5 seconds, like a phone ringing,** until you answer, press Decline, or the caller hangs up. When you answer on one device, the alert clears on your others. Decline stops the alerts on every device and sends the caller straight to your voicemail or forward rules.

- If no one answers within about 60 seconds, the call goes to your voicemail or forward rules, even if your line's ring time in Line Manager is longer. If the caller hangs up first, you get a Missed call notification.

- **If you change your line's password,** each device gets a Sign in to the Web Phone again notification, and calls go to your normal voicemail or forward rules until you do. Sign in with the new password (with Keep me signed in ticked) and it turns back on by itself.

- Use **Send a test notification** in Settings to check it works on each device.

- **How it works:** while it's on, our gateway keeps your line signed in for you. It stores only an encrypted hash of your SIP password, never the password itself (see Privacy and security below).

- **Forwarding when it's on:** your line always shows as online, so Forward when Offline won't trigger. Use Forward on No Answer instead.

**On a Mac, check notifications are allowed:** open **System Settings → Notifications → Google Chrome** (and Google Chrome Helper (Alerts) if listed), turn on **Allow notifications**, and set the style to **Persistent** (called **Alerts** on older macOS) so the call stays on screen until you answer. Then quit and reopen Chrome. With the default Temporary style the notification slides away after a few seconds, and pressing **Answer** on it after that does nothing. A **Focus** or Do Not Disturb mode also hides them. Without notifications allowed, Chrome receives the call but macOS doesn't show it. On Windows, check **Settings → System → Notifications** is on for Chrome or Edge.

**On an iPhone, make sure the alert makes a sound:**

- Turn on Ring me when the app is closed from the **home-screen app**, not from Safari.

- Open **Settings → Notifications → C2C Phone**. Turn on **Allow Notifications**, **Lock Screen** and **Sounds**, and set the banner style to **Persistent**. Make sure it isn't set to Deliver Quietly or Scheduled Summary.

- Check the **Ring/Silent switch** (or Action button) isn't on silent. On silent, the alert shows but makes no sound. Set **Settings → Sounds & Haptics → Haptics** to **Always Play** so it still vibrates.

- A **Focus** mode (Do Not Disturb, Sleep, Work) hides alerts unless C2C Phone is an allowed app in that Focus.

- A phone lying face down may stay quiet, because iPhone quietens alerts when the screen is covered.

It's a notification rather than a full ringing screen. For calls on your mobile that ring like a normal phone, use the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone).

### Install it on your computer and open it at login

The best desktop setup is to install the Web Phone as an app, have it open automatically when you log in, and turn on **Rings when the app is closed** in Settings. It then runs in its own window with its own Dock or taskbar icon, like any other app.

#### Google Chrome (Mac or Windows)

- Sign in to the Web Phone, then click **Install** in the green banner. You can also use the install icon at the right of the address bar, or **Settings → Install Click2Call Phone**.

- To open it at login, open a new tab and go to `chrome://apps`, right-click **Click2Call Phone** and choose **Start app when you sign in**.

- Turn on **Settings → Set up this computer → Rings when the app is closed** in the Web Phone. If Chrome puts the phone to sleep in the background, calls still reach you as a notification.

#### Microsoft Edge (Windows or Mac)

- Click **Install** in the banner, or the app icon in the address bar.

- Go to `edge://apps`, click **…** on Click2Call Phone and turn on **Auto-start on device login**.

- Turn on **Settings → Set up this computer → Rings when the app is closed** in the Web Phone, so calls still reach you if Edge puts the phone to sleep.

#### Safari (Mac)

- With the Web Phone open, choose **File → Add to Dock**.

- Right-click the Click2Call Phone icon in the Dock and choose **Options → Open at Login**.

Firefox can't install web apps. If you use Firefox, keep the Web Phone in a pinned tab, or install it from Chrome, Edge or Safari instead.

### Add it to your iPhone home screen

- Open **Safari** and go to phone.click2call.com.au. It must be Safari.

- Tap the **Share** button (the square with an arrow pointing up).

- Scroll down and tap **Add to Home Screen**. If you see **Open as Web App**, leave it on, then tap **Add**.

- Open **C2C Phone** from your home screen and sign in once with Keep me signed in ticked (tap **Scan QR code** to sign in from Line Manager's QR code). Allow the microphone.

On Android, open the page in Chrome, tap the **⋮** menu and choose **Add to Home screen** or **Install app**.

**Important for mobiles:** phones pause web apps as soon as you switch away or lock the screen, so the Web Phone on a mobile only rings while it's open on screen. Call audio also plays through the loudspeaker on phones (browsers can't switch to the earpiece), so use earphones for private calls. It's handy for quick calls on the go. To receive calls on your mobile, use the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone), which rings even when your phone is locked.

### Recommended setups

| If you… | Set it up like this |

| Work at a desk most of the day | Install the Web Phone, set it to open at login, and use a headset. Add Forward on No Answer to your mobile as a backup. |

| Split time between the desk and out of the office | Web Phone on your computer and the Click2Call app on your mobile, both signed in to the same line. Both ring together, so you answer on whichever is handy. |

| Only use the Web Phone | Turn on Forward when Offline to your mobile (steps below), so calls still reach you when your computer is closed or asleep. |

| Have staff on extensions | Each person signs in with their own extension line username and password from Line Manager, on their own computer. |

| Use a shared or reception computer | Untick Keep me signed in, and sign out at the end of the day. |

| Want to make calls from your mobile without another app | Add the Web Phone to your home screen for outgoing calls that show your business number. |

### For staff working overseas or on a managed PC

The Web Phone suits team members who work from another country, or on a computer their IT department controls. They open a browser tab, sign in to the line you give them, and make and take calls on your Australian number. There is nothing to install, and no admin rights are needed.

- **Your customers see your Australian number.** Calls go out through your Click2Call line wherever the person is sitting, and there is no extra charge for working from overseas. Calls are billed at your normal Australian rates.

- **The account stays with the business.** The Australian business holds the account, the numbers and the recordings. Create a line or extension for each person under **Voice → Line Manager** and give them that line's SIP username and password.

- **It works on networks that only allow web traffic.** Sign-in and call audio both run over secure web connections on port 443, the same port every website uses. When a firewall blocks direct audio, the Web Phone switches to its relay on port 443 by itself.

- **What IT needs to allow.** Usually nothing. If the network only lets listed addresses through, ask IT to allow HTTPS (port 443) to `phone.click2call.com.au`, `gw1.webphone.click2call.com.au` and `relay.webphone.click2call.com.au`. Ring me when the app is closed also uses port 8443 on `gw1.webphone.click2call.com.au`; calls work without it.

- **Internet.** A call needs about 100 kbps each way, held steady. A wired connection is better than Wi-Fi. If calls sound choppy, run **Settings → Run self-test** and see [our call quality guide](https://www.click2call.com.au/help/call-quality-and-starlink).

- **Headset.** Use a USB headset rather than laptop speakers, and choose it in Settings. It cuts echo and background noise in a shared office or at home.

- **Plan for outages.** Turn on **Forward when Offline** (next section) to a mobile in Australia, so calls still reach someone when the power or internet drops where your team member is.

- **Not for 000.** The Web Phone can't be used for emergency calls, in Australia or overseas.

### Forward calls to your mobile when the Web Phone isn't open

When the Web Phone is closed, your computer is asleep, or you've lost internet, it can't ring. Set a forward so those calls go to your mobile instead of being missed:

- Log in to the portal and go to **Voice → Line Manager**. Click your number to open its Call Flow page.

- Open the **Incoming Calls** dropdown and choose **Call Forwarding**.

- Under **Forward when Offline**, tick **Enabled** and enter your mobile. Use the 04 format, for example 0412345678, not 61 or +61. Save.

- Optional: also set **Forward on No Answer** to your mobile, so calls you don't answer in the Web Phone go on to your mobile.

"Offline" means nothing is signed in to the line. If the Click2Call app or a desk phone is also signed in, the line isn't offline. In that case, use **Forward on No Answer** instead.

The Web Phone signs out about two minutes after you close it, so the forward starts working then. If your computer goes to sleep or loses internet without closing it, it can take up to about seven minutes. With Ring me when the app is closed on, your line stays online, so use **Forward on No Answer** instead.

**What forwarding costs:** a forwarded call leaves our platform, so the leg out to your mobile is billed as an outgoing call to a mobile from your number. It uses your included minutes first, then the standard mobile rate. See [Forwarding Calls to Your Mobile](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) for more forwarding options, including work-hours schedules.

### Limitations

Please read these before relying on the Web Phone as your only phone.

- **Calls ring it while it's open, or with Ring me when the app is closed on, as long as the browser is running.** If the computer is asleep, shut down or offline, calls can't reach it. Use Forward on No Answer or the Click2Call app as a backup.

- **On iPhone and Android it only rings while open on screen,** unless Ring me when the app is closed is on. Phones pause web apps in the background and when locked. With the setting on, you get a repeating notification instead of a full ringing screen. For calls that ring like a normal phone, use the Click2Call app on your mobile. iPhone may also ask for microphone permission again after the app has been closed for a while.

- **On iPhone and Android, call audio plays through the loudspeaker.** Mobile browsers don't let web pages switch between the earpiece and the speaker. For private calls on a mobile, use wired or Bluetooth earphones (the phone switches to them automatically), or the Click2Call app, which has a normal speaker button.

- **Not for emergency calls.** Don't use the Web Phone for 000. It can't share your location and depends on your computer and internet. Always call 000 from a mobile or landline.

- **Two calls at most, no conferencing.** You can have one call active and one on hold or waiting. A third call goes to your voicemail or forward rules and shows as missed in Recents. There are no three-way conference calls. For a call several people dial into, use a [conference number](https://www.click2call.com.au/help/conference-calls).

- **Click-to-call needs Chrome or Edge on a computer.** Safari and phones can't make the Web Phone the app for phone number links.

- **Recents is per device.** It only shows calls made or received in that browser on that computer, and clearing your browser data removes it. Your full call history is in the portal.

- **Numbers only, no contact names.** Incoming calls show the caller's number, not a name from your address book.

- **No voicemail, chat or video in the app.** Voicemail still works as normal on your line and is emailed to you if you've set up voicemail-to-email.

- **Speaker choice needs Chrome or Edge.** Safari and Firefox always play through your computer's default speaker.

- **Firefox can't install it as an app.** Use a pinned tab, or Chrome, Edge or Safari.

- **Call quality depends on your internet.** Weak Wi-Fi or a congested connection can cause choppy audio. You'll see a Poor connection warning. A wired connection or headset helps, and [our call quality guide](https://www.click2call.com.au/help/call-quality-and-starlink) has more tips.

- **Strict workplace networks.** The Web Phone uses secure web connections and switches to a relay automatically when a firewall blocks direct audio, so it works on most business networks. Very locked-down networks may need IT to allow a few addresses: see staff working overseas or on a managed PC.

- **Saved sign-in is per browser.** Each browser, and the iPhone home-screen app, keeps its own sign-in, so you sign in once in each.

### Built-in diagnostics

Open **Settings → Diagnostics & self-test** to see exactly what the Web Phone is doing:

- **Status:** whether it's connected and signed in, plus microphone and notification permissions, Do not disturb, and your browser.

- **Run self-test:** checks your microphone (with a sound level), the connection to our gateway, your sign-in, and both network paths: direct, and the relay used on strict firewalls.

- **Last call:** round-trip time, jitter, packet loss, codec, and whether the audio went direct or through the relay.

- **Recent events:** the last 100 sign-in and call events, such as `REGISTER → 200 OK` or `INVITE → 486 Busy`. They're kept in your browser for this session only, and passwords are never recorded. **Report a problem** (in Settings) sends a short description, your email for our reply, and this report (plus the last 20 full SIP messages, for our engineers) straight to Click2Call support. No email app needed.

- **Copy report:** copies all of the above, ready to paste into an email to support@click2call.com.au.

The Web Phone also looks after itself. It reconnects as soon as your internet comes back or your computer wakes. It keeps a call going when you switch networks, for example from Wi-Fi to your phone's hotspot. It switches microphones if you unplug a headset mid-call. And it retries a call once by itself if it fails on a network blip before ringing.

### Troubleshooting

| What you see | What to do |

| "That username or password wasn't accepted" | Check both in Line Manager. The username is digits only, with no plus or spaces. The password is the line's SIP password, not your portal login. After 10 wrong attempts, sign-in is paused for 15 minutes. |

| "Allow microphone access" | Click the padlock or settings icon in the address bar and allow the microphone for phone.click2call.com.au. On a Mac, also check System Settings → Privacy & Security → Microphone for your browser. |

| The browser asks to allow the microphone on every call | Choose Allow on every visit (or Allow), not Allow this time. To fix it after the fact in Chrome, click the settings icon on the left of the address bar, open Site settings and set Microphone to Allow. In Edge it's the padlock → Permissions for this site. On a Mac, also check System Settings → Privacy & Security → Microphone is on for your browser. |

| Red dot, "Reconnecting…" | Your internet dropped. The Web Phone reconnects by itself when it's back. Calls can't ring until the dot is green. |

| Calls aren't ringing the Web Phone | Check the dot is green and Do not disturb is off. Check no Forward Always rule is active on your line. If it stops ringing after a while in the background, turn on Rings when the app is closed in Settings, so calls reach you even when the browser puts it to sleep. |

| No call alert when the Web Phone is closed | Press Send a test notification in Settings. If nothing appears, notifications are blocked: on a Mac check System Settings → Notifications → Google Chrome; on an iPhone check Settings → Notifications → C2C Phone, the silent switch and any Focus mode (see Ring me when the app is closed above). |

| You can't hear the caller, or they can't hear you | Open Settings and pick the right microphone and speaker. Check you're not on mute, and that your headset is switched on and connected. |

### Privacy and security

- Calls are encrypted between your browser and Click2Call's gateway in Sydney, and connect to our Australian platform from there.

- Your SIP password itself is never stored on our servers. To sign your line in for you, our gateway keeps an encrypted hash of it (a one-way fingerprint, not the password). It's deleted when you sign out of every device, or after 30 days without signing in. If you choose Keep me signed in, the password is encrypted and kept only in your browser on that computer.

- Recents and your settings stay in your browser on that computer.

- The Web Phone loads no advertising or tracking scripts.

## Click2Call iPhone App: Your Business Number on Your iPhone

Source: https://www.click2call.com.au/help/iphone-app

The Click2Call iPhone app puts your Click2Call business number on your iPhone. Calls ring like normal phone calls, even when the app is closed or the phone is locked, and they show in your iPhone's Recents. Your personal mobile number stays private. The app is free with any Click2Call number. This guide covers signing in, how to hold and transfer calls, several lines on one iPhone, and what to check if calls don't ring. On a computer, use the [Click2Call Web Phone](https://www.click2call.com.au/help/web-phone) instead.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Download on the App Store
[On Android? See the Android app guide](https://www.click2call.com.au/help/android-app)

### What you need

- **An iPhone with iOS 16 or later.** On an Android phone, use the [Click2Call Android app](https://www.click2call.com.au/help/android-app). On an iPad or a computer, use the [Web Phone](https://www.click2call.com.au/help/web-phone).

- **Your line's QR code, or its SIP username and password.** Both are on the line's page in the portal under **Voice → Line Manager**. The username is your number starting with 61 and no plus (for example 61712345678), or an extension line ID (for example 832800190000). See [account and line passwords](https://www.click2call.com.au/help/account-and-line-passwords) if you need to reset it.

- **Wi-Fi or mobile data.** NBN, office Wi-Fi or a good 4G/5G signal all work.

**Cost:** the app is free. Calls are billed exactly like calls from any other device on your line, and incoming calls are free. The app uses a small amount of mobile data on calls when you're not on Wi-Fi.

### Signing in

1

#### Install Click2Call from the App Store

Search the App Store for **Click2Call**. The app is published by Bcom Services Pty Ltd, the company behind Click2Call.

2

#### Choose the Business Line, not an extension

Choose the Business Line, not an internal extension, if you want calls to use your 300 included minutes. Use that line's QR code or SIP details from **Voice → Line Manager**. An iPhone signed in to an extension pays per minute for every call out (10c a minute to landlines, 20c to mobiles, ex GST), even when it shows your main number as the caller ID. For example, if your Business Line is (07) 5550 1234, sign in to 61755501234, not to extension 11. The line you sign in to here decides which line your calls use. Assigning yourself as the user on a number in Line Manager doesn't change it. See [your three logins](https://www.click2call.com.au/help/plans-numbers-and-channels#three-logins).

3

#### Tap Scan QR code

On your computer, open the portal, go to **Voice → Line Manager** and open the line's page. In the app, tap **Scan QR code** and point the iPhone at the QR code. The app reads your login and signs in, with nothing to type. Scan it from inside the app: the iPhone's own Camera app won't sign you in. Or tap **or sign in with your SIP login** and type the username and password exactly as Line Manager shows them. The QR code contains your line's password, so don't share a screenshot of it.

4

#### Allow the microphone and notifications

The app asks to use the microphone (for calls) and to send notifications (so it can tell you about calls you missed). Choose **Allow** for both.

5

#### Check it rings with the app closed

Open **Settings** in the app and check **Ring when the app is closed** is on. Then tap **Test ringing**, lock the iPhone or swipe the app away, and wait: a test call rings within about 10 seconds. If it rings, you're set up.

### Taking calls

- **Calls ring like normal iPhone calls,** with the iPhone's own call screen and a full-screen ringing display on a locked phone. This works when the app is open, in the background, or closed.

- **The Click2Call ringtone** tells you it's a business call, not your personal mobile.

- **The ringing screen shows which line was called** if you have more than one line in the app.

- **Decline sends the caller straight to voicemail** (or to your forward rules). On a locked iPhone, press the side button twice to decline.

- **Answering on another phone stops your iPhone ringing.** If someone answers on a desk phone or the Web Phone first, the iPhone stops ringing.

- **Caller names** come from your account's contacts, with the number always shown.

### Making calls

- **Keypad:** type the number and press the green call button. Your business number shows as the caller ID, not your mobile.

- **Pick a contact:** opens your iPhone's own contact list. Only the number you choose is passed to the app. Your contacts are never copied or uploaded.

- **Call from your iPhone's Recents:** Click2Call calls appear in the iPhone's Recents list, and calling back from there uses your business number.

- **Choose the line:** with several lines, tap **Call from** to pick which number the call comes from.

- **The app's own Recents tab** lists the calls made and received in the app on this iPhone.

### Using the app on a call

While you are on a call the app shows five round buttons: **Mute**, **Keypad**, **Speaker**, **Hold** and **Transfer**, with the red button underneath to hang up.

#### Mute

Tap **Mute** and the other person can't hear you. You can still hear them. Tap it again to speak.

#### Put a call on hold

- Tap **Hold**. The caller is put on hold and neither of you can hear the other.

- The button changes to **Resume**. Tap it to go back to the caller.

A call stays on hold until you resume it or the caller hangs up, so don't leave a caller holding for long.

#### Press keys for a phone menu

When a recorded menu asks you to "press 1 for…", tap **Keypad** and press the number. Tap **Hide keypad** to get the call buttons back.

#### Speaker and headsets

Tap **Speaker** to switch between the earpiece and the loudspeaker. AirPods, Bluetooth headsets and CarPlay work the same way as on any iPhone call.

#### Transfer a call

Tap **Transfer**, type the number or extension to send the caller to, then choose one of two ways:

- **Transfer now:** the caller goes straight to the other number and your call ends. Use it when you don't need to speak to the other person first.

- **Talk first:** your caller is put on hold and the app rings the other person. Tell them who is calling, then tap the green **Complete transfer** button to hand the caller over. Your part of the call ends and the two of them are connected.

If the other person can't take the call, hang up on them and you are back with your caller. If a transfer can't be completed the app shows "Transfer failed — still connected" and you keep the caller. For more on transfers from any phone, see [call parking, pickup and transfers](https://www.click2call.com.au/help/call-parking-pickup-transfers).

#### Answer a second call (call waiting)

- When another call comes in while you are talking, tap **Answer**. The first caller is put on hold automatically. Tap **Decline** instead and the new caller goes to voicemail.

- The call on hold shows in a strip near the top of the screen. Tap **Swap** to move between the two callers.

- Tap the red button on the strip to end the held call, or the large red button to end the call you are on.

You can have two calls at a time on the iPhone: one you are talking to and one on hold.

- **Calls stay connected when you change networks,** for example when you walk out of the office and the iPhone moves from Wi-Fi to mobile data.

### Several lines on one iPhone

You can add each of your Click2Call lines or extensions to the same app, for example your main number and your 1300 line. Open **Settings**, tap **Add a line** and scan that line's QR code. All your lines ring the same iPhone. Tap a line in Settings to:

- **Ring on this phone:** turn a line off on this iPhone without removing it.

- **Update password:** after you change the line's password in Line Manager, enter the new one here (or scan the new QR code).

- **Remove line:** signs the line out of this iPhone and removes its saved login.

### Do not disturb

Turn on **Do not disturb** in Settings and this iPhone stops ringing. Your other phones on the line, such as a desk phone or the Web Phone, keep ringing. If nobody answers, the caller goes to your voicemail or forward rules as usual. To stop calls on every device after hours, set up [business hours](https://www.click2call.com.au/help/how-to-configure-business-hours) on your number instead.

### Recommended setups

- **On the road:** the iPhone app on your phone, and the [Web Phone](https://www.click2call.com.au/help/web-phone) on your computer at your desk. Both ring together, and answering on one stops the other.

- **Solo operator:** the iPhone app on your phone, with [voicemail to email](https://www.click2call.com.au/help/how-to-set-up-voicemail) for calls you can't take.

- **Team:** give each person their own [extension](https://www.click2call.com.au/help/how-to-add-extension), and add it to their iPhone with its QR code.

### Limitations

- **Not for emergency calls.** Don't use the app for 000. Always call 000 from your iPhone's normal phone.

- **This guide is for iPhone.** On an Android phone, follow the [Android app guide](https://www.click2call.com.au/help/android-app). iPad users can use the [Web Phone](https://www.click2call.com.au/help/web-phone).

- **It needs an internet connection.** With no Wi-Fi or mobile data, calls can't reach the iPhone. Set up [Forward on No Answer](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) as a backup if you're often out of coverage.

- **Call quality depends on your connection.** On a very weak mobile signal, audio can break up. Good Wi-Fi or 4G/5G gives the clearest calls, and [our call quality guide](https://www.click2call.com.au/help/call-quality-and-starlink) has more tips.

- **No voicemail, SMS or video in the app.** Voicemail still works as normal on your line and is emailed to you if you've set up voicemail to email.

- **Recents is per device.** The app's Recents tab shows calls on this iPhone only. Your full call history is in the portal.

### Help and diagnostics

- **Check microphone** in Settings tests your microphone before a call.

- **Test ringing** rings the iPhone with a test call, so you can check it rings when locked or closed.

- **Report a problem** sends your message and this iPhone's recent call and connection events straight to Click2Call support. We reply by email.

- **Send diagnostics to support** (on by default) sends the app's call and connection events to our support team as they happen, so we can fix a problem without asking you to repeat it. Other people's numbers are cut to their last three digits. It never includes call audio or passwords, and it's deleted after 30 days. You can turn it off in Settings at any time. See our [privacy policy](https://www.click2call.com.au/privacy/#phone-apps).

### Troubleshooting

| What you see | What to do |

| The login isn't accepted | Scan the QR code again from Line Manager, or check the username is digits only with no plus or spaces. The password is the line's SIP password, not your portal login. If you changed it recently, tap the line in Settings and choose Update password. |

| Calls don't ring when the app is closed | Check Ring when the app is closed is on, the line's Ring on this phone is on, and Do not disturb is off. Then tap Test ringing. Also check no Forward Always rule is active on your line. |

| It rings with no sound | Check the iPhone's silent switch (or Action button) and volume. If a Focus mode such as Sleep or Work is on, allow calls from Click2Call in Settings → Focus on your iPhone. |

| "Missed call: couldn't connect" | The call rang but the iPhone couldn't reach our servers in time, usually because of a weak signal or Wi-Fi that needs a sign-in page. Move to a better connection. If it keeps happening, use Report a problem. |

| "Missed call from … They hung up before the call came through" | Nothing is wrong. The caller hung up just as the call reached your iPhone, so there was nothing left to answer. |

| You can't hear the caller, or they can't hear you | Check you're not on mute and the audio is going where you expect (earpiece, speaker or Bluetooth). Tap Check microphone in Settings, and make sure Click2Call is allowed in your iPhone's Settings → Privacy & Security → Microphone. |

### Privacy and security

- Your line's password is kept in the iPhone Keychain on this iPhone. Our servers never store the password itself, only an encrypted one-way fingerprint of it, used to keep your line signed in.

- Call audio is encrypted between your iPhone and our call servers in Sydney.

- The app doesn't record calls, has no advertising, and contains no third-party analytics or tracking.

- The camera is used only to scan your line's QR code, and the picture isn't kept.

## Click2Call Android App: Your Business Number on Your Android Phone

Source: https://www.click2call.com.au/help/android-app

The Click2Call Android app puts your Click2Call business number on your Android phone. Calls ring on a full-screen call display, even when the app is closed or the phone is locked. Your personal mobile number stays private. The app is free with any Click2Call number. This guide covers signing in, how to hold and transfer calls, several lines on one phone, and what to check if calls don't ring. On an iPhone, see the [iPhone app guide](https://www.click2call.com.au/help/iphone-app). On a computer, use the [Click2Call Web Phone](https://www.click2call.com.au/help/web-phone) instead.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Get it on Google Play
[On iPhone? See the iPhone app guide](https://www.click2call.com.au/help/iphone-app)

### What you need

- **An Android phone with Google Play.** On an iPhone, use the [Click2Call iPhone app](https://www.click2call.com.au/help/iphone-app). On a tablet or a computer, use the [Web Phone](https://www.click2call.com.au/help/web-phone).

- **Your line's QR code, or its SIP username and password.** Both are on the line's page in the portal under **Voice → Line Manager**. The username is your number starting with 61 and no plus (for example 61712345678), or an extension line ID (for example 832800190000). See [account and line passwords](https://www.click2call.com.au/help/account-and-line-passwords) if you need to reset it.

- **Wi-Fi or mobile data.** NBN, office Wi-Fi or a good 4G/5G signal all work.

**Cost:** the app is free. Calls are billed exactly like calls from any other device on your line, and incoming calls are free. The app uses a small amount of mobile data on calls when you're not on Wi-Fi.

### Signing in

1

#### Install Click2Call from Google Play

Open Click2Call on Google Play, or search Google Play for **Click2Call**, and tap Install.

2

#### Choose the Business Line, not an extension

Choose the Business Line, not an internal extension, if you want calls to use your 300 included minutes. Use that line's QR code or SIP details from **Voice → Line Manager**. A phone signed in to an extension pays per minute for every call out (10c a minute to landlines, 20c to mobiles, ex GST), even when it shows your main number as the caller ID. For example, if your Business Line is (07) 5550 1234, sign in to 61755501234, not to extension 11. The line you sign in to here decides which line your calls use. Assigning yourself as the user on a number in Line Manager doesn't change it. See [your three logins](https://www.click2call.com.au/help/plans-numbers-and-channels#three-logins).

3

#### Tap Scan QR code

On your computer, open the portal, go to **Voice → Line Manager** and open the line's page. In the app, tap **Scan QR code**, allow the camera when Android asks, and point the phone at the QR code. The app reads your login and signs in, with nothing to type. Scan it from inside the app: the phone's own camera app won't sign you in. Or tap **or sign in with your SIP login** and type the username and password exactly as Line Manager shows them. The QR code contains your line's password, so don't share a screenshot of it.

4

#### Allow notifications, the microphone and full-screen calls

Android asks to let Click2Call send notifications (so calls can ring) and use the microphone (for calls). Choose **Allow** for both. The microphone question may not appear until your first call. On newer versions of Android, the app also opens a settings page for full-screen notifications: turn it on for Click2Call, so an incoming call fills the screen on a locked phone.

5

#### Check it rings with the app closed

Open **Settings** in the app and check **Ring when the app is closed** is on. Then tap **Test ringing**, lock the phone or swipe the app away, and wait: a test call rings within about 10 seconds. If it rings, you're set up.

### Taking calls

- **Calls ring on a full-screen call display** with Answer and Decline, including on a locked phone. This works when the app is open, in the background, or closed.

- **Decline sends the caller straight to voicemail** (or to your forward rules).

- **Answering on another phone stops this phone ringing.** If someone answers on a desk phone or the [Web Phone](https://www.click2call.com.au/help/web-phone) first, your Android phone stops ringing.

- **A missed call leaves a notification,** so you can see who rang.

### Making calls

- **Keypad:** type the number and press the green call button. Your business number shows as the caller ID, not your mobile.

- **Pick a contact:** opens your phone's own contact list. Only the number you choose is passed to the app. Your contacts are never copied or uploaded.

- **Choose the line:** with several lines, tap **Call from** to pick which number the call comes from.

- **Recents:** the app's Recents tab lists the calls made and received in the app on this phone. Tap one to call back.

### Using the app on a call

While you are on a call the app shows five round buttons: **Mute**, **Keypad**, **Speaker**, **Hold** and **Transfer**, with the red button underneath to hang up.

#### Mute

Tap **Mute** and the other person can't hear you. You can still hear them. Tap it again to speak.

#### Put a call on hold

- Tap **Hold**. The caller is put on hold and neither of you can hear the other.

- The button changes to **Resume**. Tap it to go back to the caller.

A call stays on hold until you resume it or the caller hangs up, so don't leave a caller holding for long.

#### Press keys for a phone menu

When a recorded menu asks you to "press 1 for…", tap **Keypad** and press the number. Tap **Hide keypad** to get the call buttons back.

#### Speaker

Tap **Speaker** to switch between the earpiece and the loudspeaker.

#### Transfer a call

Tap **Transfer**, type the number or extension to send the caller to, then choose one of two ways:

- **Transfer now:** the caller goes straight to the other number and your call ends. Use it when you don't need to speak to the other person first.

- **Talk first:** your caller is put on hold and the app rings the other person. Tell them who is calling, then tap the green **Complete transfer** button to hand the caller over. Your part of the call ends and the two of them are connected.

If the other person can't take the call, hang up on them and you are back with your caller. If a transfer can't be completed the app shows "Transfer failed — still connected" and you keep the caller. For more on transfers from any phone, see [call parking, pickup and transfers](https://www.click2call.com.au/help/call-parking-pickup-transfers).

#### Answer a second call (call waiting)

- When another call comes in while you are talking, tap **Answer**. The first caller is put on hold automatically. Tap **Decline** instead and the new caller goes to voicemail.

- The call on hold shows in a strip near the top of the screen. Tap **Swap** to move between the two callers.

- Tap the red button on the strip to end the held call, or the large red button to end the call you are on.

You can have two calls at a time on the phone: one you are talking to and one on hold.

### Several lines on one phone

You can add each of your Click2Call lines or extensions to the same app, for example your main number and your 1300 line. Open **Settings**, tap **Add a line** and scan that line's QR code. All your lines ring the same phone. Tap a line in Settings to:

- **Call from this line:** make it the number your calls go out from.

- **Ring on this phone:** turn a line off on this phone without removing it.

- **Update password:** after you change the line's password in Line Manager, enter the new one here (or scan the new QR code).

- **Remove line:** signs the line out of this phone and removes its saved login.

### Do not disturb

Turn on **Do not disturb** in the app's Settings and this phone stops ringing. Your other phones on the line, such as a desk phone or the Web Phone, keep ringing. If nobody answers, the caller goes to your voicemail or forward rules as usual. To stop calls on every device after hours, set up [business hours](https://www.click2call.com.au/help/how-to-configure-business-hours) on your number instead.

### Recommended setups

- **On the road:** the Android app on your phone, and the [Web Phone](https://www.click2call.com.au/help/web-phone) on your computer at your desk. Both ring together, and answering on one stops the other.

- **Solo operator:** the Android app on your phone, with [voicemail to email](https://www.click2call.com.au/help/how-to-set-up-voicemail) for calls you can't take.

- **Team:** give each person their own [extension](https://www.click2call.com.au/help/how-to-add-extension), and add it to their phone with its QR code.

### Limitations

- **Not for emergency calls.** Don't use the app for 000. Always call 000 from your mobile's normal phone.

- **This guide is for Android.** On an iPhone, follow the [iPhone app guide](https://www.click2call.com.au/help/iphone-app). On a tablet or computer, use the [Web Phone](https://www.click2call.com.au/help/web-phone).

- **It needs an internet connection.** With no Wi-Fi or mobile data, calls can't reach the phone. Set up [Forward on No Answer](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) as a backup if you're often out of coverage.

- **Call quality depends on your connection.** On a very weak mobile signal, audio can break up. Good Wi-Fi or 4G/5G gives the clearest calls, and our [call quality guide](https://www.click2call.com.au/help/call-quality-and-starlink) has more tips.

- **No voicemail, SMS or video in the app.** Voicemail still works as normal on your line and is emailed to you if you've set up [voicemail to email](https://www.click2call.com.au/help/how-to-set-up-voicemail).

- **Recents is per device.** The app's Recents tab shows calls on this phone only. Your full call history is in the portal.

### Help and diagnostics

- **Check microphone** in Settings tests your microphone before a call.

- **Test ringing** rings the phone with a test call, so you can check it rings when locked or closed.

- **Report a problem** sends your message and this phone's recent call and connection events straight to Click2Call support. We reply by email.

- **Send diagnostics to support** (on by default) sends the app's call and connection events to our support team as they happen, so we can fix a problem without asking you to repeat it. Other people's numbers are cut to their last three digits. It never includes call audio or passwords, and it's deleted after 30 days. You can turn it off in Settings at any time. See our [privacy policy](https://www.click2call.com.au/privacy/#phone-apps).

### Troubleshooting

| What you see | What to do |

| The login isn't accepted | Scan the QR code again from Line Manager, or check the username is digits only with no plus or spaces. The password is the line's SIP password, not your portal login. If you changed it recently, tap the line in Settings and choose Update password. |

| Calls don't ring when the app is closed | In the app, check Ring when the app is closed is on, the line's Ring on this phone is on, and Do not disturb is off. Then tap Test ringing. If the test doesn't ring, open your phone's Settings → Apps → Click2Call and check notifications are allowed and battery use isn't restricted. On a Samsung phone, also check Click2Call isn't in the Sleeping or Deep sleeping apps list. Also check no Forward Always rule is active on your line. |

| A call rings but doesn't fill the screen on a locked phone | Open your phone's Settings → Apps → Click2Call → Notifications and allow full-screen notifications. |

| It rings with no sound | Check the phone's ring volume and that it isn't on silent or vibrate. If your phone's own Do Not Disturb mode is on, allow calls from Click2Call or turn it off. |

| "Missed call: couldn't connect" | The call rang but the phone couldn't reach our servers in time, usually because of a weak signal or Wi-Fi that needs a sign-in page. Move to a better connection. If it keeps happening, use Report a problem. |

| "Missed call from … They hung up before you answered" | Nothing is wrong. The caller hung up just as the call reached your phone, so there was nothing left to answer. |

| You can't hear the caller, or they can't hear you | Check you're not on mute and whether Speaker is on. Tap Check microphone in the app's Settings, and make sure the microphone is allowed in your phone's Settings → Apps → Click2Call → Permissions. |

### Privacy and security

- Your line's password is kept encrypted on this phone. Our servers never store the password itself, only an encrypted one-way fingerprint of it, used to keep your line signed in.

- Call audio is encrypted between your phone and our call servers in Sydney.

- The app doesn't record calls, has no advertising, and contains no third-party analytics or tracking.

- The camera is used only to scan your line's QR code, and the picture isn't kept.

## Setting Up a Softphone: the Click2Call App and Web Phone

Source: https://www.click2call.com.au/help/how-to-set-up-softphone

On your phone, use the free **Click2Call app** for iPhone and Android: you sign in by scanning a QR code from the portal, with no username or password to type, and calls ring even when the app is closed. On a Windows PC or Mac, use the **Web Phone**: it runs in your browser with nothing to download. Both are free with any Click2Call number, and both can ring at the same time, so you can answer at your desk or on the road. Select your platform below to get started.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

Your Click2Call login details

On iPhone and Android you scan a QR code instead (see the steps below), so you only need these details on Windows or Mac, or if the QR code can’t be scanned.

You will need the following details to log in to any of the apps below. Your phone number and password are in the Click2Call portal under **Voice → Line Manager**. Use the number exactly as displayed there. New numbers have no password by default: type any password into the **Password** box on the number’s row and click **Save Changes**, then use that password in the app.

| Field | Value |

| Username / Phone Number | Your Click2Call phone number exactly as shown in the portal under Voice → Line Manager (e.g. 61370500989 — no + and no leading 0) |

| Password | The password saved in the Password box on that number’s row in Voice → Line Manager. New numbers have no password by default — type any password into the box and click Save Changes; the eye icon under the Password heading shows or hides it |

| SIP Domain (Mac only) | sip.click2call.com.au |

iPhone

Android

Web Phone (PC & Mac)

Mac

### Setting Up the Click2Call App on iPhone

App: **Click2Call** — Download on the App Store. Free with any Click2Call number.

1

#### Install Click2Call from the App Store

On your iPhone, open the App Store, search for **Click2Call** and install it, or tap the link above. The app is published by Bcom Services Pty Ltd, the company behind Click2Call. It needs iOS 16 or later.

2

#### Tap Scan QR code

On your computer, open the portal, go to **Voice → Line Manager** and open your number’s line page. In the app, tap **Scan QR code** and point the iPhone at the QR code. The app signs in with nothing to type. Scan it from inside the app: the iPhone’s own Camera app won’t sign you in. If you can’t scan it, sign in with your number and password from the table above instead.

3

#### Allow the microphone and notifications

The app asks to use the microphone (for calls) and to send notifications (so it can tell you about calls you missed). Choose **Allow** for both.

4

#### Check it rings with the app closed

Open **Settings** in the app and check **Ring when the app is closed** is on. Then tap **Test ringing**, lock the iPhone or swipe the app away, and wait: a test call rings within about 10 seconds. If it rings, you’re set up.

Calls ring like normal iPhone calls, even when the app is closed or the phone is locked, and your business number shows as the caller ID. The [Click2Call iPhone app guide](https://www.click2call.com.au/help/iphone-app) covers transfers, call waiting, several lines, Do not disturb and what to check if calls don’t ring. On an iPad, use the Web Phone.

### Setting Up the Click2Call App on Android

App: **Click2Call** — Get it on Google Play. Free with any Click2Call number.

1

#### Install Click2Call from Google Play

On your Android phone, open Google Play, search for **Click2Call** and tap **Install**, or tap the link above.

2

#### Tap Scan QR code

On your computer, open the portal, go to **Voice → Line Manager** and open your number’s line page. In the app, tap **Scan QR code**, allow the camera when Android asks, and point the phone at the QR code. The app signs in with nothing to type. Scan it from inside the app: the phone’s own camera app won’t sign you in. If you can’t scan it, sign in with your number and password from the table above instead.

3

#### Allow notifications, the microphone and full-screen calls

Android asks to let Click2Call send notifications (so calls can ring) and use the microphone (for calls). Choose **Allow** for both; the microphone question may not appear until your first call. On newer versions of Android, the app also opens a settings page for full-screen notifications: turn it on for Click2Call, so an incoming call fills the screen on a locked phone.

4

#### Check it rings with the app closed

Open **Settings** in the app and check **Ring when the app is closed** is on. Then tap **Test ringing**, lock the phone or swipe the app away, and wait: a test call rings within about 10 seconds. If it rings, you’re set up.

Calls ring like normal phone calls, even when the app is closed, and your business number shows as the caller ID. The [Click2Call Android app guide](https://www.click2call.com.au/help/android-app) covers transfers, call waiting, several lines, Do not disturb, and the battery and notification settings to check if calls don’t ring.

### Using the Web Phone on a Windows PC or Mac (recommended)

App: **Click2Call Web Phone** — phone.click2call.com.au. Nothing to download, no extra charge.

1

#### Open the Web Phone in your browser

Go to phone.click2call.com.au in Chrome, Edge, Safari or Firefox. There is nothing to download or install.

2

#### Sign in, or scan the QR code

Sign in with your number and password exactly as shown under **Voice → Line Manager** (the same details as in the table above), or click **Scan QR code** and hold up the QR code from the number’s line page. Staff on extensions sign in with their own extension’s username and password.

3

#### Install it and turn on ringing

In Chrome or Edge, install it as an app so it has its own window and opens when you log in. Then open **Settings → Set up this computer** and turn on **Rings when the app is closed**, so calls reach you even when the Web Phone isn’t open.

The Web Phone has call waiting, hold, transfer, do not disturb and click-to-call from your CRM or email. The [Web Phone guide](https://www.click2call.com.au/help/web-phone) covers every setting, and the [Web Phone page](https://www.click2call.com.au/web-phone/) explains what it can and can’t do. Prefer an installed app on a Mac? Use the Mac tab.

### Setting Up the Telephone App on Mac

**Easier option:** the [Web Phone](https://www.click2call.com.au/help/web-phone) runs in your browser on a Mac, with nothing to install. The installed app below still works if you prefer it.

App: **Telephone** — Download from the Mac App Store

**Note:** The Telephone app connects using SIP UDP by default. UDP is unencrypted and can be blocked by some firewalls. We recommend switching to TLS immediately after setup (see Step 4 below) for a more secure and reliable connection.

1

#### Download and open the Telephone app

Download the **Telephone** app from the Mac App Store using the link above. Open the app once installed.

2

#### Enter your Click2Call SIP account details

When the app opens, you will be presented with an account setup screen. Fill in the following fields:

| Field | Value |

| Full Name | Your name |

| Domain | sip.click2call.com.au |

| User Name | Your Click2Call phone number exactly as shown in the portal under Voice → Line Manager (e.g. 61370500989 — no + and no leading 0) |

| Password | The password saved in the Password box on that number’s row in Voice → Line Manager. New numbers have no password by default — type any password into the box and click Save Changes; the eye icon under the Password heading shows or hides it |

3

#### Save and confirm the account connects

Click **Add Account** (or the equivalent save button). The app will attempt to register using SIP UDP. Once connected, you can make calls by entering a number in the text field and pressing Enter or clicking Call.

4

#### Switch to TLS for a secure connection (recommended)

Go to the **Telephone** menu in the top left of your screen and select **Preferences**. Click the **Accounts** tab and untick **Enable this account** to allow editing. Click the **Network** tab and under **SIP Transport**, select **TLS** instead of UDP. Return to the **Account Information** tab and tick **Enable this account** again. The app will reconnect using the encrypted TLS protocol.

5

#### Adjust audio and call settings (optional)

In **Preferences**, use the **General** and **Sound** sections to select your preferred microphone and speaker or headset. If you do not want to receive a second call while already on a call, untick **Call waiting** in the General section. To turn it off for the line itself, see [call waiting options](https://www.click2call.com.au/help/call-waiting-intercom-and-caller-id-options).

### What to do next

The app is working. Here’s what most people do next.

[#### Make your first call

Test a call in and out on your new number](https://www.click2call.com.au/help/how-to-make-your-first-call)
[#### Keep your existing number

Bring it across for $100 + GST ($110 inc GST). It keeps working until it moves.](https://www.click2call.com.au/help/how-to-port-number)
[#### Add your team

A $25 Business Line for each person, with their own number and 300 minutes (ex GST)](https://www.click2call.com.au/help/how-to-add-user)
[#### Have us set it up

Done for you: $300 ex GST one-off, any team size, done in 1–2 business days](https://www.click2call.com.au/contact/)

### Other apps on a computer

On a Windows PC or Mac, the [Web Phone](https://www.click2call.com.au/help/web-phone) is the one we recommend, with nothing to install. On a Mac, the Telephone app (see the Mac tab) also works. Standard SIP apps work too with the login details above, such as [Bria Teams](https://www.click2call.com.au/help/bria-teams-setup) for a team managed from one dashboard or [Zoiper](https://www.click2call.com.au/help/zoiper-setup).

To see whether there is a wider problem before troubleshooting an app, see [Network Status](https://www.click2call.com.au/help/calls-during-power-or-internet-outage).

### Using the apps from overseas

The Click2Call app and the Web Phone work anywhere with an internet connection, so staff working overseas, for example a remote team in the Philippines, can make and receive calls on their extension as if they were in Australia.

**Start with the Web Phone.** For staff on a computer overseas it is the simplest way in: they open phone.click2call.com.au in a browser, sign in to their line and take calls. There is nothing to install, and it works on managed PCs and networks that only allow normal web traffic. See [For staff working overseas or on a managed PC](https://www.click2call.com.au/help/web-phone#overseas-managed-pc). The iPhone and Android apps are the alternative for staff who work from a phone.

- **Caller ID:** outbound calls show the number you choose, such as your Australian business number. See [Setting Outbound Caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id).
- **Charges:** calls are charged by the number dialled, at the same rates as from Australia. There are no location restrictions and no extra charge for using the app or Web Phone overseas.
- **Internet:** a call uses about 100 kbps. A stable connection matters more than a fast one; see [Call Quality](https://www.click2call.com.au/help/call-quality-and-starlink).
- **iPhone shows the line connected but calls in go to voicemail:** outbound calls work, but the iPhone is not being woken for incoming ones. In the app’s Settings, check **Ring when the app is closed** is on, the line’s **Ring on this phone** is on and **Do not disturb** is off, then tap **Test ringing**. Also check no Forward Always rule is active on the line. More in the [iPhone app guide](https://www.click2call.com.au/help/iphone-app). Other SIP apps on an iPhone often cannot ring reliably when closed; use the Click2Call app or the Web Phone instead.

## Connecting simPRO to Click2Call

Source: https://www.click2call.com.au/help/how-to-connect-simpro

simPRO Premium has a built-in softphone that can place and answer calls on your Click2Call numbers, with the caller matched to the right customer card. Setup takes about twenty minutes — and hinges on one field that is easy to get wrong.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### The setting that catches everyone
In simPRO’s **Server Address** field, use port **5060**, not 5061:
sip.click2call.com.au:5060
simPRO’s softphone reaches us through a WebRTC gateway that speaks ordinary SIP over UDP or TCP. Port 5061 is our encrypted TLS port, which that gateway does not use, so the connection never completes and the softphone reports Register failed: Disconnected. It looks like a password problem and is not one.

### Setting Up simPRO, Step by Step

1

#### Turn on the VoIP permission in simPRO

VoIP is hidden until your security group allows it. In simPRO go to **System → Setup → Security Groups** and open the relevant group.

- On the **Setup** tab, tick **VoIP** at the bottom of the **Admin** sub-tab.
- On the **Reports** tab, tick **VoIP**.
- Click **Save and Finish**.
If the VoIP menu or the softphone icon is missing later on, this is almost always why.

2

#### Connect simPRO to Click2Call

Go to **System → Setup → VoIP** and switch **Integration** to **ON**. Then fill in four fields:
| Server Address | sip.click2call.com.au:5060The port matters. See the box above. |
| Prefix | Leave blank. Click2Call does not need a code to reach an outside line. |
| Country Code | +61 |
| Area Code | Your local code — 07 for Queensland, 03 for Victoria, and so on. |

Click **Save**. If you run a multi-company build, VoIP has its own sharing setting under **System → Setup → Company** — either share one set of details across all companies, or configure each one separately.

3

#### Get the line password from Click2Call

In the Click2Call portal open **Voice → Line Manager**. Each number has a **Password** column with a **View** control that reveals the SIP password for that line.
**This is not your portal login password.** The password you use to sign in to the Click2Call portal will not register a phone. Each phone number has its own separate SIP password, and that is the one simPRO needs. This trips up nearly everyone the first time.

Treat the line password as a credential. Anyone holding it can register a device as that number and place calls billed to your account.

4

#### Add the credentials to each employee

simPRO stores VoIP credentials per person, not once for the business. For each employee who needs the softphone, go to **People → Employees** (or Contractors), open their card, and select the **Settings** sub-tab.
Under **VoIP Details**:
| Username | The Click2Call phone number in full international format, no spaces and no plus sign — for example 61755501234 for 07 5550 1234. |
| SIP Username | Leave blank. Click2Call uses the number as both the username and the authorisation name. |
| Password | The line password from step 3. |

Click **Save and Finish**.
Each person needs their own Click2Call number or extension. Two people sharing one set of credentials will fight over the registration — whoever logged in last gets the calls.

5

#### Open the softphone and test

Once the integration is on, a phone icon appears in the simPRO system menu for every user who has VoIP details on their card. Click it to open the softphone, then ring the number from a mobile.
The softphone shows the registration state at the top. Anything other than a connected state means it has not registered — the troubleshooting below covers what each message means.

### Troubleshooting

#### Register failed: Disconnected
The **Server Address** is on the wrong port. Change it to sip.click2call.com.au:5060. “Disconnected” means the connection never came up at all, which is a transport problem rather than a credential one — so no amount of changing passwords will fix it.

#### Unauthorized, Forbidden, or a 401 or 403 error
This one is the credentials. Check you have used the **line password** from Line Manager and not your portal login password, and that the username is the full international number with no plus sign and no spaces. Re-type rather than paste — a trailing space is easy to miss.

#### The softphone icon is missing from the menu
Either the integration is off under **System → Setup → VoIP**, the user has no VoIP details on their employee card, or their security group does not have VoIP ticked. Work through those three in order.

#### It does not work in Internet Explorer
simPRO does not support VoIP in Internet Explorer at all. Use Chrome or Edge.

#### It fails in Firefox
Firefox needs an extra component. Open the softphone, close it, and open it again — a prompt to install the **NS Service Plugin** should appear. Install it, click OK in the softphone, then close and reopen the softphone once more.

#### It works from home but not in the office
A restrictive firewall is blocking simPRO’s voice servers. simPRO’s softphone connects through MizuPhone, so your IT administrator may need to allow rtc.mizu-voip.com, www.webvoipphone.com and the related MizuPhone addresses that simPRO publish in their setup guide.

#### Calls connect but there is no audio one way
Almost always the firewall again, blocking the media rather than the signalling. The same MizuPhone addresses need to be reachable, and outbound UDP must not be blocked.

#### You want to use a different softphone inside simPRO
You cannot. simPRO state that the VoIP integration only supports their included softphone and that third-party softphones are not supported. You can of course run [our softphone](https://www.click2call.com.au/help/how-to-set-up-softphone) alongside simPRO on the same number.

### Frequently Asked Questions

#### Why port 5060 and not 5061?
simPRO’s softphone runs in your browser and reaches us through a WebRTC-to-SIP gateway, which converts the browser’s connection into ordinary SIP over UDP or TCP. Port 5061 is our encrypted TLS port and the gateway does not speak it, so the registration never completes. Port 5060 is the one that works.

#### Which password does simPRO need?
The **line password**, found in the Click2Call portal under **Voice → Line Manager** in the Password column. It is not the password you use to log in to the portal — those are two different things, and using the login password is the single most common mistake.

#### What format should the username be in?
The phone number in full international format with no plus sign and no spaces — 61755501234 rather than 07 5550 1234. Leave the optional SIP Username field blank.

#### Do calls through simPRO still get recorded and transcribed?
Yes, provided recording is switched on for that number. Recording is off by default and has to be enabled per number under **Voice** → the line → **Other Settings → Call Recording**. Recordings, AI transcripts and sentiment scores then appear under **Account → Records** alongside every other call. See [viewing call recordings](https://www.click2call.com.au/help/how-to-view-call-recordings). Australian law requires all parties to know the call is being recorded.

#### Does each employee need their own phone number?
Each simultaneous user needs their own number or extension, because the credentials are what register the softphone. Two people sharing one set will knock each other offline. Extensions are the usual way to do this — see [adding an extension](https://www.click2call.com.au/help/how-to-add-extension).

#### Can I use simPRO on my mobile as well?
The simPRO softphone runs in a browser on a computer. For mobile, register [our softphone app](https://www.click2call.com.au/help/how-to-set-up-softphone) on the same number and you will get calls in both places.

#### Do I need a SIP trunk instead of numbers?
No. simPRO registers as a device against each phone number, exactly like a desk phone or a softphone, so ordinary Click2Call numbers are what you want. A SIP trunk is for connecting a physical PBX, which simPRO is not.

# Call Flows

## Outages: Checking Network Status, Offline Alerts and Keeping Calls Coming In

Source: https://www.click2call.com.au/help/calls-during-power-or-internet-outage

Your phones need power and internet to work. Your phone system itself runs in the cloud, not in your office, so if either goes down Click2Call can still answer your calls and send them to a mobile or another number. Here’s how to check for a wider outage, get an alert when a phone drops off, and keep calls coming in.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Is there an outage? Check network status first

If calls suddenly fail for everyone, check whether there is a known incident or planned maintenance before you restart phones or call your internet provider.

- Log in to the portal and go to **Account → Network Status**.
- Click **Open full status page** to see current incidents, planned maintenance and service availability.
- Bookmark the full status page so you can check it even when you cannot log in.

If nothing is listed, the problem is more likely at your end: the power, the internet connection, the router or the phones themselves. The rest of this guide covers keeping calls coming in while that is fixed.

### Forward calls when your phones are offline

- Go to **Voice → Line Manager** and click your main number to open its Call Flow page.
- Open the **Incoming Calls** dropdown and choose **Call Forwarding**.
- Under **Forward when Offline**, tick **Enabled** and enter your mobile. Use the 04 format, for example 0412345678, not 61 or +61.
- Save.

Now, if your phones lose power or internet, callers are sent to your mobile instead of hearing nothing. For example, if a storm cuts power to your office, the desk phones drop off, the line shows as Offline and calls to your business number go to your mobile until the power is back. Set it up before you need it: it takes two minutes and costs nothing until a call is forwarded.

**What “offline” means.** Offline means nothing is signed in to the line. If the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) on a mobile, or a desk phone somewhere else, is also signed in, the line isn’t offline and this forward won’t trigger. In that case, also set **Forward on No Answer** to your mobile so calls nobody answers still reach you. The same applies if you use the [Web Phone](https://www.click2call.com.au/help/web-phone) with **Ring me when the app is closed** turned on, because that keeps your line online.

**Knowing a call was forwarded.** A forwarded call shows the caller’s number on your mobile, so it can look like a personal call. On the Call Forwarding page, tick **Play a notification to the callee at the start of the call when the call has been forwarded** to hear an announcement before you are put through.

**What it costs.** The leg out to your mobile is billed as an outgoing call to a mobile from your number. On a Business Line it uses the 300 included minutes first, then the standard mobile rate. A Business Number has no included minutes. See [Forwarding Calls to Your Mobile](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) for the other forwarding options, including work-hours schedules.

### Ring a mobile at the same time

Another option is a [ring group](https://www.click2call.com.au/help/how-to-create-ring-group) that rings your mobile along with your desk phones. Calls reach you wherever you are, whether or not the office is online. Staff out of the office can also use the Click2Call app on mobile data and still call out on the business number.

### Phone offline alerts: get told when a phone goes offline

Forwarding keeps calls moving, but you may not know the phones are down. Line Monitoring checks every 5 minutes that your desk phone, adaptor or PBX is still connected. If it goes offline, you get an email, and it can also ring a number of your choice to tell you.

**What it can watch:** desk phones, adaptors and PBXs that log in (register) with the number’s SIP details, and registered SIP trunks. It does not work for the Click2Call smartphone apps, SIP peering (direct IP) trunks, IAX2 connections or Microsoft Teams.

- Go to **Voice → Line Manager** and click the number.
- Open the **Other Settings** menu and choose **Line Monitoring**.
- Tick **Enable Monitoring for the Line**.
- Alerts go to the account holder’s email. To send them elsewhere, list the addresses in **Alert Email Address recipients**, one per line.
- Optionally, enter a number at **If the phone goes offline then dial out to this number**. It is called and a message says the line has been disconnected.
- Save.

If the number has its own **Message Playback** recording, that recording is played on the alert call instead of the standard message. See [hold music and feature order](https://www.click2call.com.au/help/hold-music-and-feature-order).

**Good to know:** For an app on a mobile, use [missed call alerts](https://www.click2call.com.au/help/how-to-set-up-missed-call-alerts) instead, so you hear about calls you did not answer. For Microsoft Teams, set an **Unavailable Forwarding Number** in the Teams line settings: see [setting up Microsoft Teams](https://www.click2call.com.au/help/how-to-set-up-microsoft-teams).

### If your own phone system (PBX) fails

If you connect your own PBX with a SIP trunk, set call forwarding on the trunk’s main number the same way. If the PBX stops answering or goes offline, calls go to the numbers you’ve chosen. A registered trunk can also be watched by Line Monitoring, so you get an email when it drops. See [Connecting your own PBX with a SIP trunk](https://www.click2call.com.au/help/sip-trunk-pbx-setup).

### Voicemail still works

Voicemail runs in the cloud too. If nobody answers, callers can leave a message and you’ll get it by email.

### Calling 000 during an outage

Desk phones in the office canDesk phones and apps on your lines can’t call 000 while the power or internet is down. Keep a charged mobile phone handy and use it for emergency calls.rsquo;t call 000 while the office power or internet is down. Keep a charged mobile phone handy and call 000 from its own phone app. See [calling 000 from a VoIP phone](https://www.click2call.com.au/blog/voip-000-emergency-calls).

### If calls still aren’t coming through

In **Voice → Line Manager**, each line has a status dot. Red means the line is offline or not registered. Click the number: the status panel shows the **IP Address** and **Last Registered** time. If Last Registered is recent and the IP address is yours, the phone is connecting. If not, restart your router first, then the phones once the internet is back.

Then ring your number from another phone and note what you hear: ringing, an engaged tone, a message or silence. If it still isn’t right, email support@click2call.com.au with the number, the time of your test call and what you heard. Setting up forwarding first means your callers still reach you while we look into it.

## Parking, Picking Up and Transferring Calls

Source: https://www.click2call.com.au/help/call-parking-pickup-transfers

Park a call and pick it up on another phone, answer a colleague's ringing phone, and transfer calls from desk phones, the Click2Call app or the Web Phone. These features work between phones on the same account and in the same calling group.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Parking a call

Parking puts a caller on hold in a numbered slot so anyone in your group can pick them up from another phone.

#### Turn parking on

- Go to **Voice → Line Manager** and click any number in the group.
- From **Other Settings**, choose **Call Parking**.
- Tick **Enable Call Parking**. Every phone on the account in the same calling group can then park and retrieve calls.
- Choose the first parking slot number (for example 200), how many slots you want, and how long a call can stay parked.
- Under **Parking Return Destination**, choose whether an unanswered parked call goes back to the person who parked it or to another number. Save.

#### Park and retrieve

| To do this | Dial |
| Park the current call | Transfer the call to *07. You hear the slot number. |
| Park in a specific slot | Transfer to *07 plus the slot, e.g. *07205 |
| Pick up a parked call | *17, then the slot number when asked |
| Pick up from a specific slot | *1 plus the slot, e.g. *1205 |

If your phone has no transfer button, dial `#0` during the call, then `*07#`.

#### Tip: park calls in a queue instead

Parked calls time out and can't be watched from a phone key. For a hold slot you can see, create a spare extension, turn on a call queue for it, and tick **Support BLF monitoring and call pickup directly from the queue**. Program a BLF key for that extension on each phone. Transfer callers to the key to hold them, and press the key on any phone to pick them up. See [Setting up a call queue](https://www.click2call.com.au/help/how-to-set-up-call-queue).

### Picking up a colleague's ringing phone

| To do this | Dial |
| Answer the latest call ringing anywhere in your group | *88 |
| Answer a call ringing on a specific phone | *89, then the number or extension |
| Shortcut for a specific phone | *89 plus the extension, e.g. *8912 |

Pickup is on for every line by default.

### Transferring a call

Most people transfer with their phone's own transfer button. You can also transfer from any phone by dialling during the call:

| Transfer type | Dial | What happens |
| Attended | #0 then the number | You speak to the other person first, and can take the call back if they don't answer |
| Blind | ## then the number | The call goes straight through without an introduction |

These keypad transfers work on incoming calls. To allow them on outgoing calls too, go to **Other Settings → Inband Call Transfers**. You can also turn them off there.

To send an unanswered blind transfer back to you, go to **Outgoing Calls → Transfer Options** and tick **Recall enabled for blind transfers**.

### Transferring calls in the Click2Call app and the Web Phone

Both can do two kinds of transfer from their own buttons. One sends the call straight through. The other lets you speak to your colleague first, so you can check they’re free before handing over.

#### On iPhone or Android

During a call in the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone), tap **Transfer**, type the number or extension to send the caller to, then choose one of two ways:

- **Transfer now:** the caller goes straight to the other number and your call ends.
- **Talk first:** your caller is put on hold and the app rings the other person. Tell them who is calling, then tap the green **Complete transfer** button to hand the caller over.

If the other person can’t take the call, hang up on them and you are back with your caller. If a second call comes in while you’re talking, tap **Answer** and the first caller is put on hold. Tap **Swap** to move between the two callers.

#### On a Windows PC or Mac

In the [Web Phone](https://www.click2call.com.au/help/web-phone), type a number in Transfer to…, then choose **Transfer** to hand the call straight over, or **Talk first** to put your caller on hold and ring the other person. Press **Complete transfer** to connect them, or **Cancel** to go back to your caller. **Swap** moves between two calls when a second one comes in.

Whichever app you use, the `#0` and `##` keypad codes still work during incoming calls, because Click2Call handles them, not the app.

## Hunt Groups: Ringing Phones One After Another

Source: https://www.click2call.com.au/help/hunt-groups

A hunt group rings a list of phones one at a time, in the order you choose, until someone answers. Use it when calls should go to your first choice of person and then move down the list. If you want several phones to ring at once instead, use a [ring group](https://www.click2call.com.au/help/how-to-create-ring-group).

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Setting up a hunt group

- Go to **Voice → Line Manager** and click the number people call.
- From **Incoming Calls**, choose **Hunt Group**.
- Tick **Enable a hunt group for this number**.
- Choose a **Time Schedule** if the group should only run at certain times, for example outside work hours.
- Set **Timeout before hunting**. This is how long the number rings on its own before the group starts.
- Enter up to 10 numbers. Each one rings for its own number of seconds before the call moves to the next.
- Save.

The numbers can be your own Click2Call numbers and extensions, or outside numbers such as mobiles. Click2Call numbers in the group are rung directly, without their own forwarding or voicemail settings.

### How the timing works: an example

Say a Brisbane accounting practice wants the principal to get the first chance at every call, then the office manager, then the principal's mobile. The main number is set to ring on its own for 5 seconds (**Timeout before hunting**), and the hunt list is:

- The principal's extension, 15 seconds.
- The office manager's extension, 15 seconds.
- The principal's mobile, 20 seconds.

A caller nobody answers rings for about 55 seconds in all (5 + 15 + 15 + 20) before the call moves on. The caller just hears ringing, or your caller tune if you've set one, while the call moves down the list. Every step adds to the wait, so keep the list short. Two or three people at 15 to 20 seconds each suits most businesses.

### Mobiles in a hunt group

A mobile in the list rings like any other step. But if the mobile's own voicemail picks up before its seconds run out, the call is answered by that voicemail and the hunt stops there. Give the mobile a shorter time than its carrier's voicemail delay, or turn the carrier's voicemail off. It's the same problem people hit when they forward calls to a mobile. See [why forwarding to a mobile loses your voicemail](https://www.click2call.com.au/help/call-flow-ring-mobile-then-voicemail).

A call answered on an outside number leaves the Click2Call platform, like a forwarded call. On a Business Line it uses the 300 included minutes first. See [what a forwarded call costs](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile). Extensions answered in the apps or on desk phones don't use minutes.

### If nobody answers

Tick **If the call fails to connect through the hunt group then try ringing the line as normal** to send unanswered calls back to the main number's usual settings, such as voicemail.

Without this tick, the call isn't passed back to the main number when the list runs out. Because numbers in the group are rung without their own voicemail, the main number's voicemail is the one that takes the message. Set it up first. See [Setting up voicemail-to-email](https://www.click2call.com.au/help/how-to-set-up-voicemail).

### Combining with a ring group

Tick **Connect to the hunt group after ringing the line and any simultaneous rings first** to ring the line and its ring group first, then move through the hunt group.

This suits a shop where the front counter phones should all ring together first, and only then should the owner and a backup be tried one at a time.

### Using a time schedule

The **Time Schedule** lets a hunt group run only when you need it. A plumber, for example, could ring the whole office during Work Hours and use a hunt group outside Work Hours to ring the on-call technician first and a backup second. Schedules use the time zone in the line's profile, which starts on Brisbane time, so check it if you're in another state. See [Configuring business hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

### If the hunt group doesn't start

- **Another feature takes the call first.** Each number runs its features in a fixed order, and the hunt group comes last. Call forwarding, do not disturb, a call queue or an auto attendant on the same number all act before it. See [which setting wins](https://www.click2call.com.au/help/hold-music-and-feature-order).
- **The schedule is wrong.** Check the time schedule and the time zone in the line's profile.
- **A mobile's voicemail answers.** Shorten that step, as described above.

Test from a phone outside the business, such as your mobile, and let the call run to the end of the list so you hear what callers hear.

### Hunt group, ring group or queue?

| Feature | Best for |
| Ring group (Simultaneous Ring) | Ringing several phones at once |
| Hunt group | Ringing people one after another, in a fixed order |
| Call queue | Holding callers with music until an agent is free |

## Do Not Disturb and Call Screening

Source: https://www.click2call.com.au/help/do-not-disturb-and-call-screening

Do not disturb stops your phone ringing and sends callers to voicemail, a busy tone or another number. Call screening asks callers to say their name first, so you can decide whether to take the call.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Turning on do not disturb

You can switch it on in three ways:

- Press the DND button on your phone, if it has one and was set up through the portal.
- Dial `*78` to turn it on and `*79` to turn it off.
- In the portal, open the number, choose **Incoming Calls → Do not Disturb** and tick **Enable Do not Disturb Service**.

#### Choose where calls go

| Setting | What it does |
| Play Busy Tone | Callers hear busy instead of going to voicemail |
| Do not Disturb Forwarding Number | Sends calls to another number while DND is on |
| Time Schedule | Turns DND on only at certain times |
| Apply DND before all other features | DND also blocks the auto attendant, queues and conferencing on this number |
| Also apply DND when part of a ring group or queue | Stops ring group and queue calls too. By default they still ring |

#### Showing DND on colleagues' phones

When DND is on, BLF keys watching your line turn red. This only works when the time schedule is **At all times**.

You can use this to show forwarding too. Set a DND forwarding number instead of normal call forwarding. Your DND key then turns forwarding on and off, and colleagues see the red light while it's on.

If you set up a phone by hand, set its DND on code to `*78` and off code to `*79` so the light follows the button.

#### Example: quiet time with a fallback

A physiotherapist who treats patients every morning can set up one of the custom time schedules for 08:00 to 12:00, choose it as the DND **Time Schedule**, and enter the reception extension as the **Do not Disturb Forwarding Number**. Her calls go to reception while she's with patients and ring her own phone again in the afternoon, with nothing to remember. Schedules are set under **Other Settings → Time Schedules**. See [Configuring business hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

For a closure on set dates, such as the Christmas break, see [closing for holidays](https://www.click2call.com.au/help/how-to-close-for-holidays).

#### Why DND didn't stop a call

- **The call came through a ring group or queue.** By default those calls still ring a phone that's on DND. Tick **Also apply DND when part of a ring group or queue** to stop them too.
- **The number has an auto attendant, queue or conference.** Those run before DND. Tick **Apply DND before all other features** to put DND first.
- **The time schedule isn't what you expect.** Schedules run on the time zone in the line's profile, which starts on Brisbane time.

It works the other way too. DND runs before call forwarding, simultaneous ring and hunt groups, so while DND is on those don't happen. To send calls somewhere while you're on DND, use the DND forwarding number rather than a separate forward. The full order is in [which setting wins](https://www.click2call.com.au/help/hold-music-and-feature-order).

### Screening calls

- Open the number and choose **Incoming Calls → Call Screening**.
- Pick who to screen: anonymous callers, all callers, forwarded calls only, overseas callers, or overseas and anonymous callers.
- Choose a time schedule and save.

Screened callers are asked to say their name. Your phone plays it to you, and you choose to accept or reject the call. From a phone you can also dial `*32` to screen anonymous callers, `*33` to screen all callers, and `*34` to turn screening off.

#### Which callers to screen

A sensible starting point is to screen only anonymous callers, or overseas and anonymous callers. That catches many unwanted calls while genuine customers, who usually show their number, ring straight through. Screening all callers suits a sole trader who wants to know who's calling before every call, but it slows down every customer, so use a time schedule if you only need it at certain times.

Screening asks; blocking refuses. Callers you have blocked, and anonymous callers if you've ticked **Reject all anonymous calls?**, are turned away before screening is reached, because call rejection is the first feature a number runs. If one number keeps calling, block it instead with `*60` followed by the number. See [Stopping ghost and spam calls](https://www.click2call.com.au/help/ghost-and-spam-calls).

## Conference Calls: Rooms, Meetings, Conference Numbers and Dictation

Source: https://www.click2call.com.au/help/conference-calls

Click2Call gives you two ways to run a conference call: the conference room in the portal, with scheduled meetings and email invitations, or one of your own numbers turned into a conference bridge. Any number can also become a dictation recorder.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Two ways to hold a conference call

- **A conference room** in the portal’s **Conferencing** menu. People join by phone with a PIN or from a browser with a link, and you can schedule meetings that email invitations for you. Best for planned meetings with people outside your business.
- **A conference number**: one of your own numbers set up as a bridge in Line Manager. Callers just ring it. Best for a standing dial-in line, and it records each conference for you.

### Conference rooms: join by phone or browser

Every account has a conference room in the portal’s **Conferencing** menu. You don’t need a spare number for it. Go to **Conferencing → Rooms**. Your room shows:

- **Moderator PIN** and **Guest PIN**, each with a link you can copy.
- **Audio Bridge Number** to dial in: +64 9 242 0777. This is a New Zealand number, so from Australia it is an international call.
- **Conference Access Link** to join from a browser, with no call charges.

The included room is a **Lite Conference**: up to 5 people and no recordings. Click **Upgrade** for a larger room with recordings. Share the Guest PIN or link with your guests and keep the Moderator PIN for yourself. For guests in Australia, the browser link is usually the better choice, because it avoids the international call.

### Schedule a meeting and send invitations

- Go to **Conferencing → Meetings** and click **Schedule a new meeting**.
- Choose the room, add a description, the date and the start and end time.
- Choose the **Invitation Link Type**: a direct link (no PIN), or a link that asks for the PIN.
- Choose **Meeting Access**: guests can join at any time, only between the start and end, or from 5 minutes to 1 hour before.
- Choose whether to email participants and send a reminder (5 minutes to 1 hour before).
- Optionally set PINs for this meeting only; otherwise the room PINs are used.
- Add the email subject, the organiser (who gets moderator access and receives replies), and each participant with Guest or Moderator access. Save.

### Groups for regular meetings

For a meeting that repeats with the same people, such as a weekly team catch-up, go to **Conferencing → Groups** and click **Create a conference group**. Name it, choose its room, and add each participant with their default access level. Then choose the group when you schedule each meeting, instead of adding everyone again.

### Conference numbers: turn a phone number into a conference bridge

Any Click2Call number can become a conference bridge. Callers dial the number, enter a PIN if you’ve set one, and join the call together. Use a spare extension or number for this, because every call to it goes into the conference. Unlike the room’s bridge number, it can be a local Australian number, so callers here pay a normal call rate.

- Go to **Voice → Line Manager** and click the number.
- From **Incoming Calls**, choose **Conferencing & Dictation**.
- Under **Select conference type**, choose **Audio conferencing enabled on this line**.
- Set a **Guest PIN** and a **Supervisor PIN** if you want them. Without a PIN, anyone who rings the number joins.
- Choose whether all callers can join, or only the numbers you list (one per line, with area code).
- Save.

### Conference number recordings

Conferences are recorded by default and emailed to you as an MP3 when they end. Tick **Disable conference recordings** to stop this. Let participants know the call is recorded.

### Keypad controls during the conference

| Press | To |
| *1 | Mute or unmute yourself |
| *2 | Lock or unlock the room |
| *3 | Remove the last person who joined |
| *4 / *6 | Turn the conference volume down / up |
| *7 / *9 | Turn your own volume down / up |

### How many people can join?

On a conference number, each person uses one of your account’s channels, so the limit is your channel count. See [Plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels). The included Lite Conference room takes up to 5 people.

### Dictation

Choose **Turn this number into a voice dictation recorder** instead, and callers' messages are recorded for you. You can also dial `*64` from your own phone to record a dictation and get the transcript by email.

## Controlling Outgoing Calls: Call Barring, PIN Codes and Call Assignment

Source: https://www.click2call.com.au/help/outgoing-call-pin-and-call-assignment

Three settings on each number control what calls it can make. Call barring blocks whole types of outgoing call, such as overseas or mobiles. A PIN code lets those calls through only for people who know the code. Call assignment on a shared phone asks for the caller's extension, so each call is billed and reported against the right person.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Which control to use

All three live on the same **Outgoing Calls** menu for a number in **Voice → Line Manager**. They do different jobs, and you can use them together.

| Setting | What it does |
| Call Barring | Stops a call type completely. Nobody on that line can make it. |
| PIN Code | Lets the call through only after the caller enters the PIN. |
| Call Assignment | On a shared phone, asks who is calling so the call goes out with their caller ID and is billed to them. |

For example, a lobby phone might have every outgoing call barred except local ones. An office phone might need a PIN for overseas calls, so only the manager can make them. A warehouse phone shared by five staff might use call assignment, so the call reports show who called whom.

### Call barring: block outgoing call types

- Go to **Voice → Line Manager** and click the number or extension. From the **Outgoing Calls** menu, choose **Call Barring**.
- Tick **Enable the call Barring feature for this line**.
- Tick at least one of the options below. Barring does nothing until one is ticked.
- Save.

| Option | Blocks |
| Block Non-Local Calls | Calls outside the local area. Emergency and toll-free calls still work unless blocked below. |
| Block all Fixed Line Calls | Calls to landlines. |
| Block all Mobile Calls | Calls to mobiles. |
| Block all Toll Free Calls | Calls to 1800 and other free-call numbers. |
| Block all Emergency Calls | Calls to emergency services. Not recommended. |
| Block all Overseas Calls Except Australia | International calls, apart from Australian numbers. |
| Block all All Overseas Calls | Every international call. |
| Block ALL Outgoing Calls | Every outgoing call. Emergency calls still work unless blocked above. |

Barring set on one number applies to that number only. To block call types for a whole group of lines at once, use a line profile instead. Profiles have **Overseas Calls Blocked**, **Block Expensive Calls** and their own **Call Barring** setting, which apply to every line on the profile. A number’s own barring then applies on top of its profile. See [line profiles](https://www.click2call.com.au/help/line-profiles-and-time-zone).

Leave emergency calls open on any phone a person might pick up in a hurry. Blocking them is almost never the right choice for a business.

### Requiring a PIN for outgoing calls

- Go to **Voice → Line Manager** and click the number.
- From **Outgoing Calls**, choose **PIN Code & Call Assignment**.
- Tick **Enable Authorisation PIN code for outbound calls** and set a **PIN Code**.
- Under **Prompt for authorisation PIN code**, choose which calls need it. The choices are listed below.
- Save.

You can require the PIN for:

- all calls
- toll calls only (local calls go straight through)
- mobile and overseas calls
- overseas calls only
- overseas calls except Australia
- expensive overseas destinations

After dialling one of the chosen call types, the caller is asked for the PIN. Calls that don’t need it go straight out. Choose a PIN that isn’t the extension number, the phone number or an easy run like 1234, and change it when a staff member who knew it leaves.

### Call assignment on a shared phone

- Open the shared phone’s number. For a PBX on a SIP trunk, use the trunk’s main number.
- Choose **Outgoing Calls → PIN Code & Call Assignment**.
- Tick **Call Assignment Mode** and save.

Now, after dialling, the caller is asked for their extension. The call then goes out with that person’s caller ID and is billed to them. Their extension must be on the same account and in the same calling group. If their extension has its own PIN, they’re asked for it too. See [extension numbers and calling groups](https://www.click2call.com.au/help/extension-numbers-and-groups) for how groups work.

#### One code per person

Tick **Treat the extension as the PIN code during call assignment** to ask for a PIN instead. Create a free extension for each person, and their extension number becomes their personal code. Use longer extension numbers if you do this, so the codes are harder to guess.

### If something isn’t working

- **Barring is on but calls still go out.** Check that at least one option is ticked under Call Barring, and that you changed the number the phone actually uses.
- **A call type is blocked that you didn’t block.** Look at the line profile as well as the number. Profile settings such as Overseas Calls Blocked apply even when the number’s own barring is off.
- **Call assignment rejects an extension.** The extension must be on the same account and in the same calling group as the shared phone.
- **Calls show the wrong caller ID.** Without call assignment, calls use the number’s own caller ID. See [setting outbound caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id).

**Good to know:** Blocking overseas calls you never make is one of the simplest ways to limit toll fraud. Click2Call also watches high-risk overseas calls for you. See [Toll Fraud Protection](https://www.click2call.com.au/help/toll-fraud-protection) for the other settings worth checking.

## Calling Through Your Business Number While Away

Source: https://www.click2call.com.au/help/remote-call-back-and-dial-tone

Remote dial tone and remote call back let you make calls through your Click2Call number from another phone, such as your mobile. The person you call sees your business number, and the call is charged to your Click2Call account at its normal rates instead of your mobile plan.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Remote dial tone

You call your business number, enter a PIN, and get a dial tone to call out.

#### Set it up

- Go to **Voice → Line Manager**, click the number, and choose **Other Settings → Remote Dial Tone**.
- Tick **Enable remote dial tone service**.
- Choose whether only listed numbers or all callers get dial tone. Listing your mobile is safest.
- Enter your phone numbers, one per line with area code.
- Set a **PIN**. The service doesn't work without one.
- Save.

#### Use it

Call your business number from a listed phone, enter your PIN, wait for the dial tone and dial.

The call you make into your business number is an ordinary call on your mobile plan. The call out from the dial tone is charged to your Click2Call account. On a Business Line it uses the number's 300 included minutes first. The person you ring sees your business number, set by the number's [outbound caller ID](https://www.click2call.com.au/help/how-to-set-outbound-caller-id).

#### Is it the right tool?

If you have mobile data, the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) is usually simpler. It makes calls that show your business number with no PIN or second dial. Remote dial tone earns its place when data is poor, such as on a rural job site, or when you're using a phone that doesn't have the app.

### Remote call back

You call your business number and hang up when it rings. Click2Call calls you back with a dial tone. This saves the cost of your outgoing call, which helps when you're overseas.

#### Set it up

- Open the number and choose **Other Settings → Remote Call Back**.
- Tick **Enable remote call back service**.
- Choose selected callers or all callers. A PIN is required if you allow all callers.
- List the numbers to call back, one per line with area code.
- Optionally set a delay before the call back, or a fixed number to always call back.
- Save.

#### Example: a week in Bali

A Brisbane bookkeeper travelling with her Australian mobile lists it for remote call back. When she needs to ring a client, she calls her business number and hangs up as soon as it rings. Click2Call calls her mobile back, she enters her PIN if one is set, and dials the client. The client sees her business number. The call back to her mobile and the call to the client are both charged to her Click2Call account at its normal rates. Her mobile plan may still charge for receiving calls while roaming, so check that before you travel.

### How these fit with your other settings

Remote dial tone and remote call back run second and third in each number's feature order. Only call rejection comes before them, so they act ahead of menus, queues, ring groups and forwarding. That's why the listed numbers matter: a call from a listed phone is handled by these features, not by your team's phones. See [which setting wins](https://www.click2call.com.au/help/hold-music-and-feature-order).

### Keep it secure

These features place calls billed to your account. Always set a PIN, list only your own numbers, and turn the feature off when you don't need it. See [Stopping ghost and spam calls](https://www.click2call.com.au/help/ghost-and-spam-calls) for more security tips.

- **Avoid “all callers”.** It leaves the PIN as the only thing between a stranger and your account. Choose listed numbers whenever you can.
- **Use a PIN that isn't obvious.** Not 1234, and not part of the phone number.
- **Block overseas calls you don't make.** Call barring on the number stops calls to overseas destinations, which is where fraudsters send them.
- **Check your call records.** Look in Reports for calls you don't recognise, and contact support straight away if you find any.

Click2Call also watches every account for unusual overseas calls and sudden jumps in spending. See [Protecting your account from toll fraud](https://www.click2call.com.au/help/toll-fraud-protection).

## Group Calls and Paging

Source: https://www.click2call.com.au/help/group-call-and-paging

A group call rings up to 20 people at once and joins everyone who answers into one call. Paging mode turns it into an announcement: phones answer on speaker automatically and only one person talks.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

We recommend setting this up on a spare extension. Otherwise every call to the number starts a group call. Extensions are free, so you can make one for each group, such as one for the managers and one for the warehouse. See [Adding a new extension](https://www.click2call.com.au/help/how-to-add-extension).

### Group call or page?

- **Group call:** everyone who answers can talk. Good for a quick huddle, such as the owner calling three depot managers at once to sort out tomorrow's jobs.
- **Page:** phones answer on speaker and only the announcer is heard. Good for “Customer waiting at the front counter” or “Dave, line 2 for you” across a workshop or warehouse.

### Setting up a group call

- Go to **Voice → Line Manager**, click the extension, and choose **Incoming Calls → Group Call or Page**.
- Enter a **Group Name** and up to 20 members.
- Tick **Enable Group Call for all incoming calls to this number**.
- Choose a time schedule if needed, and save.

Now anyone who dials the extension starts the group call. From a phone registered to that number, you can also dial `*48`.

### Setting up paging

Set up the group as above, then also tick:

- **Paging Mode**, so members' phones answer automatically on speaker, if the phone allows it.
- **Mute all users on the call/page except for member 1 and the group call initiator**, so only the speaker is heard. Everyone is disconnected when they hang up.

Set **Member 1** to the person who makes most announcements.

### Example: paging a warehouse

A Perth parts supplier has reception at the front and four desk phones in the warehouse. It creates a spare extension named Page Warehouse, adds the four warehouse phones as members, makes reception Member 1, and ticks **Paging Mode** and the mute option. Reception dials the extension, the warehouse phones pick up on speaker, and reception says who is waiting. When reception hangs up, the page ends on every phone.

To make a page one press, add a **Speed Dial** key for the paging extension on the desk phones that make announcements. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys).

### Other options

| Option | What it does |
| Do not connect the group call initiator | The caller isn't joined to the call and hears "call activated" |
| Follow call flow logic for Group Member 1 only | Uses member 1's settings, for example to play a recorded message to the group |

To control who can start a group call, add a whitelist to the number under **Incoming Calls → Blacklist and Whitelist Options**.

### If it doesn't work as expected

- **Phones ring instead of answering on speaker.** Automatic answer depends on the phone, and not every phone or app allows it. Check the phone's manual for an auto-answer or intercom setting.
- **Every call to your main number starts a group call.** The group was set up on a number customers call. Move it to a spare extension.
- **Someone can't start the group call.** Check whether a whitelist is set on the number and whether their number is on it.
- **Some members don't join.** A member whose phone or app is offline can't be connected. In **Voice → Line Manager**, an offline phone shows as Offline.

Each member is connected by their own call, so a big group can use several of your account's channels at once. If staff can't make calls during a group call, see [Plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels). For a meeting people dial into, use a [conference number](https://www.click2call.com.au/help/conference-calls) instead.

## Hold Music, Caller Tunes, Message Playback and Which Setting Wins

Source: https://www.click2call.com.au/help/hold-music-and-feature-order

You can replace the ringing callers hear with your own music or message, upload your own music on hold, and play a short recorded message before a call connects. This guide covers all three, and explains why one setting can override another on the same number.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Caller tunes and hold music

- Go to **Voice → Line Manager**, click the number, and choose **Other Settings → Media Options**.
- Choose a **caller tune** to play instead of ringing, or upload your own MP3.
- Adjust the volume of your tune and of the background ringing.
- Upload your own music on hold if you want it.
- Save.

Tick **Disable all caller tunes** to go back to normal ringing, or **Disable all Music on hold** to play simple ringing while callers are on hold. There's no extra charge for either.

A caller tune plays while the call is ringing your phones, so callers hear your music or message instead of a plain ring tone. Music on hold plays when someone puts a caller on hold. Keep both short and simple: a caller may hear the same few seconds many times, and a message that names a sale or a date goes stale quickly.

Call queues have their own **Music on Hold** and **Queue Announcement** uploads on the queue settings page, for callers waiting in a queue. See [Setting Up a Call Queue](https://www.click2call.com.au/help/how-to-set-up-call-queue).

### Message playback: play a message before a call connects

Message Playback plays a short recorded message to every caller before their call goes through, for example “Calls are recorded for training”, a privacy notice, or a notice about holiday hours. It plays before any menu or voicemail, so every caller hears it.

- Go to **Voice → Line Manager** and click the number or extension. From the **Incoming Calls** menu, choose **Message Playback**.
- Tick **Enable message playback feature on this line**.
- Choose the **Time Schedule**: at all times, or during or outside one of your schedules (work hours, available hours and so on).
- Optionally set **Seconds to wait after playing playback message** before the call continues.
- Save.

To record the message:

- From your desk phone or app, dial `*35` and follow the prompts. Dial `*36` to hear it back.
- Or click **Click here to upload a WAV or MP3 file** on the same page.
- Or use the link on that page to record it by calling from another phone.

To write the message and have it read in a natural voice, make the file with [AI Speech](https://www.click2call.com.au/help/how-to-use-ai-speech) and upload it. The **Time Schedule** lets one number do different jobs: a Brisbane clinic could play “We’re closed for the Christmas break until 5 January” only outside work hours, and play nothing during the day. Set the schedules first under [business hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

A recording notice is the most common use. To comply with Australian law, callers must know a call is recorded. Message Playback does that for every caller on the number; the call recording settings have their own announcement option too. See [Call Recording](https://www.click2call.com.au/help/how-to-view-call-recordings). Use one or the other, not both, or callers hear the notice twice.

Keep the message under about 10 seconds. Every caller hears it on every call, including regular customers, and a long message before any ringing makes the line feel slow.

### Why one setting overrides another

Each number runs its features in a fixed order, and the first one that applies handles the call. For example, if call blocking and call forwarding are both on, blocking wins.

| Order | Feature |
| 1 | Call rejection (blocked and anonymous callers) |
| 2 | Remote dial tone |
| 3 | Remote call back |
| 4 | Conferencing |
| 5 | Auto attendant |
| 6 | Call queue |
| 7 | Do not disturb |
| 8 | Call screening |
| 9 | Forward all calls |
| 10 | Simultaneous ring |
| 11 | Hunt group |

Do not disturb can be moved above the auto attendant, queues and conferencing with **Apply DND before all other features**. See [Do not disturb and call screening](https://www.click2call.com.au/help/do-not-disturb-and-call-screening).

Two examples of the order in practice. If a number has an auto attendant and **Forward all calls** both switched on, callers get the menu, because the auto attendant comes first; the forward never happens. If a number has a call queue and a hunt group, the queue handles the call. When a setting seems to be ignored, look higher up the list for a feature that is also on.

## Stopping Ghost and Spam Calls

Source: https://www.click2call.com.au/help/ghost-and-spam-calls

If your phone rings and nobody is there, or you get calls from numbers like "100" or "blocked" several times a day, there are two possible causes. Which one you have decides the fix, and the call records tell you which.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Step 1: check whether the calls came through Click2Call

#### Look in Records

Log in to the portal and open Account → Records. Find the times the ghost calls rang.

#### If the calls are listed

They are real calls from the phone network — usually robocallers or an overseas call centre. Go to the next section.

#### If the calls are NOT listed

Something on the internet is calling your phone directly, bypassing Click2Call. Skip to "Calls that don't appear in Records".

### Calls that appear in Records: block or screen them

- **Block specific numbers**: Voice → Line Manager → click the number → Incoming Calls → Blacklist and Whitelist Options → enter the numbers in Blacklisted or Whitelisted Callers (one per line, with area code; * works as a wildcard), leave Matching Caller Action on Blacklist Applied → Save. From a handset you can also dial *60 followed by the number to block it, and *80 followed by the number to unblock it.
- **Reject anonymous callers**: on the same page, tick Reject all anonymous calls? Star codes: *77 on, *87 off.
- **Other options on the same page**: Reject all calls from overseas?, and Block all mobiles from calling this number? (callers hear a message saying mobiles are blocked). You can also send blocked callers to a forwarding number instead of a busy tone.
- **Screen callers**: Incoming Calls → Call Screening makes callers say their name first, and you choose whether to take the call. Star codes: *32 screen anonymous callers, *33 screen all callers, *34 turn screening off.
- **Persistent nuisance callers**: contact support with the times and numbers and we'll check for you whether they can be blocked at the network level.

### Calls that don't appear in Records: lock down your network

These come from automated scanners on the internet that look for phones listening on ports 5060 and 5061 and try to call them. They mean your phone or PBX is reachable from the internet, usually because of a port-forwarding rule on your router.

#### Why this matters

Besides the nuisance, these scans are attempts to break into a PBX and use it to make expensive international calls at your cost.

#### What to do

- Remove any port-forwarding rules on your router that send ports 5060 or 5061 to a phone or PBX. Click2Call does not need them.
- If your PBX genuinely needs to be reachable (for example, it uses SIP Peering), restrict those ports with a firewall rule so only sip.click2call.com.au can reach them.
- Switch the device to TLS or port 50600 (see [SIP Settings for Desk Phones, Adapters and PBX Systems](https://www.click2call.com.au/help/sip-settings-for-devices-and-pbx)).
- Change the line password in Voice → Line Manager and update your devices.

## Star Codes: Control Your Phone from the Handset

Source: https://www.click2call.com.au/help/star-codes

You can change many settings by dialling a code from any phone on your account, without logging in to the portal. Where you see xxx, enter a phone number (or a number of seconds, where stated).

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Voicemail

| *55 | Open your voicemail |
| *50 | Play your unavailable greeting |
| *58 | Record your unavailable greeting (press # to finish) |
| *59 | Record your busy greeting (press # to finish) |
| *52 | Turn voicemail on |
| *53 | Turn voicemail off |

### Call forwarding and simultaneous ring

| *72xxx | Forward all calls to xxx (*72 alone turns it back on to the last number) |
| *73 | Stop forwarding all calls |
| *92xxx | Forward unanswered calls to xxx |
| *93 | Stop forwarding unanswered calls |
| *90xxx | Forward calls when busy to xxx |
| *91 | Stop forwarding when busy |
| *82[1–6]xxx | Set and turn on saved forward 1–6 |
| *83[1–6] | Turn off saved forward 1–6 |
| *561xxx / *562xxx / *563xxx | Also ring xxx (simultaneous ring 1, 2 or 3) |
| *571 / *572 / *573 | Stop simultaneous ring 1, 2 or 3 |
| *54n | Ring for n seconds before diverting |
| *38 / *39 | Record / remove the message played to whoever you forward a call to. Or tick Play a notification to the callee at the start of the call when the call has been forwarded at the bottom of the Call Forwarding page, and they hear “call-forwarding” before the call connects. |

### Do not disturb, privacy and blocking

| *78 / *79 | Do not disturb on / off |
| *30 / *31 | Hide your caller ID on all calls / show it again |
| *67xxx | Call xxx with your caller ID hidden |
| *65xxx | Call xxx with your caller ID shown |
| *77 / *87 | Reject anonymous callers on / off |
| *60xxx / *80xxx | Block / unblock number xxx |
| *32 / *33 / *34 | Screen anonymous callers / screen all callers / screening off |

### Call queues

| *45 / *46 | Hot desk log in / log out (*45xx to log in as extension xx) |
| *70 | Log in to all your queues |
| *70xx | Log in to queue xx (its extension or number) |
| *71 | Log out of all queues |
| *71xx | Log out of queue xx |

### Auto attendant and AI receptionist

| *22 / *23 | Record / play your auto attendant menu |
| *26 / *25 | Turn the auto attendant on / off |
| *62 / *63 | Record / play your AI receptionist message |

### During a call

| ## | Blind transfer (then dial the number) |
| #0 | Attended transfer (talk first, then hang up to connect) |
| *1 | Start or stop recording this call |
| *3 / *4 | Pause / resume recording |
| *0 | Disconnect |

### Other handy codes

| *69 | Call back your last caller |
| *66 | Redial the last number you called |
| *51 | Hear who last called you |
| *61 / *81 | Call waiting on / off |
| *07 | Park a call (you'll hear the parking slot number) |
| *17 | Pick up a parked call (*1xxx for a specific slot) |
| *88 / *89 | Pick up a call ringing in your group / a specific phone |
| *64 | Record a dictation — the transcript is emailed to you |
| *24 | Talk to the Click2Call AI assistant |
| *74n | Program one-digit speed dial n (2 to 9) from the phone. See speed dials |

## Ring Your Mobile and Still Get Voicemail

Source: https://www.click2call.com.au/help/call-flow-ring-mobile-then-voicemail

: Why Call Forwarding Breaks It

A common setup that quietly does not work: forward the business number to a mobile, then wonder why voicemail never arrives and why the mobile ring time cannot be changed. Here is what is happening and the setup that does what you want.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Why a forward loses your voicemail

When a call is forwarded to an external mobile, the call **leaves the Click2Call platform**. From that moment your mobile's own no-answer timer applies, and if nobody picks up it is your mobile carrier's voicemail that answers, not ours.

Two things follow, and both surprise people:

- The **Call Ringing Time** on your line does not control how long the forwarded mobile rings. That setting governs your line, not a call that has already left.

- Adding a voicemail step after the forward does nothing, because the call is gone before it gets there.

If you are trying to build a flow like *ring the app, then ring my mobile, then take a message*, plain Call Forwarding cannot deliver it.

### The setup that works

Use Simultaneous Ring instead. It rings the mobile alongside your app while keeping the call on our platform, so our voicemail can still answer.

- Go to **Voice** then **Line Manager**, and click the number you want to change.

- Open **Incoming Calls** then **Call Forwarding**, and turn off any busy, no-answer or unreachable rules pointing at your mobile. While a no-answer forward is active, unanswered calls go to the mobile instead of voicemail.

- Open **Incoming Calls** then **Simultaneous Ring**. On Simultaneous Ring #1, tick Enable, enter your mobile number, and choose when it applies. You can set a delay in seconds so your app rings first and the mobile joins a few seconds later. Up to ten numbers can ring together.

- Open **Incoming Calls** then **Voice Mail**. Set **Call Ringing Time (in seconds)** to cover the whole ring period you want before voicemail answers, and enter an address in **Send a copy of my voicemail messages to the following email address**.

### Three things worth knowing

Simultaneous Ring gives you one total ring period rather than a separate count for the app and then the mobile. You choose how long everything rings before voicemail takes over, not a precise handover between devices.

Check your mobile's own voicemail delay as well. If your carrier answers after 15 seconds and you have set a 25 second ring time here, your carrier will take the message before our voicemail gets the chance. Either raise the carrier delay or turn its voicemail off.

If you keep a plain forward to your mobile, you can still tell those calls apart from personal ones. Tick **Play a notification to the callee at the start of the call when the call has been forwarded** at the bottom of the Call Forwarding page, and whoever answers hears “call-forwarding” before the call connects. To play your own message instead, dial *38 to record it (*39 removes it).

### Still not behaving?

Email support@click2call.com.au with the number you are working on and what you hear when you test it. We can look at the line configuration directly and tell you what is actually set.

## Setting Up a Call Flow

Source: https://www.click2call.com.au/help/how-to-set-up-call-flow

/ IVR

A call flow (also called an IVR or auto-attendant) is a menu system that greets callers and routes them based on the option they press. For example: 'Press 1 for Sales, Press 2 for Support.' This guide walks you through building one.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Setting Up a Call Flow, Step by Step

1

#### Log in to the Portal

Navigate to portal.click2call.com.au and sign in with your user credentials.

2

#### Select Your Phone Number or Extension

Click the **Voice** tab in the main navigation. From the left-hand menu, select the specific phone number or user extension you want to configure.

3

#### Choose Auto Attendant for Incoming Calls

In the main settings area for your chosen line, find the **Incoming Calls** dropdown menu and select **Auto Attendant** from the list of options.

4

#### Enable and Program Your Menu Options

Tick the **Enable auto attendant feature on this line** checkbox. Now you can program the call flow by assigning a destination (like an extension or external number) to each digit (1, 2, 3, etc.). Click **Save** at the bottom of the page when you are finished.

5

#### Set Up Your Greeting Message

After saving, go back into the Auto Attendant settings. You will now see options to set up your greeting. You have two main choices:

- **Record manually:** Dial *22 from your handset to record the menu, and *23 to play it back.

- **Upload a file:** Click the button to upload a pre-recorded audio file.

6

#### Uploading a Pre-Recorded Greeting

If you choose to upload a file, you will be taken to the Media page. Ensure you are in the **Auto Attendant** folder, then choose your MP3, WAV, or M4A file and click **Upload File(s)**.

Pro Tip: Use AI Speech to Create Your Greeting

For a professional-sounding message, you can use our built-in [AI Speech](https://www.click2call.com.au/help/how-to-use-ai-speech) tool (found under the AI menu) to generate a high-quality recording from text. Simply type your message, generate the voice, and download the audio file to upload here.

7

#### Test Your Auto Attendant

Wait a couple of minutes for the settings to apply across the network. Then, call your phone number from an external line (like your mobile) to hear the greeting and test that your menu options route correctly.

### Plan the Menu Before You Build It

Callers remember three or four options at most, so keep the menu short and put the most common reason for calling first. Write the script down, then build the options to match it. A Sunshine Coast plumbing business might use:

“Thanks for calling Coastline Plumbing. For a new job or a quote, press 1. For a job we’re already working on, press 2. For accounts, press 3. If you know the extension of the person you’re after, you can dial it now.”

Callers can enter an extension at the auto attendant, so number your extensions in a way that is easy to say in the greeting, for example 11 to 19 for sales. See [Extension numbers, calling groups and caller names](https://www.click2call.com.au/help/extension-numbers-and-groups). A greeting of 20 to 60 words is usually long enough.

### Where Each Option Can Go

Each digit points at an extension or an outside number, such as a mobile. To have an option ring a whole team, point it at a line that has its own [ring group](https://www.click2call.com.au/help/how-to-create-ring-group), [hunt group](https://www.click2call.com.au/help/hunt-groups) or [call queue](https://www.click2call.com.au/help/how-to-set-up-call-queue). That line then handles the call with its own settings and its own voicemail.

From a phone on the account you can also turn the menu on and off without the portal: dial *26 to turn the auto attendant on and *25 to turn it off. *22 records a new menu message and *23 plays it back.

### How the Menu Fits With Other Settings

Each number runs its features in a fixed order, and the first one that applies handles the call. The auto attendant sits fifth, after call rejection, [remote dial tone, remote call back](https://www.click2call.com.au/help/remote-call-back-and-dial-tone) and [conferencing](https://www.click2call.com.au/help/conference-calls). Call queues, do not disturb, call forwarding, simultaneous ring and hunt groups on the same number come after it, so they don't run while the menu is on. Two settings can jump ahead of it:

- **Apply DND before all other features** on the Do not Disturb page. With a time schedule or closure dates, callers skip the menu and reach voicemail or your divert number while you are closed. See [closing for holidays](https://www.click2call.com.au/help/how-to-close-for-holidays).

- **Forward Before all other features** on the Call Forwarding page, which lets a forward win over the menu.

The full list is in [which setting wins](https://www.click2call.com.au/help/hold-music-and-feature-order).

### If the Menu Doesn’t Work

- **Callers press a number and nothing happens:** the keypad tones aren't being recognised. If it happens from your own desk phone or PBX, set its DTMF mode to RFC 2833. If only certain callers have the problem, it is usually at their end. See [Keypad presses not recognised](https://www.click2call.com.au/help/dtmf-keypad-presses-not-working).

- **The old greeting still plays:** wait a couple of minutes, and check the new file is in the **Auto Attendant** folder on the Media page.

- **Callers skip the menu:** check whether do not disturb or a forward set to run before all other features is on.

Would you rather callers said what they need instead of pressing a number? The [AI Receptionist](https://www.click2call.com.au/ai-receptionist/) works like a menu, but callers speak, and it is included free on every Click2Call number.

## Setting Up a Call Queue

Source: https://www.click2call.com.au/help/how-to-set-up-call-queue

A call queue holds callers while your team is busy, instead of letting the phone ring out or returning an engaged tone. Callers hear your music and your announcements, and are told where they are in the queue. This guide covers enabling a queue on a line, adding agents, and every setting that affects what the caller experiences.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

### Setting Up a Call Queue, Step by Step

1

#### Enable the queue on the line

In the portal, open the **Voice** tab and select the number or extension you want the queue to apply to. That opens the **Call Flow** screen for that line.
Open the **Incoming Calls** dropdown and choose **Call Queue**. This is the same menu that holds Voice Mail, Call Forwarding, Simultaneous Ring, Hunt Group, Auto Attendant and AI Attendant — so the queue becomes what that line does with an incoming call, in place of whichever behaviour was set before.

The Call Queue settings open. Tick **Call Queue Enabled on this line**, then set the **Time Schedule** below it. Leave it as At all times for a permanently active queue, or pick a schedule so the queue only runs during opening hours.
A queue is set per line, not per account — your main published number can queue while a direct line rings straight through. Because it is chosen from the Incoming Calls menu, enabling a queue replaces the previous incoming-call behaviour on that line rather than running alongside it.

2

#### Add your agents

Add each team member who should answer queued calls to the numbered agent list. The numbering is the order agents are tried — which matters for every strategy except Ring All, where everyone rings at once.
Leave unused slots as -- Not Set --. You can change the list at any time without affecting callers already waiting.

The dropdown lists your extensions by name and login, along with any voicemail destinations on the account — so a slot can point at a mailbox as well as a person.

3

#### Choose the strategy and ring timers

Pick a **Queue Strategy**. **Ring All** rings every agent simultaneously and is the usual choice for a small team.
Then set the timers:

- **Agent Timeout** — how long each agent’s phone rings, between 5 and 60 seconds. 15 is a sensible default; much longer and callers notice the silence.
- **Retry Timer** — how long before an agent who did not answer is tried again.
- **Wrapup Time** — a pause after a call before that agent can receive another. Useful if staff need a moment to finish notes.
Two further options sit lower down: whether to **send calls to agents even when they are busy** on an existing call, and whether to **report the caller’s hold time to the agent** before connecting them.

4

#### Decide what callers hear

This is the part callers actually experience, so it is worth getting right.

- **Position Announcement** — seconds between telling the caller their place in the queue. Set 0 to turn it off. You can also choose whether it plays at the beginning.
- **Include hold time in position announcements** — adds an estimated wait to that announcement.
- **Announcement Frequency** — how often a short “thank you for holding” message plays between position announcements. 0 turns it off.
Use the upload buttons at the bottom of the page to add your own **Music on Hold** and your own **Queue Announcement**. Both are worth doing — default hold music is the fastest way to sound like everybody else.

5

#### Set limits and the exit path

**Maximum Length** caps how many callers may wait; 0 means no limit. **Queue Timeout** caps how long any one caller waits; 0 means no limit.
Use **queue exit options** to decide where a caller goes when the timeout is reached — voicemail, another number, or another part of your call flow.
No length limit and no timeout is rarely the right choice. A caller who waits eight minutes and then hangs up is a worse outcome than one sent to voicemail after ninety seconds.

6

#### Give the queue a label, then test it

Set a **Queue Identifier** — the text shown in the caller ID so staff can see a call came from the queue rather than direct. The default is QUEUE:.
Then test properly: ring the line from an outside phone while the agents are busy or their phones are unregistered. Confirm you hear your announcement and music, that position announcements play at the interval you set, and that the call is delivered as soon as an agent frees up.

### Frequently Asked Questions

#### What is the difference between a call queue and a ring group?
A ring group rings a set of extensions and, if nobody answers, moves the call to the next step. A queue holds the caller until someone is free. Use a ring group to pass a call along quickly; use a queue when calls arrive faster than the team can answer and you would rather callers waited than got voicemail. See [Creating a Ring Group](https://www.click2call.com.au/help/how-to-create-ring-group).

#### Why is the BLF option not working?
BLF monitoring and call pickup directly from the queue require the **Ring All** strategy. With any other strategy selected the option has no effect.

#### Can a queue run only during business hours?
Yes — set the queue’s **Time Schedule**. Outside those hours the call follows the rest of your call flow instead, normally an after-hours greeting or voicemail. See [Configuring Business Hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

#### What happens when the queue is full?
Callers beyond the **Maximum Length** are not queued and follow the exit path instead. Setting it to 0 removes the limit.

#### Do queued calls get recorded and transcribed?
Yes. Once answered, a queued call is recorded, transcribed and summarised like any other. While it is waiting it appears in the [live call dashboard](https://www.click2call.com.au/help/how-to-use-live-call-dashboard), with its wait time.

## Live Call Dashboard and Voice Console

Source: https://www.click2call.com.au/help/how-to-use-live-call-dashboard

The Call Activity Dashboard shows live calls, callers waiting in queues and team availability in one place, updating continuously. It answers the question every manager asks mid-morning: is the phone busy right now, and is anyone waiting? This guide covers opening it, reading each panel, putting it on a screen the team can see, and the simpler Voice Console view of live calls.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Using the Live Call Dashboard, Step by Step

1

#### Open the dashboard

Log in to the portal, open the **Account** tab and choose **Dashboard**. The Call Activity Dashboard opens with live calls, queue activity and team availability on one screen.

2

#### Set the period and filter

Use **Period** to choose what the counters cover — Today is the usual choice — and **Activity** to narrow from All Calls to a single call type.
A **Live updates are on** indicator and a last-updated time sit just below, with a **Refresh** control if you want to force an update.

3

#### Read the counters

The row across the top is the summary for your selected period:

- **Calls** — the total, with **Incoming**, **Outgoing** and **Internal** broken out beside it.
- **Missed** — calls that arrived and were not answered.
- **Total Talk** and **Average Talk** — how much time was spent on calls, and the typical call length.
Missed is the number worth watching. Most businesses have never measured it, and seeing it for the first time is usually what prompts a change to the call flow.

4

#### Watch calls in progress

**Active Calls** lists every call underway: its type, the caller, the callee, when it connected and how long it has been running. Beside it, **Team Status** shows who is available.

5

#### Watch callers waiting

**Queued Calls** shows anyone currently holding — which queue, when they connected, the state of the call, and their wait time.
This panel reads No queues enabled until at least one line has a call queue switched on. See [Setting Up a Call Queue](https://www.click2call.com.au/help/how-to-set-up-call-queue).

6

#### Put it on a screen

Select **Open TV View** for a full-screen version designed for a monitor on the office wall. Live updating continues, so the team can see a queue building without anyone opening the portal.
This works well on a spare monitor or a smart TV browser. Nothing to install.

### Voice Console: watching live calls

The Voice Console is a second, simpler view of the calls on your account while they are happening. It has no counters, queues or wallboard; it just shows who is on the phone right now.

- Log in to the portal and go to **Voice → Console**.
- Under **Callback Number**, choose your own number or extension.
- Live calls appear on the page while they are in progress. When nobody is on a call, the page shows only the Callback Number, so an almost empty page usually just means the phones are quiet.

Neither view keeps calls once they finish. For that, and for longer-term trends, use the pages below.

| View | Where | Best for |
| Call Activity Dashboard | Account → Dashboard | Live calls, queued callers and team status, plus totals for the period. Use it to manage the day. |
| Voice Console | Voice → Console | Calls on the account while they are in progress. A quick check of who is on the phone. |
| Records | Account → Records | Finished calls, with filters, recordings and billing detail. |
| AI Reports | AI → Reports | Charts of sentiment, call categories and call length from transcripts. |

See [Reports and Records](https://www.click2call.com.au/help/how-to-use-reports-and-records) for finished calls and [AI Call Reports, Alerts and Custom Queries](https://www.click2call.com.au/help/ai-call-reports) for the charts.

### Frequently Asked Questions

#### Why does the queued calls panel say “No queues enabled”?
Because no line has a call queue switched on yet — there is nothing to display. Enable a queue and the panel starts showing waiting callers. See [Setting Up a Call Queue](https://www.click2call.com.au/help/how-to-set-up-call-queue).

#### Why is Team Status empty?
Either no users are registered on the account yet, or their devices are not currently registered to the platform. Check that softphones or desk phones are online — see [Setting Up a Softphone](https://www.click2call.com.au/help/how-to-set-up-softphone).

#### Does it update on its own?
Yes. Live updates run automatically while the dashboard is open, and the last updated time is shown. Use **Refresh** to force an immediate update.

#### Can I display it on a TV in the office?
Yes — **Open TV View** gives a full-screen wallboard for a wall monitor, still updating live.

#### How is this different from Reports & Records?
The dashboard is real time — what is happening now, plus totals for the period you select. [Reports & Records](https://www.click2call.com.au/help/how-to-use-reports-and-records) are historical, for filtering and exporting past call and billing data. Use the dashboard to manage the day, Reports to analyse it afterwards.

#### Is there an extra charge?
No. The dashboard and the TV view are included with a standard Business Line at $25 a line a month ex GST — no supervisor licence, analytics add-on or separate tier. More on the [call centre features page](https://www.click2call.com.au/call-centre/).

## Creating a Ring Group

Source: https://www.click2call.com.au/help/how-to-create-ring-group

A ring group allows a single incoming call to ring multiple extensions at the same time (simultaneous ring) or one after another (sequential ring). This is useful for teams like Sales or Support. If you would rather callers waited than moved on when nobody answers, use a [call queue](https://www.click2call.com.au/help/how-to-set-up-call-queue) instead.

**Several people answering one number?** Give each person their own extension (extensions are free) and log in one app per extension, using that extension’s details (see [Setting Up the Apps](https://www.click2call.com.au/help/how-to-set-up-softphone)). Then set the main number you advertise to Simultaneous Ring and add each extension, so they all ring at the same time.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Creating a Ring Group, Step by Step

1

#### Select Your Line and Choose Simultaneous Ring

First, log in to the portal and navigate to the **Voice** tab. Select the extension or phone number you want to set up. From the **Incoming Calls** dropdown menu, choose **Simultaneous Ring**. This feature is also commonly known as a Ring Group.

2

#### Add Numbers and Configure Settings

Add each number you want to ring at the same time. How many can ring at once depends on the number of [channels on your account](https://www.click2call.com.au/help/plans-numbers-and-channels), because each call being rung uses a channel. For each number you want to add, follow these steps:

- **Enable Number:** Tick this checkbox to activate the slot.

- **Number or Extension:** Enter the internal extension or external phone number (e.g., a mobile number) you want to include in the group.

- **Ring this number:** Set a time schedule. For most ring groups, you will leave this as 'At all times'.

- **Seconds delay before ringing:** Enter a number of seconds to wait before this specific number starts ringing. A setting of '0' means it will ring instantly with all other numbers.

- **Direct to handset:** Keep this ticked. This ensures the call connects directly to the user's device. Un-ticking it would send the call to that user's personal voicemail if they don't answer, which is usually not desired in a group setup.

3

#### Save Your Settings

Once you have added all the desired numbers and configured their settings, scroll to the bottom of the page and click the **Save Settings** button.

4

#### Verify the Final Call Flow

After saving, the call flow diagram for your line will update to show the new Simultaneous Ring configuration. You can see all the numbers that will ring at once. Finally, make a test call to the main number to ensure all configured phones ring as expected.

### Ringing at Once or One After Another

With every **Seconds delay before ringing** left at 0, all the numbers ring together and whoever answers first takes the call. Raise the delay on some slots to stagger them. For example, put the front desk extensions at 0 and the owner's mobile at 10, so the mobile only joins if nobody has picked up within 10 seconds. If you need a strict order, one person at a time, use a [hunt group](https://www.click2call.com.au/help/hunt-groups) instead.

You can also change slots from the handset. Dial *561 followed by a number to also ring it on slot 1 (*562 and *563 for slots 2 and 3), and *571, *572 or *573 to stop. See [Star Codes](https://www.click2call.com.au/help/star-codes).

### How Long It Rings, and Voicemail

Simultaneous Ring gives one total ring period, not a separate count for each phone. How long everything rings before voicemail answers is set by **Call Ringing Time** on the number's **Voice Mail** page. A two-partner trade business, for example, might ring both partners' apps for 25 seconds and then let voicemail take a message and email the transcript.

Keep every slot's delay shorter than the Call Ringing Time, or that phone won't get a chance to ring. If a mobile is in the group, check its own voicemail delay too. If the carrier's voicemail answers first, it takes the message instead of Click2Call. See [Ring your mobile and still get voicemail](https://www.click2call.com.au/help/call-flow-ring-mobile-then-voicemail).

### Common Ways to Use a Ring Group

- **One number, several people:** add each person's extension so the whole team rings when a customer calls the number you advertise.

- **App and mobile together:** ring your app and your mobile at the same time. Unlike forwarding, the call stays on Click2Call, so your Click2Call voicemail still answers.

- **Office hours only:** set **Ring this number** to During Work Hours on each slot, so after-hours calls go straight to voicemail.

- **Outages:** ring a mobile alongside the desk phones so calls still reach someone if the office loses power or internet.

- **Several branches:** give each branch its own ring group, then let [Geo Routing](https://www.click2call.com.au/help/ai-geo-routing) send callers on your one advertised number to the nearest branch.

- **Everyone on one call:** a ring group connects the first person to answer. To join everyone who answers into one call, or to page phones on speaker, use a [group call](https://www.click2call.com.au/help/group-call-and-paging) instead.

### If a Phone in the Group Doesn't Ring

- Check the slot's **Enable Number** box is ticked and its schedule covers the time you tested.

- Check the phone or app is online. In **Voice → Line Manager**, a phone that has lost power or internet shows as Offline.

- On a mobile app, allow the app to run in the background and show notifications, or the group may ring one person and not another. See [Softphone set-up and troubleshooting](https://www.click2call.com.au/help/softphone-setup-and-troubleshooting).

- Another feature may take the call first. Call forwarding, do not disturb, a call queue and an auto attendant all act before Simultaneous Ring. A no-answer forward to a mobile also sends unanswered calls there instead of to voicemail. See [which setting wins](https://www.click2call.com.au/help/hold-music-and-feature-order).

## Configuring Business Hours

Source: https://www.click2call.com.au/help/how-to-configure-business-hours

Business hours rules allow your phone system to behave differently depending on the time of day. During business hours, calls can ring your team; outside hours, they can go to voicemail or an after-hours message.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Configuring Business Hours, Step by Step

1

#### Navigate to Time Schedules

First, log in to the portal and go to the **Voice** tab. Select the phone number or extension you wish to configure. Then, open the **Other Settings** dropdown menu and click on **Time Schedules**.

2

#### Configure Your Time Schedules

The Time Schedules page provides several pre-named schedules that you can program. Use the 24-hour format (e.g., 09:00 and 17:00). Here’s a breakdown of each schedule type:

**Work Hours:** This is the most commonly used schedule. Set your standard business operating hours here (e.g., Monday to Friday, 9am to 5pm).

**Available Hours:** Can be used for extended hours, such as support availability (e.g., 8am to 10pm, 7 days a week).

**User Defined:** A flexible schedule you can name and use for any specific purpose.

**Custom 1, 2, 3:** Three additional custom schedules for more complex routing needs, such as different weekend hours or team-specific schedules.

3

#### Add Custom Holiday Dates

At the top of the page, you can click the blue button to **add your own custom holiday dates**. These dates will be treated as "outside of hours" in your call flows, ensuring calls are routed correctly on days your business is closed. Enter dates in DD-MM-YYYY format.

4

#### Apply Schedules to Your Call Flow

Once your schedules are saved, you can apply them to various call flow features. For example, you can make a **Simultaneous Ring** group only active 'During Work Hours', or set a **Call Forwarding** rule to send calls to your mobile 'Outside of Work Hours'. This allows for powerful and automated call routing based on time of day.

### Public holidays

Public holidays come from the time zone in the line’s **Profile**. With a New Zealand time zone, New Zealand public holidays are left out of Work Hours automatically. Australian public holidays are not added automatically, so add them yourself with **Click here to add your own custom holiday dates** at the top of the Time Schedules page.

- **Include Public Holidays for Work Hours?** Tick this if you work on public holidays and want them counted as normal work days.
- **Region for Anniversary Day** applies to New Zealand regional holidays only. Leave it as Not Set in Australia.

**Good to know:** A time is entered in 24-hour format with a colon, such as 09:00 and 17:30. Schedules use the time zone in the line’s Profile, so check it is your own state’s zone. See [line profiles and time zone](https://www.click2call.com.au/help/line-profiles-and-time-zone).

## Setting Up Voicemail

Source: https://www.click2call.com.au/help/how-to-set-up-voicemail

-to-Email

Voicemail-to-email sends you an email notification with an audio attachment every time someone leaves a voicemail on your extension. This guide shows you how to set it up.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Setting Up Voicemail-to-Email, Step by Step

1

#### Select Voicemail in Your Call Flow

First, log in to the Click2Call portal. Navigate to the **Voice** tab and select the phone number or extension you want to configure from the Line Manager list. In the main call flow panel, click the **Incoming Calls** dropdown menu and select **Voice Mail**. This tells the system to direct unanswered calls to the voicemail service.

2

#### Configure Your Voicemail Settings

Once you select Voice Mail, the settings panel will appear. Here you can customise how your voicemail service works. We recommend the following at a minimum:

- **Call Ringing Time:** Set how long the phone rings before voicemail answers (e.g., 20 seconds).

- **Voicemail Access PIN:** Set a numeric PIN to access your messages from another phone.

- **Send a copy to email:** Enter one or more email addresses (separated by a semi-colon) to receive voicemail-to-email notifications.

- **Only send an email copy:** Tick this box if you do not want voicemails stored in the portal, only sent to your email. This is a popular option for keeping your mailbox clean.

There are many other advanced options available, such as speech-to-text transcription, SMS alerts, and automatically deleting old messages.

3

#### Set Up Your Voicemail Greeting

Scroll down to find the greeting options. You have two main choices:

- **Record from your handset:** Dial ***58** from your connected phone to record your 'unavailable' message (when you don't answer) or ***59** for your 'busy' message (when you are on another call).

- **Upload a file:** Click the blue buttons to upload a pre-recorded WAV or MP3 file from your computer. This is ideal for professional studio recordings.

**Pro Tip:** You can use our [AI Speech tool](https://www.click2call.com.au/help/how-to-use-ai-speech) to generate a high-quality, natural-sounding greeting file to upload here.

4

#### Save and Test

Once you are happy with your settings, click the green **Save Settings** button at the bottom. To test, call your number from a different phone (e.g., your mobile), let it ring out, and leave a short message. Within a few minutes, you should receive an email with the audio file attached, along with an AI transcript and summary of the message — so you can read a voicemail at a glance without playing it back.

### Every voicemail option

| Option | What it does |
| Disable Voicemail / AI Answer Agent service | Turns voicemail off for this number. |
| Send callers to the AI Answer Agent | The Answer Agent answers instead of the voicemail recording. |
| Call Ringing Time | Seconds the phone rings before voicemail answers. |
| Assign alternate Voice Mailbox | Messages go to another mailbox, such as a shared one. |
| External Voicemail Access Number | Call +64 9 242 0000 to check messages from any phone, with your PIN. |
| Voicemail Access PIN | The PIN for checking messages. |
| If the caller presses a key… forward to this number | Lets a caller press a key during the greeting to reach another number, such as a mobile. |
| Do not play any voicemail greeting | Starts recording straight away. |
| Do not allow callers to leave a message | Plays the greeting, then hangs up. Good for a closed-for-holidays notice. |
| Playback the Caller ID information before each message | Reads out who called before each message. |
| Always prompt for mailbox number | Asks which mailbox when you call in, instead of opening your own. |
| Send a copy to email | Emails each message; separate several addresses with a semicolon. |
| Only send an email copy | Emails the message and does not keep it in the mailbox. |
| Disable speech to text transcription | Leaves the transcript out of emails and SMS alerts. |
| Mailbox monitoring (BLF) | Lets a phone key light up for new messages, using the number followed by VM. |
| SMS when I have a new voicemail | Texts a mobile when a message arrives. |
| Automatically remove old voicemail messages | Deletes messages after the number of days you set. |
| After a voicemail is left, call this phone number | Rings a number and connects it to the mailbox so the message can be heard straight away. |

## Call Recording: Turning It On, Settings and Finding Recordings

Source: https://www.click2call.com.au/help/how-to-view-call-recordings

Call recording is off until you turn it on. This guide covers turning it on for a number or extension, what each recording setting does, the codes for pausing or recording on demand during a call, and how to find, play and download recordings in the portal.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

**Important:** Call recording is off by default. Turn it on for each phone number or extension you want recorded, as below, or for every number at once under **AI → Settings** (**Enable account-wide call recording**). All parties must be aware that the call is being recorded to comply with Australian law.

### Part 1: How to Enable Call Recording

1

#### Navigate to Call Recording Settings

Log in to the portal, go to **Voice → Line Manager**, and click the number or extension you want to configure. Click the **Other Settings** dropdown and choose **Call Recording**.

2

#### Configure and Enable Recording

In the Call Recording panel, untick the 'Disable ALL call recording features on this number' box. Choose your recording options, such as recording all calls or playing a message to the other party. You can also enter an email address to have a copy of all recordings sent to you automatically. Click **Save Settings** when done.

### Part 2: How to View and Download Recordings

3

#### Navigate to Billing Records

In the portal, click the **Account** tab, then select **Records** from the left-hand menu. This will take you to the Billing Records page where all your call history is stored.

4

#### Find, Play, and Download Your Recording

Use the filters to find the call you're looking for. On the far right of the call log entry, you will see a set of icons. These allow you to manage the recording for that specific call.

Here is what each icon does, from left to right:

- **Smiley Face:** View AI-powered sentiment analysis for the call.

- **Play/Stop:** Listen to the call recording directly in your browser.

- **List Icon:** View the full AI-generated call transcription.

- **Download:** Download the call recording as an MP3 audio file.

- **Trash Can:** Permanently delete the recording.

### Call recording settings: what each option does

These are the options in the **Call Recording** panel from step 2 (**Voice → Line Manager**, click the number, **Other Settings → Call Recording**). They apply to that number or extension only.

| Option | What it does |
| Play a message before the call starts | Tells the other person the call may be monitored or recorded. |
| Record ALL of my calls / Only record calls for the following numbers | Record everything, or only calls with the numbers you list (one per line, with the area code). |
| Direction | Record both directions, only outgoing calls, or only incoming calls. |
| Do NOT allow manual recording options during a call | Turns off the in-call codes below. |
| Send a copy of all call recordings to my email address | Emails each recording within about an hour of the call. With transcription on, the email also has the transcript and a short AI summary. Add an alternative address, or it goes to the account email. |

For example, a mortgage broker might record every call on the sales number with the announcement on, while the owner’s direct line records nothing. A support desk that only needs to check what was promised to customers could record incoming calls only.

### Pause or record on demand: codes during a call

Unless **Do NOT allow manual recording options during a call** is ticked, you can dial these from the phone or app during or before a call. See [star codes](https://www.click2call.com.au/help/star-codes) for the full list.

| Dial | To |
| #3 | Pause recording, for example while a card number is read out. |
| #4 | Resume recording. |
| *1 | Start or stop a separate recording of part of the call. |
| *20 + number | Make one outgoing call without recording, when recording is normally on. |
| *21 + number | Record one outgoing call, when recording is normally off. |

### Recording and the law

To comply with Australian law, the people on a call must know it is being recorded. The simplest way is the **Play a message before the call starts** option above, or a [Message Playback](https://www.click2call.com.au/help/hold-music-and-feature-order) notice that plays before the call connects. Tell staff too, before you switch recording on, and remind them that outgoing calls are recorded as well when the direction includes them.

### Other places recordings appear

- **AI → Recordings** lists recorded calls with play and download buttons, and the transcript and summary once transcription is on. You can search by number or by words said on the call. See [Recording, Transcription and AI Analysis](https://www.click2call.com.au/help/ai-settings-free-vs-premium).
- **Email copies** arrive for each call if you ticked **Send a copy of all call recordings to my email address**.
- **AI tools** such as reports, alerts and custom queries all work from recorded calls. See [AI Call Reports, Alerts and Custom Queries](https://www.click2call.com.au/help/ai-call-reports).

### If a recording is missing

- **The call isn’t recorded at all.** Check the line the call used has recording turned on, and that the direction (incoming, outgoing or both) covers that call.
- **Only some calls are recorded.** Check whether **Only record calls for the following numbers** is selected, and whether someone dialled `*20` or paused with `#3`.
- **Staff are deleting recordings.** Edit their login under **Account → Logins** and tick **Prevent recording deletion**. See [portal logins](https://www.click2call.com.au/help/how-to-add-portal-logins).

## Setting Up Microsoft Teams Calling

Source: https://www.click2call.com.au/help/how-to-set-up-microsoft-teams

Connect Microsoft Teams to the Click2Call SBC using Direct Routing so your Teams users can make and receive real phone calls on Australian numbers — no separate softphone required.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

Estimated time: 30–45 minutes for a first-time setup
Difficulty: Advanced

Before you begin

You’ll need Global Admin access to your Microsoft 365 tenant, a Microsoft Teams Phone Standard licence (or an E5 licence) for every user that will make calls, and comfort with the Microsoft PowerShell command line for the final step. If you’d rather we handle the setup for you, our [done-for-you set-up](https://www.click2call.com.au/pricing/#managed-setup) covers Teams Direct Routing from end to end.

### What this guide covers

Microsoft Teams doesn’t connect to the public phone network on its own — it needs a Direct Routing provider on the other side of an SBC (Session Border Controller). Click2Call is that provider. This guide walks through the eight steps required to link the two: enabling the Teams profile in the Click2Call portal, adding and verifying the SBC domain in Microsoft 365, creating the trunk user, provisioning your Teams phone numbers, mapping them to users, and running the PowerShell commands that grant each user permission to place calls.

The bulk of the configuration lives in two places: your Click2Call portal at `portal.click2call.com.au` and the Microsoft 365 Admin Centre at `admin.microsoft.com`. Keep both open in side-by-side browser tabs so you can copy values between them.

### Microsoft Teams Direct Routing Setup, Step by Step

1

#### Enable Microsoft Teams on your Click2Call profile

Sign in to portal.click2call.com.au and open **Voice → Profiles**. Either edit the Default profile or create a new one dedicated to Teams. Change the **Connection Type** dropdown to **Microsoft Teams**.

As soon as you save, the portal displays two important values on the profile:

- **Microsoft Teams Domain** — something like `ms{account}.sbc.msteams.nz`. This is the SBC hostname that Microsoft will send calls to and receive calls from. Copy it to your clipboard.

- **Domain TXT Record Value** — a blank field where you’ll paste Microsoft’s verification token in a moment.

2

#### Add the SBC domain in Microsoft 365

Open a new tab, sign in to admin.microsoft.com as a Global Admin, and use the left navigation to open **Settings → Domains**.

Click **Add domain** at the top of the domains list.

Paste the Microsoft Teams Domain you copied in Step 1 into the **Domain name** field, then click **Use this domain**.

3

#### Verify the domain using the TXT record

Microsoft will next ask you to prove ownership of the SBC domain by adding a TXT record to it. You’ll be shown a value that starts with `MS=`. Copy that TXT value.

Switch back to the Click2Call portal, paste it into the **Domain TXT Record Value** field on the Teams profile, and click **Save Default Profile**. The TXT record will be published on the `ms{account}.sbc.msteams.nz` domain within seconds.

Return to Microsoft and click **Verify**. If it fails, wait 30–60 seconds and click it again — DNS propagation is usually near-instant but occasionally lags. When the domain verifies successfully, Microsoft will offer to add online services (Exchange, SharePoint, etc.) to the domain. **Leave every checkbox unticked** — this domain is for Direct Routing only, not for mailboxes. Click **Continue** and then **Finish**.

4

#### Create a trunk user in Microsoft 365

Microsoft won’t attach a Direct Routing licence to a raw domain — it needs a user account on that domain to bind the licence to. The trunk user is a placeholder account that never signs in and never makes calls; its only job is to hold a Teams Phone licence against the SBC domain so Microsoft treats the domain as Teams-enabled.

In the Admin Centre, open **Users → Active users** and click **Add a user**.

Fill in the basics. Any name will do — we use Trunk User / username `tempuser`. Critically, in the **Domains** dropdown on the right, pick the SBC domain you just added (not your regular company domain). Leave Automatically create a password and Require this user to change their password when they first sign in ticked. Click **Next**.

On the **Assign product licenses** screen, choose **Australia** as the location and tick both:

- **Microsoft Teams Phone Standard** — the licence that enables Direct Routing calling.

- A base Office 365 licence such as **Office 365 E1** or higher — required as a companion to Teams Phone Standard.

If you don’t have a spare licence handy, temporarily remove one from an unused account, complete this setup, then reassign it. The trunk user only needs the licences during the initial configuration.

On the **Optional settings** screen leave both sections at their defaults (no admin role, no profile details) and click **Next**.

Review the summary and click **Finish adding**. The trunk user will appear in your Active users list within a few seconds.

5

#### Add Teams phone numbers in the Click2Call portal

Back in the Click2Call portal, open **Account → Numbers** and click **Add a new Number**. For each Teams user you’re setting up, choose **Australia** as the country, pick an Area (Sydney, Melbourne, Brisbane, Perth, Adelaide, etc.), and — the important bit — choose **Microsoft Teams** from the **Line Type** dropdown. Select a Teams plan and confirm the reservation.

If you’re porting existing numbers rather than picking new ones, use the **Port an existing number** button and mark the port request as a Teams line when prompted. See [Porting a number to Click2Call](https://www.click2call.com.au/help/how-to-port-number) for the full porting flow.

Repeat for every Teams user. When you’re done, open **Voice → Line Manager** and confirm each Teams line has a small blue Teams icon next to it. If the icon isn’t showing, edit the line and check that its Profile is set to your Teams-enabled profile from Step 1.

6

#### Map Teams numbers to Teams users

Open **Voice → Microsoft Teams** in the Click2Call portal. You’ll see a table listing every Teams-enabled number on your account, with an **Associated Teams User** field next to each.

For each row, enter the Microsoft 365 email address of the user who should own the number — the same email they use to sign in to Teams (e.g. `joe@yourcompany.com.au`). Then choose a **Call Mode**:

- **Teams Only** — calls ring only in the Teams app. Simplest and recommended for most users.

- **Teams/SIP Twinning** — calls ring in Teams and on a paired SIP device (desk phone or softphone). Useful when a user has both a physical phone and Teams.

Optionally set an **Unavailable Forwarding Number** (where calls go if Teams is offline) and a **Failover Forwarding Number** (a backup like a mobile). Leave **Teams Voicemail** enabled unless the user prefers the Click2Call voicemail system. Click **Save Changes**.

7

#### Run the PowerShell commands

The final piece connects the two sides. Microsoft needs to be told (a) that your SBC exists and is authorised to carry calls, and (b) which users are allowed to route their calls through it. That happens via PowerShell.

Click the orange **Power Shell** button on the Microsoft Teams Lines page. The portal generates the exact commands you need to run, pre-filled with your SBC hostname, each user’s email address, and their assigned phone number in E.164 format.

##### Prepare PowerShell

On a Windows machine, open **Windows PowerShell** as Administrator (right-click → Run as administrator). Then run these four commands one at a time. The first three only need to be run once per machine.

```
Install-Module MicrosoftTeams
Set-ExecutionPolicy RemoteSigned
Import-Module MicrosoftTeams
Connect-MicrosoftTeams
```

When `Connect-MicrosoftTeams` prompts, sign in with your Global Admin credentials. If PowerShell asks about installing from an untrusted repository, press **A** to accept all.

##### Tenant-level commands (run once)

These three commands tell Microsoft that Click2Call’s SBC is a valid PSTN gateway for your tenant. Replace `ms{account}.sbc.msteams.nz` with your actual SBC hostname from Step 1. You only run these once per tenant.

```
Set-CsOnlinePstnUsage -Identity Global -Usage @{Add="VOIP"}

New-CsOnlineVoiceRoute -Identity "VOIP" `
-NumberPattern ".*" `
-OnlinePstnGatewayList "ms{account}.sbc.msteams.nz" `
-Priority 1 `
-OnlinePstnUsages "VOIP"

New-CsOnlineVoiceRoutingPolicy -Identity "VOIP" -OnlinePstnUsages "VOIP"
```

##### Per-user commands (run for each Teams user)

For each user you want to enable calling for, run this block. Replace the email address and phone number with your own values. Numbers must be in full E.164 format — `+61` for Australia, no leading zero, no spaces (so 03 7050 0997 becomes `+61370500997`).

```
Set-CsPhoneNumberAssignment `
-Identity "joe@yourcompany.com.au" `
-PhoneNumber +61370500997 `
-PhoneNumberType DirectRouting

Grant-CsTeamsCallingPolicy `
-PolicyName AllowCalling `
-Identity "joe@yourcompany.com.au"

Grant-CsOnlineVoiceRoutingPolicy `
-Identity "joe@yourcompany.com.au" `
-PolicyName "VOIP"

Set-CsOnlineVoicemailUserSettings `
-Identity "joe@yourcompany.com.au" `
-VoicemailEnabled $false
```

The last command is optional — only include it if the user prefers voicemail to route to Click2Call rather than Teams. Leave it out to keep the standard Teams voicemail.

The exact block for your tenant and users, with values pre-filled, is generated on the **Power Shell** page in the Click2Call portal — copy from there rather than typing by hand.

8

#### Test the setup

Sign in to Teams (desktop or mobile) as one of the configured users. The dialpad should appear under **Calls** in the left sidebar — if it doesn’t, sign out and back in to force Teams to pick up the new voice routing policy. This can take up to 10 minutes after running the PowerShell commands.

Two quick tests:

- **Outbound:** dial an external Australian mobile from the Teams dialpad. Confirm it rings out and the caller ID shown on the receiving phone is the Click2Call number assigned to this user.

- **Inbound:** from a different phone, call the Australian number you assigned to the user. Confirm Teams rings and the call connects when answered.

If both work, you’re done. Repeat Steps 5–7 whenever you add another user.

### Common issues

Domain verification keeps failing

Confirm that you’ve saved the TXT value in the Click2Call portal — nothing gets published until you click **Save Default Profile**. If it’s saved and verification still fails, wait a full minute and retry. The value must include the `MS=` prefix exactly as Microsoft displayed it.

Teams dialpad doesn’t appear for the user

Three things to check: the user has a Teams Phone Standard licence assigned, the `Grant-CsTeamsCallingPolicy` and `Grant-CsOnlineVoiceRoutingPolicy` commands ran without error, and the user has signed out and back in. Policy changes can take up to 10 minutes to propagate in Teams.

Outbound calls fail immediately with a busy tone

Usually this means the Voice Routing Policy didn’t make it to the user. Re-run the two `Grant-` commands from Step 7. If it still fails, check that the PSTN Gateway hostname in `New-CsOnlineVoiceRoute` matches the SBC domain exactly (a typo here is common).

Inbound calls ring the wrong Teams user

The number-to-user mapping lives in the Click2Call portal (**Voice → Microsoft Teams**), not in Microsoft. Re-open that page and confirm the phone number is next to the correct **Associated Teams User** email.

We’re moving from Skype for Business to Teams

The Skype for Business Online service was retired by Microsoft in July 2021. If your tenant still has Skype for Business enabled, complete Microsoft’s Teams upgrade before starting this guide — see Microsoft’s Teams upgrade documentation.

### Prefer we handle the setup?

Our Australian team can complete the whole Teams Direct Routing configuration end-to-end — SBC, licences, PowerShell, testing.

[Done-for-you set-up](https://www.click2call.com.au/pricing/#managed-setup)

## Forwarding Calls to Your Mobile

Source: https://www.click2call.com.au/help/how-to-forward-calls-to-mobile

, Step by Step

1

#### Check your time zone

Log in to the portal and go to **Voice → Profiles**. Make sure the **Time Zone** on your Default Profile is set to your Australian zone (for example Australia/Brisbane). Every "Work Hours" rule below relies on it.

2

#### Set your work hours

Go to **Voice → Line Manager** and click your business number to open its Call Flow page. In the **Other Settings** dropdown choose **Time Schedules**, then under Work Hours enter your days and times in 24-hour format (for example Monday to Friday 07:00 to 16:00) and save.

3

#### Forward to your mobile during work hours

Back on the line page, open the **Incoming Calls** dropdown and choose **Call Forwarding**. Under Forward Always Rule #1 tick **Enabled**, enter your mobile number, set Time Schedule to **During Work Hours**, and tick **Forward Before all other features** so the divert wins over any other routing. Save. To know when a call has come through your business number, tick **Play a notification to the callee at the start of the call when the call has been forwarded** at the bottom of the Call Forwarding page. Whoever answers hears “call-forwarding” before the call connects. To play your own message instead, dial ***38** to record it (***39** removes it).

4

#### Send after-hours calls to voicemail-to-email

From the **Incoming Calls** dropdown choose **Voice Mail**. In Send a copy of my voicemail messages to the following email address enter your email (separate several with a semicolon) and save. Outside your work hours the forward is inactive, so callers reach voicemail and each message is emailed to you with a text transcript.

5

#### Record a greeting (optional)

Dial ***58** from any phone on your account to record your unavailable greeting, or upload an MP3 on the Voice Mail page. Test by calling your number from another phone inside and outside your work hours.

**Good to know:** During work hours, a diverted call that rings out is answered by your mobile’s own voicemail, not Click2Call’s. If you would rather always use Click2Call voicemail, use [Simultaneous Ring](https://www.click2call.com.au/help/how-to-create-ring-group) instead of Forward Always.

**What forwarding costs:** a forwarded call leaves our platform, so the leg out to your mobile is billed as an outbound call from the number that forwards it. On a Business Line number it uses that number’s 300 included minutes first, then 20c a minute to mobiles; a Business Number has no included minutes, so it is charged per minute from the start. Calls you answer in the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone) or the [Web Phone](https://www.click2call.com.au/help/web-phone) instead don’t use minutes at all. See [why your included minutes may not be used](https://www.click2call.com.au/help/why-included-minutes-are-not-being-used).

### Knowing a call was forwarded from your business number

A forwarded call shows the caller’s number on your mobile, so it can look like a personal call. To tell them apart, have the call announced before it connects:

- On the **Call Forwarding** page, tick **Play a notification to the callee at the start of the call when the call has been forwarded**. You hear “call-forwarding” before the caller is put through.
- Or record your own message, such as “Business call”: dial `*38` from your phone and follow the prompts. `*39` removes it.

This applies to the forwards on the Call Forwarding page: Forward Always, on No Answer, on Busy and when Offline. Simultaneous Ring has no announcement setting.

### What a forwarded call costs

A call forwarded to a mobile is an outgoing call to a mobile from your Click2Call number, so it is charged the same way: it uses your included minutes first, then the standard mobile rate on the [pricing page](https://www.click2call.com.au/pricing/). Incoming calls to your number are free.

## Setting Up Missed Call Alerts

Source: https://www.click2call.com.au/help/how-to-set-up-missed-call-alerts

, Step by Step

1

#### Open the line

Go to **Voice → Line Manager** and click the number or extension you want alerts for.

2

#### Enable Missed Call Notifications

In the **Incoming Calls** dropdown choose **Missed Call Notifications** and tick **Enable Missed Call Notifications for the Line**. By default alerts go to the account holder’s email; add other recipients one per line if you like.

3

#### Add an SMS alert (optional)

Enter a mobile number in Send me an SMS when I have a missed call to also receive a text. Save, then test by letting a call ring out.

**Good to know:** Pair this with [forwarding to your mobile](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) or a ring group so fewer calls are missed in the first place. You can also see missed calls live on the [Call Dashboard](https://www.click2call.com.au/help/how-to-use-live-call-dashboard).

### One Test Call and the Alert It Sends

Example

Once alerts are on, test them with one call from a phone outside the business. Here is how that test runs, with made-up numbers:

- At 10:42 am, a mobile (0491 570 156) calls the business number, (07) 5550 1234.

- Nobody picks up, and the call goes unanswered.

- An alert goes to each email address on the line, and a text to the mobile number if you added one.

Missed call
10:42 am

From0491 570 156
Called(07) 5550 1234
WhenTuesday, 10:42 am

Example only, not a capture from a real account. The numbers are made up, and the real alert’s wording and layout differ. If your test call sends nothing, see If Alerts Don’t Arrive.

### Why a Fast Call Back Matters

In our [missed-call study](https://www.click2call.com.au/blog/missed-calls-small-business-australia) of 7,895 incoming calls to 123 Click2Call business accounts between 11 March and 20 November 2026 (mostly businesses of one to ten people, not a random sample of Australian businesses), 16% went unanswered. 62% of the callers who didn't get through tried again within the hour, but only 20% got a call back from the business within 24 hours. Of first-time callers whose first call wasn't answered, 61% never got through at all. A missed-call alert on your phone turns that hour into a chance to win the job back.

### Which Lines Need Alerts

Alerts are set per line, so turn them on for each number or extension you care about:

- **The number customers call:** the main number on your website, ads and vans. Send these alerts to whoever handles call backs, such as the owner and the office manager, one address per line.

- **Each person's extension:** so staff hear about calls meant for them, sent to their own email.

- **A mobile app user:** if you take calls in the app on a mobile, alerts make sure you hear about any call you didn't answer, even if you never saw it ring.

A tradie on the tools might choose SMS only for the main number, so a text arrives even when they can't check email. An office team might prefer email, so alerts land in a shared inbox where anyone can pick them up.

### Calling Back

From a phone on the line, dial ***69** to call back your last caller, or ***51** to hear who last called. Calls you make from your Click2Call phone or app show your business number, so the customer recognises who is calling. For older calls, look in **Account → Records** for the time and number of each call.

### If Alerts Don’t Arrive

- Alerts are set per line, so check they are turned on for the number the caller actually dialled.

- Check your spam or junk folder, and that the recipient addresses are spelt correctly, one per line.

- Test from a phone outside the business, such as your mobile, and let it ring out with nobody answering.

### Miss Fewer Calls in the First Place

Alerts tell you what you missed. To catch more calls, ring several phones at once with a [ring group](https://www.click2call.com.au/help/how-to-create-ring-group). Or let the [Answer Agent](https://www.click2call.com.au/help/how-to-set-up-answer-agent) take the caller's name, number and reason when nobody can answer, so you call back knowing what the job is.

## Closing for Holidays

Source: https://www.click2call.com.au/help/how-to-close-for-holidays

, Step by Step

1

#### Open Do Not Disturb

Go to **Voice → Line Manager**, click your business number, and in the **Incoming Calls** dropdown choose **Do not Disturb**.

2

#### Choose what callers get

Tick **Enable Do not Disturb Service**. Leave the busy-tone option unticked so callers go to your voicemail, or enter a Do not Disturb Forwarding Number (for example a mobile) to divert them instead. Tick **Apply DND before all other features** so it overrides menus and queues.

3

#### Add your closure dates

In the dates box enter each closure as DD-MM-YYYY, or a range with a comma, and optionally times, for example `20-12-2026 17:00, 11-01-2027 09:00`. One line per range. Leave the box empty only if you want DND to apply every day.

4

#### Record a holiday greeting (optional)

Dial ***58** from any phone on the account to record an unavailable greeting mentioning your return date, or generate one with [AI Voicemail](https://www.click2call.com.au/help/how-to-set-up-ai-voicemail). Remember to re-record your normal greeting when you are back.

**Good to know:** If your business has set Work Hours, public holidays can also be treated as closed under **Other Settings → Time Schedules**, where you can add custom holiday dates for the whole year.

### Closure Dates or Holiday Dates?

There are two ways to close, and they suit different jobs:

- **Do Not Disturb by date (this guide):** best for a one-off closure, such as the Christmas shutdown or a week away. It overrides everything on the number, and you choose exactly what callers get. To switch do not disturb on and off day to day from the handset (*78 and *79), see [do not disturb and call screening](https://www.click2call.com.au/help/do-not-disturb-and-call-screening).

- **Custom holiday dates on the Time Schedules page:** best for public holidays. Those days are treated as outside Work Hours, so whatever you already do after hours, such as voicemail or an after-hours divert, happens all day. Australian public holidays are not added automatically, so enter them yourself as DD-MM-YYYY. See [Configuring business hours](https://www.click2call.com.au/help/how-to-configure-business-hours).

### Example: a Christmas Shutdown

A Gold Coast electrician closes from midday on 23 December until 7 am on 5 January, but still wants urgent calls to reach whoever is on call. He enters `23-12-2026 12:00, 05-01-2027 07:00` as the closure, puts the on-call mobile in Do not Disturb Forwarding Number, and ticks **Apply DND before all other features**. Calls go to the on-call mobile for the whole break, and his normal menu comes back by itself on the morning of the 5th.

A business with no on-call cover would leave the forwarding number empty, so callers reach voicemail, and record a greeting such as: “Thanks for calling. We’re closed for the holidays and back on Tuesday 5 January. Leave your name, number and a short message, and we’ll call you back when we return.” You can also type a message like this into [AI Speech](https://www.click2call.com.au/help/how-to-use-ai-speech) and upload the recording instead of reading it yourself.

### Options for What Callers Get

- **Voicemail:** callers leave a message, and each one is emailed to you with a transcript, so you can decide whether anything can't wait.

- **A message only:** on the Voice Mail page, **Do not allow callers to leave a message** plays your greeting and then hangs up. It suits a notice such as “We’re closed until the 5th.” Untick it when you’re back.

- **A divert:** the DND forwarding number sends every call to a mobile or another number.

- **An AI answer:** the [Answer Agent](https://www.click2call.com.au/help/how-to-set-up-answer-agent) can answer instead of the voicemail recording and take each caller's details.

### Before You Lock Up

- **Check your time zone.** Dates and times run on the time zone in the [line’s profile](https://www.click2call.com.au/help/line-profiles-and-time-zone) under **Voice → Profiles**. New accounts start on Brisbane time, which is only right for Queensland, so change it to your own city if you’re elsewhere.

- **Test it.** Add a short closure for the next few minutes, call your number from your mobile to hear what callers get, then delete the test line.

- **Cover every number customers call.** Closure dates are set per number, so repeat the steps for a second number, such as a 1300 number.

- **When you’re back:** the dates end by themselves, but re-record your normal greeting and untick any “message only” setting.

## Call Waiting, Intercom and Incoming Caller ID Options

Source: https://www.click2call.com.au/help/call-waiting-intercom-and-caller-id-options

One settings page on each number controls what happens when a second call arrives, the intercom, and the name your phone shows for incoming calls, including which of your numbers the caller dialled.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Open the settings

Go to **Voice → Line Manager** and click the number or extension. From the **Incoming Calls** menu, choose **Caller ID, Call Waiting & Intercom**. Save after making changes.

| Setting | What it does |
| Disable Call Waiting | A second caller is not put through while you are on a call; they go to voicemail or your busy option instead. We recommend turning call waiting off on the phone itself, because this setting cannot see transferred calls. |
| Reverse answer mode | Changes how incoming calls from mobiles are answered. Leave it off unless support suggests it. |
| Intercom | Lets someone in the same account and group dial *85 followed by this extension to reach it as an intercom call. |
| Reverse Whitepages Name Lookups | Looks up the caller’s name from public listings. Experimental, and not always right. |
| Enforce Caller ID Privacy | Hides the number of every incoming caller. Rarely wanted. |
| Incoming Call Identifier | Text shown as the caller’s name on your phone, so you can tell which of your numbers was called, for example Sales or Support. |
| Distinctive Ring Identifier | A tag the phone can match to play a different ringtone. Internal calls only, unless you tick Apply Distinctive Ring to ALL calls. |

### Call waiting: on or off?

With call waiting on, a second caller is put through while you're already on a call. You hear a beep, and you can put the first caller on hold to answer. That suits a busy front desk. With it off, the second caller doesn't interrupt you. They get your busy option instead: voicemail with your busy greeting (record it with `*59`), or a forward when busy (`*90` followed by the number). Many sole traders prefer this, so a customer isn't left on hold while they finish a quote.

The most reliable place to turn call waiting off is the phone itself. For a desk phone set up through **Voice → Phones**, use the **Call Waiting** setting on the phone's page. See [Programming phone keys](https://www.click2call.com.au/help/programming-phone-keys). From the handset you can also dial `*61` to turn call waiting on and `*81` to turn it off.

If calls arrive faster than people can answer them, a [call queue](https://www.click2call.com.au/help/how-to-set-up-call-queue) usually works better than call waiting. Callers hold with music and hear their place in line. Also remember each account has a set number of channels, the calls that can be in progress at once. If they're all in use, the next caller goes to voicemail or hears busy whatever this setting says. See [Plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels).

### Using the intercom

Intercom lets a colleague call a phone and have it answer on speaker, for example to ask the warehouse whether a part is in stock. Tick **Enable Intercom Feature on this line** on the phone that should answer. Colleagues then dial `*85` followed by its extension. On a desk phone you can put this on one button with an **Intercom** key.

Intercom only works between lines in the same calling group. If `*85` doesn't connect, check both lines are in the same group in **Voice → Line Manager**. See [Extension numbers and calling groups](https://www.click2call.com.au/help/extension-numbers-and-groups). To speak to several phones at once, use [paging](https://www.click2call.com.au/help/group-call-and-paging) instead.

### Knowing which number a caller dialled

If you have several numbers ringing the same phones, set an **Incoming Call Identifier** on each number, such as Sales on one and Accounts on the other. The text appears on the phone or app as the call rings.

For example, a business with a 1300 number on its website and a local 07 number on its vans could label them 1300 and Van. Staff then know before they answer where the caller saw the number, and can greet them the right way. Keep the text short, because small phone screens cut long labels off.

Leave **Enforce Caller ID Privacy** off unless you have a clear reason. With it on, your phones don't show who is calling, so staff can't call a missed caller back from the phone's call list.

**Good to know:** For a different ringtone on internal calls, see [Distinctive Ring for Internal Calls](https://www.click2call.com.au/help/distinctive-ring-internal-calls).

# Billing & Account

## Why Your Included Minutes Are Not Being Used

Source: https://www.click2call.com.au/help/why-included-minutes-are-not-being-used

A common surprise on the first bill: your plan includes minutes, but calls are still being charged while the allowance sits barely touched. Almost always this is one thing, and it is easy to check.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Check first: which line is the app signed in to?

Most often, the app or Web Phone making the calls is signed in to an internal extension instead of the Business Line. Calls from an extension are charged per minute, even when they show your main number as the caller ID. To see which line your calls came from:

- Log in to the portal and go to **Account** then **Records**.

- Search the current bill period and look at the calls being charged.

- The **Billed Number** column shows which number or extension each call came from and was billed to. That is the line the phone was signed in to.

If the charged calls show an extension, for example extension 11 instead of your Business Line (07) 5550 1234, sign that app or Web Phone in to the Business Line with its QR code or SIP details from **Voice → Line Manager**. Calls made after that use its 300 minutes. You don’t need to delete the extension, and assigning someone as the user on a number in Line Manager won’t change which line their app uses. See [your three logins](https://www.click2call.com.au/help/plans-numbers-and-channels#three-logins).

### Minutes belong to a number, not to your account

An included-minutes allowance is attached to **one specific phone number** on your account. It is not a shared pool that every line draws from.

So if you have more than one number, or a number plus an internal extension, only the line carrying the allowance gets the included minutes. Calls made from any other line are charged per minute, even though it is the same account and the same bill.

On current plans the allowance comes with a **Business Line**: $25 + GST a month with 300 outbound minutes, used only by calls made from that number. A **Business Number** ($10 + GST a month) has no included minutes, and internal extensions have none either. Calls past the allowance, or from a line without one, are 10c a minute to landlines and 20c to mobiles (ex GST). Every plan charges for calls past its included minutes. See [plans, numbers and channels](https://www.click2call.com.au/help/plans-numbers-and-channels) for how the charges fit together.

### A worked example

A Brisbane accounting practice has one 07 number on a Business Line, so it carries 300 minutes. Three staff each have a free internal extension, and their phones call out showing the 07 number. At the end of the month the Business Line shows almost no minutes used, yet the account has paid for hundreds of minutes of calls.

Nothing is wrong. The staff calls were made from their extensions, not from the Business Line, so each one was charged per minute. Showing the 07 number as the caller ID doesn't change which line the call is billed to.

### How to check which line has the minutes

- Log in to the portal and go to **Account** then **Plan**.

- Look for a line described as your number followed by **minutes**, for example `61XXXXXXXXX - minutes`. That is the number the allowance sits on.

You can also check from two other places. **Account → Numbers** lists every number and extension with its line plan and minutes used. **Account → Reports**, with the **Call Report by Line** report, shows the minutes and voice charges for each line over a bill period, so you can see at a glance which line is running up charges. See [using Reports and Records](https://www.click2call.com.au/help/how-to-use-reports-and-records) for every filter.

### Another common cause: a divert

When an incoming call is diverted out to another number such as a mobile, the outbound leg is billed to **whichever line performs the divert**. If your call flow hands the call to an internal extension and the extension dials the mobile, the call is billed to the extension, which does not carry your allowance.

The fix is to set the divert on the number that holds the minutes, so the leg is billed there and draws on the allowance.

Keep in mind that a forward always costs something. The call leaves our platform, so the leg out to the mobile is billed as an outbound call from the line that forwards it. On a Business Line it comes out of the 300 minutes first, then costs 20c a minute. Calls you answer on Click2Call itself, in the [Click2Call app](https://www.click2call.com.au/help/how-to-set-up-softphone), the Web Phone, a softphone or a desk phone, don't use minutes or credit at all. If most of your calls are answered away from the office, answering them in the app instead of forwarding is usually the cheaper fix. See [forwarding calls to your mobile](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile) for both set-ups.

### Other ways to fix it

- **Give each caller their own Business Line.** If several people make a lot of calls, a Business Line for each person gives each one their own number and 300 minutes. Compare that person's monthly voice charges with $25 + GST before you switch.

- **Change the plan on the busy number.** If most calls go out from a number on a Business Number plan, go to **Account → Numbers**, click **Edit this number**, choose **Business Line** as the Line plan and click **Update Line**.

- **Leave it as it is.** For light callers, paying per minute from a $10 number and free extensions is often cheaper than extra lines. Compare the voice charges in your report against $25 + GST a line before you change anything.

### What to do next

If the calls are coming from the right line and your allowance still is not being used, send us the account number and one or two example calls with their date and time. We can look at how each call was rated and tell you exactly what happened.

If you have several lines and want the allowance to cover all of them, that is a different product to a per-number allowance. Email support@click2call.com.au and we will go through the options with you.

## Viewing Account History & Downloading Invoices

Source: https://www.click2call.com.au/help/how-to-view-account-history

Billing & Account
2 min read

## How to View Account History & Download Invoices

The **Account History** page is where you can view every transaction on your Click2Call account and download PDF receipts or invoices for your records. This is useful for bookkeeping, expense claims, and providing proof of payment to your accountant or finance team.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

What you will find in Account History

- Every payment, top-up, and charge on your account listed in date order.

- A **Reference number** for each transaction.

- A **PDF download** icon to save a receipt or invoice for each transaction.

- An **Export CSV** option to download your full transaction history as a spreadsheet.

1

### Log in to the portal

Go to portal.click2call.com.au and sign in with your account credentials. You will need to be the account administrator or have a user role with billing access to view transaction history.

2

### Navigate to Account → History

In the left-hand sidebar, click **History** under the Account section. The breadcrumb at the top of the page will show **Account / Account History** confirming you are in the right place.

3

### Understanding the Account History table

The table lists every transaction on your account in reverse chronological order (most recent first). Here is what each column means.

| Column | Description |

| Date | The date the transaction was processed on your account. |

| Transaction Type | A description of what the transaction was — for example, a card payment, a manual top-up, a monthly line fee charge, or a credit adjustment. |

| Amount | The dollar value of the transaction in AUD. Negative values (shown as $ -x.xx) indicate a debit from your account balance. Positive values indicate a credit added to your account. |

| Reference / Download | The unique reference number for the transaction. Click the PDF icon (red) next to the reference to download a receipt as a PDF file. Click the paperclip icon to copy or view the direct link to the receipt. |

| Export CSV | Click this link on any row to download your complete transaction history as a CSV spreadsheet file, suitable for importing into accounting software such as Xero, MYOB, or QuickBooks. |

4

### Download a receipt or invoice

To download a receipt for a specific transaction:

- Locate the transaction in the table using the **Date** and **Transaction Type** columns.

- In the **Reference/Download** column, click the **red PDF icon** on the right-hand side of the reference number.

- Your browser will download the receipt as a PDF file. The file name will include the transaction reference number for easy identification.

**Tip:** If you need to provide invoices to your accountant on a regular basis, use the **Export CSV** option to download all transactions at once rather than downloading individual PDFs.

5

### Export your full transaction history as a CSV

The CSV export gives you a complete record of all transactions on your account in a single file. This is the fastest way to provide a full billing history to your finance team or accountant.

- On the Account History page, click the **Export CSV** link in the last column of any row.

- Your browser will download a `.csv` file containing all transactions.

- Open the file in Microsoft Excel, Google Sheets, or your accounting software to view, filter, and sort the data.

**Note:** The CSV export includes all transactions — there is no date range filter. If you need to filter by date, open the file in a spreadsheet application and use the built-in filter tools.

### Frequently asked questions

Can I download invoices for all my payments?

Yes. Every transaction that appears in the Account History table has a PDF download icon. Click the red PDF icon next to the reference number to download the receipt for that specific transaction.

Do the receipts include GST?

Yes. The PDF receipts are tax invoices and include a GST breakdown. They are issued by Bcom Services Pty Ltd (ABN: 92 636 893 108) and are suitable for BAS reporting and expense claims.

What does a negative amount mean?

A negative amount (e.g. $ -5.00) means that amount was deducted from your account balance. This typically represents a payment made by your account to Click2Call — for example, a monthly line fee charge or a top-up payment processed from your saved card.

How far back does the Account History go?

The Account History page shows all transactions from the date your account was created. There is no limit on how far back the history goes. If you have a large number of transactions, use the Export CSV option to download the full list and sort or filter it in a spreadsheet application.

Can I filter transactions by date or type?

The Account History page does not have built-in date or type filters. To filter your transactions, export the history as a CSV file and open it in Microsoft Excel or Google Sheets, where you can use column filters to view transactions by date range or transaction type.

I cannot see the PDF download icon — what should I do?

The PDF icon appears in the Reference/Download column to the right of the reference number. If you are on a smaller screen, you may need to scroll the table horizontally to see the icon. If the icon is still not visible, try refreshing the page. If the issue persists, contact support at support@click2call.com.au.

Can sub-users view the Account History?

Account History is visible to the account administrator. Sub-users with limited portal access may not see the History section in their sidebar. If a team member needs access to billing records, the account administrator can download and share the PDF receipts or CSV export directly.

A transaction is missing from my history — what should I do?

If you believe a transaction is missing, first try refreshing the page and scrolling to the bottom of the list. If it is still not visible, email our support team at support@click2call.com.au and we will investigate.

## Using Reports & Records

Source: https://www.click2call.com.au/help/how-to-use-reports-and-records

Billing & Account
4 min read

## How to Use Reports & Records

The Click2Call portal provides two separate tools for reviewing your call activity: **Reports** and **Records**. Reports give you a summarised view of call activity grouped by line, making them useful for reviewing usage across your team. Records give you a detailed, line-by-line view of every individual call, which is useful for investigating specific calls, verifying charges, or exporting raw data for analysis. For charts of how calls felt and what they were about, built from call transcripts, see [AI call reports](https://www.click2call.com.au/help/ai-call-reports).

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

Reports vs Records — which one do you need?

|  | Reports | Records |

| What it shows | Summarised call totals per line | Individual call records |

| Best for | Usage overviews, team reporting | Investigating specific calls, charge verification |

| Export format | CSV | CSV |

| Email scheduling | Yes (daily, weekly, monthly) | No |

### Part 1 — Reports

Account → Reports  •  `portal.click2call.com.au/account/reporting`

1

#### Navigate to Account → Reports

In the left-hand sidebar, click **Reports** under the Account section. The page will load showing the **Call Report by Line** form. The breadcrumb at the top will show **Account / Reports**.

2

#### Configure the report filters

The Reports page contains several filters that control what data is included in your report. Here is a full explanation of every field.

| Field | Description |

| Report type | The type of report to generate. Call Report by Line is the default and shows call activity summarised per phone line or extension. |

| Bill period | The billing period to report on. Defaults to the current billing period. You can select a previous billing period from the dropdown to review historical data. |

| Calendar month | Filter results to a specific calendar month. Select All Months to include all months within the selected bill period. |

| From Date / To Date | Narrow the report to a specific date range within the selected bill period. Enter dates in YYYY-MM-DD format (e.g. 2026-03-01). Leave blank to include all dates in the period. |

| Record Types | Filter by the type of billing record to include. Options include All billing records, inbound calls, outbound calls, or specific call types. Use this to isolate particular types of activity. |

| Search Filter | A free-text search field. Enter a phone number, extension name, or partial string to filter results to matching lines only. |

| Email Call Reports by Line | Set a schedule to automatically email this report. Options include Never, daily, weekly, or monthly. When set, the report will be emailed to the address in the Report Email Recipient field on the selected schedule. |

| Report Email Recipient | The email address to send scheduled reports to. Click Update to save the email address after entering it. |

3

#### Generate or export the report

Once you have configured your filters, use one of the two action buttons:

-

Submit — displays the report results on screen in the table below the form. The table shows each line with columns for Service, Name, Records, Answered, Busy, No Answer, Minutes, and Voice charges.

-

Export — downloads the report as a CSV file without displaying it on screen. Use this when you want to open the data in a spreadsheet application such as Excel or Google Sheets.

**Tip:** The **Totals** row at the bottom of the on-screen report shows the sum of all lines. This is useful for quickly seeing your total call volume and minutes for the selected period.

### Part 2 — Records

Account → Records  •  `portal.click2call.com.au/account/billingrecords`

4

#### Navigate to Account → Records

In the left-hand sidebar, click **Records** under the Account section. The page will load showing the **Billing Records** search form. Unlike Reports, this page shows every individual call as a separate row, giving you a granular view of all activity on your account.

5

#### Configure the search filters

The Billing Records page has a comprehensive set of filters to help you find exactly the calls you are looking for. Here is a full explanation of every field.

| Field | Description |

| Bill Period | The billing period to search within. Defaults to the current period. Select a previous period from the dropdown to search historical records. |

| Call Type | Filter by the type of call — for example, all call types, inbound, outbound, or specific call categories. Useful for isolating inbound-only or outbound-only activity. |

| Calling Number | The number that made the call (the originating number). Enter a full or partial number to search for calls from a specific caller. Format: 6492345678. |

| Called Number | The number that was dialled (the destination number). Enter a full or partial number to search for calls to a specific number. Format: 64289212345. |

| From Date / To Date | Narrow results to a specific date range. Enter dates in YYYY-MM-DD format. Leave blank to search across the entire selected bill period. |

| Calls longer than (seconds) | Filter out very short calls by entering a minimum duration in seconds. For example, entering 30 will only show calls that lasted 30 seconds or longer. Useful for excluding unanswered or very brief calls from your results. |

| Billing Group | If your account uses billing groups to separate lines or departments, select a specific group to filter results to that group only. Defaults to All Groups. |

| Answered Calls | When ticked, only calls that were answered will be included in the results. Untick to include all calls regardless of whether they were answered. |

| Charged Items | When ticked, only calls that incurred a charge will be included. This is useful for reviewing exactly which calls contributed to your bill. |

| Results Limit | The maximum number of records to return per search. Defaults to 10,000. If your account has a very high call volume, you may need to narrow your date range to stay within this limit, or use the Export function to download the full dataset. |

6

#### Search or export billing records

Once you have set your filters, use one of the two action buttons:

-

Search — displays matching call records on screen in a paginated table. Use the **Results per page** dropdown and the **Previous / Next** buttons to navigate through results.

-

Export — downloads the matching records as a CSV file. The export respects all active filters, so you will only receive the records that match your search criteria.

**Note:** If the search returns **No Results Found**, check that the selected **Bill Period** contains activity and that your filters are not too restrictive. Try removing the date range or unchecking the **Answered Calls** and **Charged Items** filters to broaden the search.

### Frequently asked questions

What is the difference between Reports and Records?

Reports provide a summarised view of call activity grouped by phone line or extension — showing totals for answered calls, busy calls, no-answer calls, total minutes, and charges. Records provide a detailed view of every individual call, including the exact calling and called numbers, call duration, date and time, and whether the call was charged. Use Reports for an overview and Records when you need to investigate specific calls.

Can I schedule reports to be emailed automatically?

Yes. On the Reports page, use the **Email Call Reports by Line** dropdown to select a schedule (daily, weekly, or monthly). Enter the recipient's email address in the **Report Email Recipient** field and click **Update** to save. The report will be emailed automatically on the selected schedule. This feature is available on the Reports page only — the Records page does not support scheduled email delivery.

How far back can I search call records?

Both Reports and Records are organised by billing period. You can select any previous billing period from the **Bill Period** dropdown to access historical data. Records are retained from the date your account was created, so you can search as far back as your account history allows.

My search returns No Results Found — what should I check?

First, confirm that the selected **Bill Period** is the correct one — it is easy to accidentally leave it on the current period when you intended to search a previous one. Next, remove any date range filters and uncheck the **Answered Calls** and **Charged Items** checkboxes to broaden the search. If you are searching by phone number, ensure the number is entered in the correct format (e.g. `6492345678` without spaces or dashes).

What does the Calls longer than field do?

This filter lets you exclude very short calls from your results. Enter a duration in seconds — for example, entering `10` will only show calls that lasted more than 10 seconds. This is useful for filtering out unanswered calls, voicemail drops, or very brief accidental calls that would otherwise clutter your results.

Can I export more than 10,000 records at once?

The default results limit is 10,000 records per search. If your account has more than 10,000 calls in a period, narrow the date range using the **From Date** and **To Date** fields and run multiple exports to cover the full period. For example, export the first two weeks of the month, then the second two weeks, and combine the files in a spreadsheet application.

What format are the dates in the exported CSV?

Dates in the exported CSV files are in `YYYY-MM-DD` format and times are in 24-hour format. If you are importing the CSV into accounting software or a reporting tool, you may need to reformat the date column to match the expected format of that application.

Can I see call recordings from the Records page?

The Billing Records page shows call metadata (date, time, numbers, duration, charges) but does not provide access to call recordings. Call recordings, if enabled on your account, are accessible from the **Media** section of the portal.

## Plans, Numbers and Channels: What You Pay For

Source: https://www.click2call.com.au/help/plans-numbers-and-channels

You pay for [each phone number](https://www.click2call.com.au/business-phone-numbers/) on its own plan, and extensions are free. Your account also has a number of channels: how many calls can be in progress at once. This guide explains each charge and how to change a number’s plan.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### What each number costs

| Plan | Price | What it’s for |
| Business Line | $25 + GST a month ($27.50) | A full business line for making and receiving calls, with 300 outbound minutes a month included. |
| Business Number Older accounts may show Inbound Business Number | $10 + GST a month ($11.00) | A number for receiving calls, with no included minutes. Your extensions can call out showing it at standard rates. |
| Teams Line | $25 + GST a month ($27.50) | A number used for calling inside Microsoft Teams. Each Teams user needs this line: a Business Number can’t be used with Teams. Done-for-you set-up is a one-off $300 + GST, whatever the size of your team. |
| Internal extension | Free | A short extension on your phone system, for a person, a voicemail box or a feature. |

New 04 mobile, 1300 and 1800 numbers have a one-off $100 + GST ($110 including GST) establishment fee, which new city and regional numbers don’t. After that a mobile costs the same as a local number: $10 + GST a month to receive calls (the plan is called Australian Mobile Number), or $25 + GST a month as a Business Line with 300 outbound minutes included. You add any new number yourself in the portal under **Account → Numbers**, and the portal takes the fee from your credit; the [add a phone number guide](https://www.click2call.com.au/help/how-to-add-phone-number) shows each step. If no numbers are listed for the type or area you want, email support@click2call.com.au and we will have more listed.

When you add a number partway through a month, you first pay for the part of the month that is left. After that it is charged in full each month. The portal shows this as **Payable now** before you add the number: any establishment fee plus the rental to your next bill date, including GST.

### Included minutes belong to one number

The 300 minutes on a Business Line are used only by calls made from that number. Calls made from your other numbers or extensions are charged per minute, even though they are on the same account and the same bill. If your minutes seem unused, check which number the calls were made from.

### Your three logins

Three different logins are easy to mix up. Only the SIP login decides which line a phone’s calls use.

| Login | What it is | Where it’s set | What it changes |
| Portal login | Your email and password for portal.click2call.com.au. Staff can have their own. | Account → Logins (your own password: Account → Details) | What you can see and change in the portal, such as settings, billing and recordings. It doesn’t make or take calls. |
| Line Manager “user on a number” | The portal user a number or extension is assigned to. | Voice → Line Manager | Which portal user the line belongs to, so that user can see and manage it. It doesn’t sign in any phone or change which line a phone uses. |
| App or Web Phone SIP login | The line’s SIP username and password, or its QR code. The username is the number (for example 61755501234 for (07) 5550 1234) or an extension line ID. | The line’s page in Voice → Line Manager | Which line the phone uses, and so which line each call out is billed to. Signed in to the Business Line, calls use its 300 minutes. Signed in to an extension, calls are charged per minute. |

For example, a salesperson has their own portal login and an app signed in to extension 11. Assigning them as the user on the Business Line (07) 5550 1234 in Line Manager doesn’t move their calls. Signing their app in to (07) 5550 1234 with its QR code does, and their calls then use its 300 minutes. They keep their portal login, and you don’t need to delete the extension.

**Credit** means your prepaid balance: monthly fees and call charges come out of it. **Included minutes** belong to a Business Line and cover only calls out from that line. If your credit runs out, a $5 IOU allowance keeps calls out working until the balance goes below −$5, and a top-up of $10 or more clears it. See [adding credit](https://www.click2call.com.au/help/how-to-add-account-credit).

### See what you are paying for

- **Account → Numbers** lists every number and extension with its line type, line plan, minutes used and monthly cost including GST.
- **Account → Plan → Line Plans** shows the plan on each number. The portal uses the same names: Business Number, Business Line and Teams Line. Numbers added before November 2026 may still show Inbound Business Number, which is the same plan as a Business Number.
- **Current Account Details**, at the bottom of the Plan page, lists every monthly charge on the account.

### Change a number’s plan

- Go to **Account → Numbers**.
- Under **Your Numbers**, click **Edit this number** next to the number.
- Choose the new **Line plan**. You can also change the **Line type** to Voice, Web Conference or Microsoft Teams.
- Click **Update Line**.

### Your account plan and bundles

**Account → Plan → Account Plan** shows the base plan for the whole account: its monthly charge and what it includes, such as channels. Account bundles are minute bundles that any number on the account can use. If bundles are available on your account, you will find them under **Account → Plan → Account Bundles**.

### Channels: how many calls at once, and adding more

A channel is one call in progress, in or out. Think of it as a single phone line. With 2 channels, your business can have at most 2 calls going at the same time. If a third call comes in while both are busy, that caller goes to voicemail or hears a busy tone.

Your account includes 2 channels. Each Business Line or Teams Line you add brings one more, so an account with three lines can have 5 calls at once. Business Numbers and free extensions don’t add channels.

#### How many channels you need

Count how many people are likely to be on the phone at the same moment, not how many staff you have. A good rule of thumb for a typical office is 1 channel for every 3 to 4 people who share the phones. For example, 10 staff answering one Business Number from free extensions would usually need 3 or 4 channels. A busy reception desk, a sales team making calls, or a call queue that holds callers needs more. If callers often get a busy tone or go to voicemail when someone is free, you are probably short of channels.

#### Add channels in the portal

Extra channels are $3 + GST a month each. You can add them at any time.

- Log in to the portal and go to **Account → Plan**.
- Click the **Channels** tab to see how many channels you have now.
- From the dropdown, choose the **total number of channels** you need, not the number to add. The portal works out how many are new and what they cost.
- Review the monthly cost and the part-month (pro-rata) cost for the rest of this month, then click **Update Channels**. The new channels work straight away.

If you connect your own phone system by SIP trunk, see [connecting a PBX by SIP trunk](https://www.click2call.com.au/help/sip-trunk-pbx-setup). To compare costs for your whole set-up, use the calculator on the [pricing page](https://www.click2call.com.au/pricing/).

**Good to know:** Prices are in Australian dollars. Your call charges and monthly fees come out of your account credit, so keep enough credit on the account or turn on automatic top-ups.

# AI Features

## Setting Up the AI Receptionist

Source: https://www.click2call.com.au/help/how-to-set-up-ai-receptionist

**Not an AI voice agent.** The AI Receptionist is an automated call routing tool — similar to a traditional auto attendant (press 1 for Sales, press 2 for Support), but instead of pressing numbers, callers simply say what they need. The AI matches what the caller says to the department descriptions you configure, then transfers the call to the right number or extension. A real person answers the call. The AI Receptionist does not hold a conversation, answer questions, or act as a virtual agent. If you are looking for an AI voice agent, view the [AI Agents help guide](https://www.click2call.com.au/help/how-to-set-up-ai-agents).

The AI Receptionist answers incoming calls automatically, plays a welcome greeting, listens to the caller's request, and routes the call to the correct department or person. This guide shows you how to set it up.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Setting Up the AI Receptionist, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your user
credentials.

2

#### Navigate to AI Receptionist

In the main portal navigation,
click **AI**, then select **AI Receptionist** from the
left-hand menu.

3

#### Configure the Welcome
Message

This is the first message your callers will hear when the AI Receptionist picks up. Enter a short, friendly greeting that tells the caller to say the name of the department or reason for their call. For example: `'Hello, thank you for calling. Please say the name of the department you need, such as Sales, Support, or Accounts.'`

The caller does not need to press any buttons. They simply speak their request and the system matches it to one of your configured departments.

You can also configure the
following settings in this section:

- **AI Voice:** Choose the voice and language for the
receptionist.

- **Replay Message:** The number of times a message will
be replayed if the caller is silent.

- **Silence Timeout:** The seconds of silence to wait
before replaying a message.

- **Total Timeout:** The total seconds of silence before
the call is ended or routed to the default.

- **Hold/Failure Message:** Toggle on or off messages for
hold and call failure scenarios.

4

#### Add Departments

Departments are the core of the AI Receptionist. When a caller speaks their request, the AI compares what they said against each department's description and routes the call to the best match. Think of each department as equivalent to one option on a traditional auto attendant menu — except the caller says what they need rather than pressing a number.

Click the **Add a new Department** button to get started. You can add as many departments as you need — for example, Sales, Support, Accounts, and Reception.

5

#### Create a New Department

Fill in the details for your new
department:

- **Department Name:** A friendly name, e.g.,
'Sales' or 'Support'.

- **Description:** This is the most important field. Write a clear description of what this department handles and include the words or phrases a caller might say when they want to reach it. For example, for a Sales department you might write: 'Sales, new enquiries, quotes, pricing, buying, purchasing, products'. The AI matches the caller's spoken words against this description to decide where to route the call. The more relevant keywords you include, the more accurately calls will be routed.

- **Route to Number:** The phone number or extension where
calls for this department should be sent.

6

#### Configure Call Flow Settings

Finally, define how calls get to
the AI Receptionist and what happens if a department can't be identified.

- **Incoming Call Routing:** Select which of your main
business numbers should be answered by the AI Receptionist.

- **Default Route:** Set a fallback number where the call
will be sent if the AI cannot determine the correct department from the caller's
request.

- **Allow Transfers to User Extensions:** Toggle whether
callers can be transferred directly to a user's extension.

7

#### Test the AI Receptionist

Call one of the numbers you assigned to the AI Receptionist from an external phone. When prompted, say the name of a department or a phrase a real caller might use — for example, 'I'd like to speak to someone about a quote' or just 'Sales'. Confirm that the call transfers to the correct destination. Test each department you have configured. If a call routes incorrectly, update the department description to include more specific keywords.

### Routing clients to their account manager

Callers do not need to know who looks after them. Make one department for each account manager and list their clients in its description:

- **Department Name:** the manager, for example Sam – account manager.
- **Description:** the client businesses Sam looks after, for example Ridgeline Transport, Bluewater Dental, Northside Joinery, plus anything else a caller might say.
- **Route to Number:** Sam’s extension.

A caller who says “I’m Jamie from Ridgeline Transport” is matched to Sam’s department and transferred. When a client moves to another manager, move their name to that manager’s description. A team leader can do this with their own [portal login](https://www.click2call.com.au/help/how-to-add-portal-logins).

**A backup for each manager:** point the department at a [hunt group](https://www.click2call.com.au/help/hunt-groups) that rings the manager first and then their backup, instead of at one extension.

### Screening sales calls

Add a department for calls you do not want put through, with a description such as sales calls, marketing, advertising, special offers, suppliers selling a product, and route it to a voicemail box. Those callers are sent to voicemail instead of to you.

**Good to know:** For new enquiries, route a department to the [Answer Agent](https://www.click2call.com.au/help/how-to-set-up-answer-agent), which can take the caller’s details or [book an appointment](https://www.click2call.com.au/help/ai-appointment-booking). The AI Receptionist, Answer Agent and AI Agent are included at no extra cost.

## Connecting an AI Voice Agent to Your Number

Source: https://www.click2call.com.au/help/how-to-connect-ai-voice-agent

Point an Australian phone number at an AI voice agent. Click2Call has built-in profiles for the major platforms — ElevenLabs, OpenAI, xAI, Retell, VAPI and others — and anything else that speaks SIP connects by registration. This guide covers both, plus the three settings that catch most people out.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Connecting Your Agent, Step by Step

1

#### Check whether your provider is built in

Open **Voice → Profiles** and open the **Connection Type** list. Click2Call ships ready-made profiles for the major AI voice platforms:
[Eleven Labs AI](https://www.click2call.com.au/help/how-to-connect-elevenlabs)[OpenAI](https://www.click2call.com.au/help/how-to-connect-openai)[xAI](https://www.click2call.com.au/help/how-to-connect-xai)[Retell AI](https://www.click2call.com.au/help/how-to-connect-retell-ai)[VAPI AI Integration](https://www.click2call.com.au/help/how-to-connect-vapi)[Synthflow](https://www.click2call.com.au/help/how-to-connect-synthflow)[LiveKit Cloud](https://www.click2call.com.au/help/how-to-connect-livekit)[Cloudonix](https://www.click2call.com.au/help/how-to-connect-cloudonix)[Twilio Integration](https://www.click2call.com.au/help/how-to-connect-twilio)
If your provider is on that list, select it and Click2Call fills in the SIP route for you. A few profiles ask for one identifier — an OpenAI Project ID, a VAPI Assistant ID, a Twilio or LiveKit subdomain — and the rest need nothing at all. Each name above links to a step-by-step guide covering both ends of the connection.
Not on the list? That is fine — anything that speaks SIP still connects using the generic method in the next step.

2

#### For any other provider, use SIP Registration

Set **Connection Type** to **SIP Registration**. Your AI platform then registers to Click2Call the way a softphone or desk phone does, using the phone number as its username.
This is the step people most often get wrong. It is tempting to pick SIP Peering (Direct IP) because you are joining two platforms — but peering means the two ends trust each other by IP address, with no credentials at all. If you have a username and password, you want registration.

3

#### Get the credentials for the line

Open **Voice → Line Manager**. Each number has a **Password** column with a **View** control that reveals the SIP password for that line. The username is the number itself, in full international format.
Treat the line password as a credential. Anyone holding it can register a device as that number and place calls billed to your account.

4

#### Enter the details on the AI platform

In the platform’s SIP or trunk settings, choose registration-based authentication — some platforms label this “username and password” as opposed to “IP” — then enter the values below.

### SIP Credentials Reference

Enter these values exactly as shown into your phone's SIP account settings.

| Username / Login / User ID | Your Click2Call phone number including country codee.g. 61234567890 |

| Authorisation Name / Display Name | Your Click2Call phone number including country codee.g. 61234567890 |

| Password | Your Click2Call password (set in the Password box on the number’s row in Voice → Line Manager) |

| Host / Proxy / Domain | sip.click2call.com.au |

| Outbound Proxy | sip.click2call.com.au |

| SIP Transport | UDP, TCP, or TLS — TLS preferred |

| SIP Port | 5060 or 50600 (UDP/TCP)  •  5061 (TLS) |

| DTMF Mode | RFC 2833 (also listed as AVT or Out-of-Band) |

| STUN Server | Not required |

5

#### Check the number is on the right profile

Back in **Line Manager**, confirm the **Profile** column for that number points at the profile you configured.
This one catches almost everybody. The default profile applies to every line with no profile assigned, and new numbers land on it automatically — so a number left on Default quietly ignores the profile you just spent your morning setting up.

6

#### Set the time zone on the profile

While you are in the profile, check the **Time Zone**. Every time-based behaviour on the account reads it — business hours, after-hours routing and call queue schedules all follow this setting.
If the phones open and close at the wrong local time, this is almost always why.

7

#### Test it

Ring the number from a mobile. Your agent should answer within a couple of seconds.
If the call reaches Click2Call voicemail instead, work through the troubleshooting below.

### The address to allowlist

When Click2Call delivers a call to an external SIP endpoint — any of the built-in provider profiles, or your own **Inbound SIP URI Route** — the INVITE leaves our switch from:

52.63.154.234

That is the address to put on the provider’s IP allowlist, ACL or access control list. Click2Call cannot present a username and password on an outbound INVITE, so allowlisting is the only way a provider can trust us — if they challenge the call for credentials, it fails.

Some providers only accept individual addresses rather than CIDR ranges. This is a single address, so that is not a problem. Since the October 2026 platform upgrade it is the same address sip.click2call.com.au resolves to. If your provider still lists an older Click2Call address, replace it with this one.

### Guides for Each Built-In Provider

The Click2Call side is much the same for all of them. What differs is what the provider needs at their end — and whether you need to write any code at all.

| Provider | Click2Call field | At the provider end |

| Eleven Labs AI | no extra fields | No code |

| OpenAI | OpenAI Project ID | Needs a webhook |

| xAI | no extra fields | Needs a webhook |

| Retell AI | no extra fields | No code |

| VAPI AI Integration | VAPI Assistant ID | No code |

| Synthflow | no extra fields | No code |

| LiveKit Cloud | Subdomain and Region | Needs an agent worker |

| Cloudonix | no extra fields | Needs a voice application |

| Twilio Integration | Twilio Subdomain | TwiML or Studio Flow |

### Troubleshooting

#### 407 Proxy Authentication Required, over and over
Work out which way the 407 is travelling, because the two causes are opposites.
**The AI platform is being challenged as it registers to Click2Call.** The profile is set to **SIP Peering (Direct IP)** when it should be **SIP Registration**. Peering carries no username or password — the two ends trust each other by IP. If you have credentials, switch to SIP Registration and let the platform register in.
**The provider is challenging our outbound INVITE.** Their end is asking us to authenticate, which means our signalling address is not on their allowlist. Click2Call cannot present a username and password on an outbound INVITE, so this is never fixed with credentials — have the provider allowlist **52.63.154.234**, the address our switch sends INVITEs from. Callers hear “the number you have called is not available from this service” while this is happening.

#### Calls land on Click2Call voicemail instead of the agent
Check three things, in this order. Is the platform actually registered? Is the number assigned to your profile rather than Default? And is an **Inbound SIP URI Route** set on the profile? A URI route overrides delivery to registered endpoints and forces the call to that URI — so never set one on a profile that uses registration.

#### Registration fails, or the platform reports the endpoint unreachable
Make sure the transport matches the port. Port 5061 is TLS only; a platform set to UDP while pointing at 5061 will never connect. Use TLS on 5061, or UDP/TCP on 5060. All three transports are supported — we recommend TLS, but the right choice is whichever the platform at the other end handles well.

#### TLS connects but the platform rejects the certificate
Some SIP clients verify the TLS certificate hostname strictly and drop the connection before authenticating, reporting a certificate or hostname mismatch. Two ways forward. If the platform lets you relax hostname verification, do that and stay on TLS. If it does not, fall back to **TCP on port 5060** — Click2Call accepts UDP, TCP or TLS, so the connection will work, you just lose the encryption on the signalling. Either way it is worth telling [support](https://www.click2call.com.au/support/), because we would rather sort out TLS for you than leave you on TCP.

#### After-hours or queue schedules trigger at the wrong time
The profile **Time Zone** is set to the wrong region. Business hours, after-hours routing and queue schedules all read it. Correct the time zone on the profile and the schedules follow.

#### Everything looks right and the agent still does not answer
Confirm **Call Forward Always** is off on the line, and that no other call flow feature is configured on that number. A queue, ring group or auto-attendant on the same line takes the call before your agent does.

### Frequently Asked Questions

#### Which AI voice platforms are supported?
Ready-made profiles exist for Eleven Labs AI, OpenAI, xAI, Retell AI, VAPI, Synthflow, LiveKit Cloud, Cloudonix and Twilio. Anything else that speaks SIP connects using generic SIP Registration.

#### What happens if my AI platform doesn’t answer?
With a built-in profile (Eleven Labs AI, OpenAI, Retell AI and the others), Click2Call sends the call straight to the platform. If the platform doesn’t answer, the call is **not** failed over to voicemail or another number. If continuity matters, connect the platform with **SIP Registration** instead.

#### What address does my AI provider need to allowlist?
52.63.154.234. That is where outbound INVITEs leave our switch when a call is delivered to an external SIP endpoint. Since the October 2026 platform upgrade it is also the address sip.click2call.com.au resolves to. Replace any older Click2Call address on your provider with this one.

#### What username and password does the platform use?
Username and authorisation name are both the phone number in full international format. The password is the line password from Line Manager. Host and outbound proxy are sip.click2call.com.au.

#### Does the call still get recorded and transcribed?
Yes — provided **Recording Enabled** is ticked on the profile, calls answered by an AI agent are recorded, transcribed, summarised and sentiment-scored like any other. Those transcripts are how most customers improve what their agent says. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes. Port it across first — see [number porting](https://www.click2call.com.au/number-porting/) — then point it at your agent. Or test on a new number and move the main one once you are happy.

### If the AI platform does not answer

Set an overflow so a call the AI does not pick up still reaches someone. Send the department or group the AI answers for to voicemail, or to another number, when it is not answered. See [voicemail](https://www.click2call.com.au/help/how-to-set-up-voicemail), [hunt groups](https://www.click2call.com.au/help/hunt-groups) and [forwarding on no answer](https://www.click2call.com.au/help/how-to-forward-calls-to-mobile).

## Connecting ElevenLabs to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-elevenlabs

Click2Call has a built-in Eleven Labs AI connection profile, so pointing an Australian number at an ElevenLabs agent takes one dropdown at our end and a number import at theirs. No code — just your line’s username and password for the calls the agent makes.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### At a glance

Click2Call sideConnection Type **Eleven Labs AI** on a profile — the route and number format fill in automatically

Calls in to ElevenLabssip:sip.rtc.elevenlabs.io:5060;transport=tcp, no username or password

Calls out from ElevenLabsAddress sip.click2call.com.au, Transport TCP, Authentication on with the line’s username and password

Number format in ElevenLabs+61355551234 — +61, then the number without its leading 0

SIP trunk username61355551234 — the number exactly as Line Manager shows it, no plus

Code requiredNo — the agent is built in the ElevenLabs dashboard

Provider documentationElevenLabs SIP trunking

### Connecting ElevenLabs, Step by Step

1

#### Choose which numbers go to ElevenLabs

In the Click2Call portal open **Voice → Profiles**.

- **Every number on the account** — stay on the Default profile and edit that.
- **Only some numbers** — click **See other profiles**, then **Create New Profile**, and name it something like ElevenLabs AI. Profile names can be up to 15 characters.

2

#### Set the profile to Eleven Labs AI

Set **Connection Type** to **Eleven Labs AI**. The **Inbound SIP URI Route** fills in as sip:sip.rtc.elevenlabs.io:5060;transport=tcp and the number format is set to +E.164 automatically, so there is nothing to type. Tick **Recording Enabled** if you want calls recorded and transcribed, plus anything else you need, then click **Save New Profile** (or **Save ‘Default’ Profile**).
For calls the agent makes, this profile behaves like a normal SIP registration: ElevenLabs has to sign in with the line’s username and password, which you enter in step 6.

3

#### Put your numbers on the profile

If you made a new profile, open **Voice → Line Manager**, change the **Profile** column to it next to each number that should go to ElevenLabs, and click **Save Changes** at the bottom of the page.
While you are there, note the number as it appears in Line Manager (for example 61355551234) and the line’s password (click **View** above the Password column). You need both in step 6. If you stayed on Default, skip the profile change — every number without its own profile already uses it.

4

#### Email recordings and transcriptions to yourself (optional)

Recordings, transcriptions and call summaries always appear in the portal under **Recordings**. To have them emailed to you as well, set this on each number that goes to ElevenLabs:

- In **Voice → Line Manager**, click the number.
- Open **Other Settings → Call Recording**.
- Tick **Send a copy of all call recordings to my email address**.
- Enter the address that should receive them in **Alternative Email Address**.
- Click **Save Settings**.
This is set per number, not on the profile. Each number you add to ElevenLabs later needs it too.

5

#### Build the agent in ElevenLabs

In the ElevenLabs Agents dashboard, create the agent that should answer the phone — its prompt, voice, knowledge and tools. Everything is configured in their dashboard; there is nothing to deploy. When it is ready, open **More → Channels → Telephony**. This is where ElevenLabs keeps phone numbers.

6

#### Import your number from SIP trunk

Click **+ Import number**, choose **From SIP Trunk**, and fill in the form:

- **Label** — anything that helps you find it later, e.g. Click2Call.
- **Phone number** — +61 followed by the number without its leading 0. For 03 5555 1234 enter +61355551234.
Inbound Configuration

- **Media Encryption** — leave on Allowed, or set to Disabled.
- **Allowed Numbers** — add other numbers only if you need to.
- **Allowed Source IP Addresses** — leave off.
- **Remote Domains** — leave off.
- **Authentication** — leave off.
**Leave inbound Authentication switched off.** If a username and password are set there, ElevenLabs expects Click2Call to sign in to its platform, which we do not support, and every incoming call fails.

Outbound Configuration

- **Address** — sip.click2call.com.au (just the name, with no sip: in front)
- **Transport Type** — change it to **TCP**. ElevenLabs starts it on TLS.
- **Media Encryption** — Disabled
- **From Header Domain** and **Enabled Codecs** — leave as they are.
- **Authentication** — switch it on. Two more boxes appear:
- **SIP Trunk Username** — your Click2Call number exactly as Line Manager shows it, e.g. 61355551234
- **SIP Trunk Password** — the password for that line
**The username is not the same as the phone number above.** The phone number field takes the plus (+61355551234); the SIP Trunk Username takes the number as Line Manager shows it, with no plus (61355551234). A plus in the username makes outgoing calls fail.

**Optional:** to use TLS, keep the Address as sip.click2call.com.au and set Transport Type to TLS. Encrypted media can also work, but only if you force encryption on the line in the Click2Call portal first (Line Settings → Other Settings / Codecs).

Click **Import**. Open the number afterwards to check the outbound settings came out like this:

7

#### Assign the agent and test

In **Telephony**, click the number you just imported and choose your agent in the **Agent** list. Until an agent is assigned, calls reach ElevenLabs and go nowhere.
Then test both directions:

- **Calls in** — ring the number from a mobile. The agent should answer.
- **Calls out** — click **Outbound call** on the number and call your mobile.
Both calls show in the portal under **Records**. If either fails, work through the checks below.

8

#### Set up call transfers (optional)

To have the agent hand a caller straight to a person (a blind transfer using the REFER method), add a transfer in the agent’s tools, set **Destination Type** to **SIP URI**, and enter the number to transfer to as sip:NUMBER@sip.click2call.com.au — for example sip:61755551234@sip.click2call.com.au. Write the number as 61 followed by the number without its leading 0. For a mobile, that is 61 4xx xxx xxx.

### Troubleshooting

#### Incoming calls fail and never reach the agent
Check the **Inbound Configuration** on the imported number in ElevenLabs. If a username and password are set there, ElevenLabs is asking Click2Call to sign in, which we cannot do. Clear both fields and save. While this is happening, callers hear “the number you have called is not available from this service”.

#### Calls stopped reaching your agent
If it used to work, check these in order:

- In **Line Manager**, the number is still on your ElevenLabs profile.
- In ElevenLabs **Telephony**, the number is still there, written as +61 without the leading 0, with an agent assigned.
- Inbound **Authentication** on the number is switched off.
- Outbound **Address** is sip.click2call.com.au, not an old IP address, and **Transport Type** is TCP.
- If the line’s password was changed in the portal, update it in ElevenLabs too.
If it still fails, delete the number in ElevenLabs and import it again with the settings in step 6.

#### The call reaches ElevenLabs but no agent answers
Either the phone number was not imported as +61 followed by the number without its leading 0, or no agent is assigned to it. Check both in ElevenLabs under **More → Channels → Telephony**.

#### The agent answers, but calls it makes fail
Check that outbound **Transport Type** is TCP. New imports start on TLS. Then check the outbound sign-in: **Authentication** must be switched on. The SIP Trunk Username must be the number exactly as Line Manager shows it, with no plus (61355551234, not +61355551234), and the password must be the line’s current password. If the password was changed in the portal, update it in ElevenLabs too.

#### Transfers from the agent fail
The transfer destination must be a SIP URI in the form sip:NUMBER@sip.click2call.com.au, with Destination Type set to SIP URI.

#### Calls go to Click2Call voicemail instead
The number is on a profile other than your ElevenLabs one, so it never leaves for ElevenLabs. Check the Profile column in Line Manager, and remember a number with no profile assigned uses Default.

#### The agent answers but audio is one-way or silent
Usually a media encryption mismatch. Set Media Encryption to Disabled on the imported number in ElevenLabs, or force encryption on the line in the Click2Call portal if you want it on.

### Frequently Asked Questions

#### Do I need to write code?
No. This is one of the no-code providers — the agent is built in the ElevenLabs dashboard, and Click2Call needs one dropdown plus your line’s username and password. Compare that with [OpenAI](https://www.click2call.com.au/help/how-to-connect-openai) and [xAI](https://www.click2call.com.au/help/how-to-connect-xai), which both need a webhook you host.

#### What number format does ElevenLabs expect?
E.164 — +61355551234, not 03 5555 1234. Click2Call sends +E.164 automatically, so import it that way. The **SIP Trunk Username** is different: the number as Line Manager shows it, with no plus.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal, stored in Australia and New Zealand. To get them by email as well, see step 4. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile.

## Connecting OpenAI to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-openai

Click2Call has a built-in OpenAI connection profile: enter your Project ID and calls to your Australian number are routed to the OpenAI Realtime API. This guide covers both ends — what to set up in the OpenAI platform, and what to configure in Click2Call.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Before you start: this one needs code
OpenAI’s SIP integration is not a no-code setup. When a call arrives, OpenAI sends a realtime.call.incoming event to a webhook you host, and your code has to accept the call before any audio connects. If you want an agent you configure in a dashboard with no server of your own, [ElevenLabs, Retell or Synthflow](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent) are the simpler choices — Click2Call supports those too.

### Connecting OpenAI, Step by Step

1

#### Find your OpenAI Project ID

Sign in at platform.openai.com and open **Settings → Project → General**. The Project ID is shown there and begins with proj_.
Copy it — this is the one value Click2Call needs.
**Do not enter your OpenAI API key or webhook signing secret into Click2Call.** Click2Call only needs the Project ID. Keep the API key and signing secret on your own server, in a secret store or environment variables — never in browser code, prompts, source code or the portal.

2

#### Set up a webhook that accepts calls

In the OpenAI platform, open **Settings → Project → Webhooks** and register a public HTTPS endpoint you control, subscribed to the realtime.call.incoming event.
When someone rings your number, OpenAI sends that endpoint a realtime.call.incoming event containing a call_id. Your code accepts the call using that id, and that is also where you give the agent its model, instructions, voice, tools and transcription settings:

```
POST https://api.openai.com/v1/realtime/calls/{call_id}/accept
Authorization: Bearer <OPENAI_API_KEY>
Content-Type: application/json

{
"type": "realtime",
"model": "gpt-realtime-2.1",
"instructions": "You are the voice assistant for Example Company."
}
```
Verify OpenAI’s webhook signature before trusting an event, and handle duplicate deliveries of the same event safely.
This is the step that catches people. Until your webhook accepts the call, the phone will ring and nothing will answer. OpenAI’s own Realtime API with SIP guide has the request format and sample code.

3

#### Create the profile in Click2Call

In the portal open **Voice → Profiles**, set **Connection Type** to **OpenAI**, and paste your Project ID into the **OpenAI Project ID** field.
That field is mandatory — the profile will not save without it. Click2Call then routes calls to sip:<PROJECT_ID>@sip.api.openai.com:5061;transport=tls and sets the number format to +E.164 automatically. There is no SIP URI to type.
To send every number on the account to OpenAI, edit the Default profile instead of making a new one — it applies to every line without its own profile.

4

#### Assign your number to the profile

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The default profile applies to every line that has no profile assigned, and new numbers land on it automatically. A number left on Default will ignore everything you just configured.

5

#### Check the time zone, then test

While you are in the profile, confirm the **Time Zone** matches where the business operates — business hours, after-hours routing and queue schedules all read it.
Then ring the number from a mobile. Check, in order: the call reaches OpenAI, your endpoint receives realtime.call.incoming and logs the call_id, an event with a bad signature is rejected, your server’s accept request succeeds and the agent answers with the model, voice and instructions you set.

6

#### Transfer callers to a person

There are two ways to hand a caller to a human. Which one you use depends on how your call flow is built.
A. Transfer the call the agent is on
Your server asks OpenAI to transfer the active call, and OpenAI sends a SIP REFER back to Click2Call:

```
POST https://api.openai.com/v1/realtime/calls/{call_id}/refer
Authorization: Bearer <OPENAI_API_KEY>
Content-Type: application/json

{ "target_uri": "tel:+61755551234" }
```
B. Start a new call back into Click2Call
If your application, PBX or SBC places a new SIP call to Click2Call, that call has to sign in as one of your lines using SIP digest authentication:

- **SIP server** — sip:sip.click2call.com.au:5061;transport=tls
- **Username / User ID** — the number exactly as Line Manager shows it, e.g. 61355551234
- **Password** — the password for that line, stored securely
- **Caller ID and destination** — can be +E.164, e.g. +61355551234
**The username stays in Line Manager format.** It is not converted to +E.164: authenticate as 61355551234 even when the caller ID is +61355551234. And do not use the OpenAI SIP address as your Click2Call server — the Project ID routes calls to OpenAI; the line’s username and password are for calls back to Click2Call.

### Troubleshooting

#### The profile will not save
The **OpenAI Project ID** field is empty or malformed. It is mandatory, and the value should begin with proj_. Copy it from Settings → Project → General rather than typing it.

#### The phone rings but nothing answers
Almost always the webhook. Either it is not registered in the OpenAI project, it is not reachable from the internet, or it is receiving the event but not accepting the call. Check your endpoint logs for a realtime.call.incoming event. If none arrives, check the Project ID on the profile, that the number is on that profile, that the webhook belongs to the same OpenAI project, and that realtime.call.incoming is enabled. If the event arrives, check your handler reads the call_id and its accept request uses a valid API key.

#### OpenAI returns 401 on a transfer
Check the target_uri in your refer request. For a new call you start back into Click2Call, check the line’s username and password.

#### Click2Call rejects the sign-in on a call back to us
Check the username format first: it must be the number as Line Manager shows it, 61355551234, not +61355551234. Then check the line’s current password.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than your OpenAI profile, so the call never leaves for OpenAI at all. Check the Profile column in Line Manager.

#### Calls connect but the agent has no context
Context is supplied by your code at the moment it accepts the call, not by Click2Call. Review the accept request in OpenAI’s SIP guide — that is where the session instructions belong.

### Frequently Asked Questions

#### Do I need to write code?
Yes, for OpenAI specifically. The Click2Call side is configuration only, but OpenAI requires a webhook you host to accept each call. If you would rather not run a server, ElevenLabs, Retell and Synthflow are configured entirely in their own dashboards — see [connecting an AI voice agent](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent).

#### Where is my Project ID?
platform.openai.com → Settings → Project → General. It starts with proj_.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Most businesses test on a new number and move the main one once the agent behaves.

## Connecting Retell AI to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-retell-ai

Retell does not sell Australian numbers, so bringing your own is the only way to put a Retell agent on a local landline or a 1300 number. Click2Call has a built-in Retell AI connection profile that makes it a one-dropdown job.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### At a glance

Click2Call sideConnection Type **Retell AI** on a profile — the route and number format fill in automatically

Calls in to Retellsip:sip.retellai.com;transport=tcp, set by the profile

Calls out from RetellTermination URI sip.click2call.com.au, TLS, signed in with the line’s username and password

Number format in Retell+61355551234 — +61, then the number without its leading 0

SIP trunk user name61355551234 — the number exactly as Line Manager shows it, no plus

Code requiredNo — the agent is built in the Retell dashboard

Provider documentationRetell AI custom telephony

### Connecting Retell AI, Step by Step

1

#### Choose which numbers go to Retell

In the Click2Call portal open **Voice → Profiles**.

- **Every number on the account** — stay on the Default profile and edit that.
- **Only some numbers** — click **New Profile** and name it something like Retell.

2

#### Set the profile to Retell AI

Set **Connection Type** to **Retell AI**. The **Inbound SIP URI Route** fills in as sip:sip.retellai.com;transport=tcp and the number format is set to +E.164 automatically. Leave **Access Control List** blank. Tick anything else you want, such as **Recording Enabled**, set the **Time Zone** to where the business operates, then click **Save**.

3

#### Put your numbers on the profile

If you made a new profile, open **Voice → Line Manager**, change the **Profile** column to it next to each number that should go to Retell, and click **Save Changes**.
Note the number as it appears in Line Manager (for example 61355551234) and the line’s password. You need both in step 5.

4

#### Build the agent in Retell

In the Retell AI dashboard, create the agent that should answer the phone — prompt, voice, functions and knowledge base. It is all dashboard configuration; there is nothing to deploy.

5

#### Connect your number via SIP trunking

In Retell open **Deploy → Phone Numbers**, click **+** and choose **Connect to your number via SIP trunking**. Fill in:

- **Phone Number** — +61 followed by the number without its leading 0, e.g. +61355551234.
- **Termination URI** — sip.click2call.com.au
- **SIP Trunk User Name** — your Click2Call number exactly as Line Manager shows it, e.g. 61355551234
- **SIP Trunk Password** — the password for that line
- **Nickname** — optional
- **Outbound Transport** — TLS is recommended; TCP and UDP also work
**The user name is not the same as the phone number.** The phone number takes the plus (+61355551234); the SIP Trunk User Name is the number as Line Manager shows it, with no plus (61355551234).

Click **Save**.
Retell does not sell Australian geographic numbers, so connecting a Click2Call number is how you get an AI agent answering a local landline or a 1300 number.

6

#### Assign the agent

Open the number in Retell and, under **Inbound Call Agent**, choose your agent as the **Call Agent**. Until one is assigned, calls arrive at Retell and are not answered. While you are there:

- **Allowed Inbound Countries** — usually All countries allowed.
- **Fallback Number** (optional) — where calls go if Retell has reached its call limit and cannot answer, e.g. another of your numbers in +61… format.
- **Outbound Call Agent** (optional) — if the agent will make calls, choose it here and set **Allowed Outbound Countries** to Australia. Retell may ask you to verify your identity first.

7

#### Test the call

Ring the number from a mobile. The agent should answer. In Retell, **Monitor → Live Monitoring** shows the call as Phone Inbound with the From and To numbers. Check you have two-way audio, the caller ID comes through, and the call ends normally. It also appears in your Click2Call call records.

### Troubleshooting

#### The call reaches Retell but no agent answers
The phone number in Retell is not +61 followed by the number without its leading 0, or no Inbound Call Agent is assigned to it. Check both on the number in Deploy → Phone Numbers.

#### The agent answers, but calls it makes fail
Check the SIP trunking settings on the number: Termination URI sip.click2call.com.au, SIP Trunk User Name the number as Line Manager shows it with no plus, and the line’s current password. If the password was changed in the portal, update it in Retell too. Also check Allowed Outbound Countries includes Australia.

#### Calls stopped after our move to the new platform
Open the number in Retell and check the Termination URI is sip.click2call.com.au rather than an old IP address.

#### Calls go to Click2Call voicemail instead
The number is on a profile other than your Retell one, so the call never leaves for Retell. Check the Profile column in Line Manager, and remember a number with no profile assigned uses Default.

#### The agent answers but cannot transfer calls
Warm and cold transfers are configured in the Retell agent, not in Click2Call. If a transfer target is another extension on your account, dial it as a full number rather than an internal extension.

### Frequently Asked Questions

#### Do I need to write code?
No. Retell is one of the no-code providers. Compare with [OpenAI](https://www.click2call.com.au/help/how-to-connect-openai) and [xAI](https://www.click2call.com.au/help/how-to-connect-xai), which both need a webhook you host.

#### Do I have to buy a number from Retell?
No — that is the point of this setup. Retell does not sell Australian geographic numbers, so importing a Click2Call number is how you get an agent on a local landline or a [1300 number](https://www.click2call.com.au/1300-numbers/).

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Connecting Synthflow to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-synthflow

Click2Call has a built-in Synthflow connection profile, including their non-standard inbound port, so putting a Synthflow assistant on an Australian number is one dropdown here and a number import there.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### At a glance

Mandatory Click2Call fieldNone — just pick the connection type

Where Click2Call sends callssip:sipin.synthflow.ai:35681;transport=tcp

AuthenticationIP allowlist on the Synthflow side — add 52.63.154.234

Number format+E.164, set automatically

CodecsG.711 recommended, Opus supported — both standard on Click2Call

Code requiredNo — the assistant is built in the Synthflow dashboard

Provider documentationSynthflow SIP integration

### Connecting Synthflow, Step by Step

1

#### Build the assistant in Synthflow

In the Synthflow dashboard, create the assistant that should answer the phone — prompt, voice, actions and knowledge. It is all dashboard configuration.

2

#### Import your Click2Call number into Synthflow

Open **Phone Numbers** and use the **Import Phone Number** form:

- **Number type** — Custom.
- **Phone number** — E.164 format, e.g. +61355551234.
- **Friendly name** — whatever helps you find it later.
Click2Call cannot present a username and password on an outbound INVITE, so the provider has to trust us by **IP allowlist**. Allowlist **52.63.154.234** — that is the address our switch sends INVITEs from. If a provider will only accept authenticated INVITEs, the connection has to run the other way round — the provider registers to Click2Call as the number, which is the generic method in [connecting an AI voice agent](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent).

3

#### Assign the assistant to the number

Attach the assistant to the imported number so inbound calls have somewhere to land.

4

#### Create the profile in Click2Call

In the Click2Call portal open **Voice → Profiles** and set **Connection Type** to **Synthflow**.
There are no extra fields. The **Inbound SIP URI Route** line already shows sip:sipin.synthflow.ai:35681;transport=tcp. The port is non-standard, which is normal for Synthflow, and Click2Call handles it for you.

5

#### Assign your number, then check the time zone

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The Default profile applies to every line with no profile assigned, and new numbers land on it automatically — a number left on Default will ignore everything you just configured. While you are in the profile, set the **Time Zone** to where the business operates: business hours, after-hours routing and queue schedules all read it.

6

#### Test the call

Ring the number from a mobile. The assistant should answer and the call should appear in the Synthflow call log.

### Troubleshooting

#### The provider replies 407 Proxy Authentication Required
The provider is challenging our INVITE for a username and password, which means our signalling address is not on their allowlist. Click2Call cannot answer that challenge on an outbound call, so the fix is always at the provider end — allowlist 52.63.154.234 rather than issuing credentials. While this is happening, callers hear “the number you have called is not available from this service”.

#### The call reaches Synthflow but nothing answers
The number was not imported in +E.164 format, or no assistant is assigned to it. Check both on the Synthflow Phone Numbers screen.

#### Synthflow documentation mentions a different host and port
Synthflow publishes several SIP endpoints, including sip.synthflow.ai:32681 for UDP or TCP and sip.synthflow.ai:32682 for TLS. The built-in Click2Call profile uses their dedicated inbound host, sipin.synthflow.ai:35681, so you do not need to choose — leave it as it is.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the provider profile, so the call never leaves for the provider at all. Check the Profile column in Line Manager.

#### The assistant answers but audio is choppy
Check the codec on the Synthflow side. G.711 is the safest choice and is what Click2Call offers by default; Opus works too but is more sensitive to a poor connection.

### Frequently Asked Questions

#### Do I need to write code?
No. Synthflow is one of the no-code providers. [OpenAI](https://www.click2call.com.au/help/how-to-connect-openai) and [xAI](https://www.click2call.com.au/help/how-to-connect-xai) both need a webhook you host.

#### Why is the port so unusual?
Synthflow runs its inbound SIP service on a high port rather than the usual 5060. The built-in profile already points at it, so there is nothing for you to configure.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Connecting Vapi to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-vapi

Vapi is the shortest setup of all the built-in profiles: copy your Assistant ID out of the Vapi dashboard, paste it into Click2Call, assign your number. There is nothing to configure at the Vapi end.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### At a glance

Mandatory Click2Call field**VAPI Assistant ID** — the assistant's UUID

Where Click2Call sends callssip:<assistant_id>@sip.vapi.ai:5060

AuthenticationNone required — Vapi's hosted SIP endpoint does not use registration

Number format+E.164, set automatically

Code requiredNo for call routing; only if you add custom tools to the assistant

Provider documentationVapi SIP introduction

### Connecting Vapi, Step by Step

1

#### Build the assistant in Vapi

In the Vapi dashboard, create the assistant that should answer the phone — prompt, voice, model and any tools it needs.

2

#### Copy the Assistant ID

Open the assistant and copy its **ID**. It is a UUID, shown alongside the assistant in the dashboard and also returned by the GET /assistant API endpoint.
This is the only value Click2Call needs. Vapi identifies the assistant from the user part of the SIP address, so there is no separate phone-number import step at their end and no SIP credentials to exchange.

3

#### Create the profile in Click2Call

In the Click2Call portal open **Voice → Profiles** and set **Connection Type** to **VAPI AI Integration**.
Paste the Assistant ID into the **VAPI Assistant ID** field. It is mandatory — the profile will not save without it. Click2Call then builds the route for you, shown under the field as sip:<assistant_id>@sip.vapi.ai:5060, and sets the number format to +E.164.

4

#### Assign your number, then check the time zone

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The Default profile applies to every line with no profile assigned, and new numbers land on it automatically — a number left on Default will ignore everything you just configured. While you are in the profile, set the **Time Zone** to where the business operates: business hours, after-hours routing and queue schedules all read it.

5

#### Test the call

Ring the number from a mobile. The assistant should answer, and the call should appear in the Vapi call log.

### Troubleshooting

#### The provider replies 407 Proxy Authentication Required
The provider is challenging our INVITE for a username and password, which means our signalling address is not on their allowlist. Click2Call cannot answer that challenge on an outbound call, so the fix is always at the provider end — allowlist 52.63.154.234 rather than issuing credentials. While this is happening, callers hear “the number you have called is not available from this service”.

#### The profile will not save
The **VAPI Assistant ID** field is empty or the value is not a valid assistant UUID. Copy it from the Vapi dashboard rather than typing it.

#### The call connects but Vapi rejects it
Usually the Assistant ID belongs to a deleted assistant, or it was pasted with surrounding whitespace. Re-copy it and save the profile again.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the provider profile, so the call never leaves for the provider at all. Check the Profile column in Line Manager.

#### You need calls to terminate in the EU
The built-in profile uses the US host sip.vapi.ai. Vapi also runs sip.eu.vapi.ai. Contact [support](https://www.click2call.com.au/support/) and we will set up a custom SIP route rather than the built-in profile.

### Frequently Asked Questions

#### Where is my Assistant ID?
In the Vapi dashboard, opened against the assistant — it is a UUID. The GET /assistant endpoint returns it too.

#### Do I need to write code?
Not for routing. The assistant is dashboard-configured; code is only needed if you want custom tools. Compare with [OpenAI](https://www.click2call.com.au/help/how-to-connect-openai) and [xAI](https://www.click2call.com.au/help/how-to-connect-xai), where a webhook is mandatory.

#### Do I have to buy a number from Vapi?
No. Vapi does not sell Australian geographic numbers, so bringing a Click2Call number is normally the only way to put a Vapi assistant on a local landline or a [1300 number](https://www.click2call.com.au/1300-numbers/).

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

## Connecting LiveKit Cloud to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-livekit

Click2Call has a built-in LiveKit Cloud connection profile: give it your project subdomain and region and calls to your Australian number land in a LiveKit room. The work is mostly at the LiveKit end — a trunk, a dispatch rule, and an agent to answer.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### Before you start: this one needs code
LiveKit Cloud is real-time media infrastructure, not a hosted agent. Once the call lands in a LiveKit room, something has to join that room and speak to the caller — normally a **LiveKit Agents worker you write and deploy**. If you want an agent you configure in a dashboard with no server of your own, [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai) or [Synthflow](https://www.click2call.com.au/help/how-to-connect-synthflow) are the simpler choices.

### At a glance

Mandatory Click2Call fields**LiveKit Subdomain** and **Region**

Where Click2Call sends callssip:<subdomain>.<region>.sip.livekit.cloud:5060;transport=tcp

SubdomainYour project ID without the p_ prefix

Regione.g. us1, eu1

Also needed in LiveKitAn inbound trunk and a dispatch rule

Code requiredYes — an agent must join the room

Provider documentationLiveKit inbound SIP trunks

### Connecting LiveKit Cloud, Step by Step

1

#### Find your subdomain and region

Your SIP subdomain is the LiveKit project ID with the p_ prefix stripped off. Run lk project list --json and read the ProjectId field — a project ID of p_vjnxecm0tjk gives a subdomain of vjnxecm0tjk.
The region is the LiveKit region your project runs in. Region values look like us1 and eu1.

2

#### Create an inbound trunk

In the LiveKit Cloud dashboard open **Telephony → SIP trunks** and create a trunk with direction **Inbound**. List your Click2Call number in E.164 format.
If you leave the numbers list empty, LiveKit requires you to set either a username and password or an allowed-addresses list instead — it will not accept an unauthenticated trunk that matches everything.

Click2Call cannot present a username and password on an outbound INVITE, so the provider has to trust us by **IP allowlist**. Allowlist **52.63.154.234** — that is the address our switch sends INVITEs from. If a provider will only accept authenticated INVITEs, the connection has to run the other way round — the provider registers to Click2Call as the number, which is the generic method in [connecting an AI voice agent](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent).

3

#### Create a dispatch rule

LiveKit will not accept an inbound call without at least one **dispatch rule**, which decides which room the caller is placed into. Putting each caller in their own room is the usual starting point.

4

#### Make sure an agent is running

A LiveKit room with nobody in it is silence. Deploy a LiveKit Agents worker that joins the room and handles the conversation before you test.

5

#### Create the profile in Click2Call

In the Click2Call portal open **Voice → Profiles** and set **Connection Type** to **LiveKit Cloud**.
Enter the subdomain in the first field and the region in the second — both are mandatory and the profile will not save without them. Click2Call joins them into sip:<subdomain>.<region>.sip.livekit.cloud:5060;transport=tcp, shown under the fields.

6

#### Assign your number, then check the time zone

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The Default profile applies to every line with no profile assigned, and new numbers land on it automatically — a number left on Default will ignore everything you just configured. While you are in the profile, set the **Time Zone** to where the business operates: business hours, after-hours routing and queue schedules all read it.

7

#### Test the call

Ring the number from a mobile. The call should appear as a participant in a LiveKit room, and your agent should answer it.

### Troubleshooting

#### The provider replies 407 Proxy Authentication Required
The provider is challenging our INVITE for a username and password, which means our signalling address is not on their allowlist. Click2Call cannot answer that challenge on an outbound call, so the fix is always at the provider end — allowlist 52.63.154.234 rather than issuing credentials. While this is happening, callers hear “the number you have called is not available from this service”.

#### The profile will not save
Both the **Subdomain** and **Region** fields are mandatory. Fill in both, without the p_ prefix on the subdomain and without .sip.livekit.cloud on either.

#### LiveKit rejects the call
Either the inbound trunk does not match — the number is not listed and no authentication is configured — or there is no dispatch rule. LiveKit needs both before it will accept a call.

#### The call connects to silence
The room was created and the caller joined it, but no agent joined. Check that your LiveKit Agents worker is running and registered to the right room pattern.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the provider profile, so the call never leaves for the provider at all. Check the Profile column in Line Manager.

### Frequently Asked Questions

#### Where is my subdomain?
It is the project ID minus the p_ prefix. lk project list --json shows it, and so does the dashboard.

#### What region should I use?
Whichever region your LiveKit project runs in — values look like us1 and eu1. Click2Call shows the finished route once both fields are filled.

#### Do I need to write code?
Yes. LiveKit is media infrastructure, so you deploy an agent that joins the room. For a dashboard-only agent use [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai) or [Synthflow](https://www.click2call.com.au/help/how-to-connect-synthflow) instead.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Connecting xAI to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-xai

Click2Call has a built-in xAI connection profile, so the Click2Call side is a few clicks: create the profile, put your number on it and turn on encrypted audio. Then register the number with your Grok voice agent in the xAI console, and host the webhook that answers each call.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Before you start: this one needs code
You create the agent and register your number in the xAI console, but xAI only answers a call when **your own webhook** receives its realtime.call.incoming event and opens a WebSocket to start the conversation. You need somewhere to host that code. If you want an agent you set up entirely in a dashboard, [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai) or [Synthflow](https://www.click2call.com.au/help/how-to-connect-synthflow) are the simpler choices.

### At a glance

Click2Call profileConnection Type **xAI** — no other fields

Where Click2Call sends callssip:sip.voice.x.ai:5061;transport=tls

On the numberForce calls to use Secure Encrypted RTP (SRTP) — on

xAI phone numberDirect SIP, your number as +E.164 (e.g. +61721402648)

Allowed addresses (xAI)52.63.154.234 — Authentication left blank

Code requiredYes — a webhook plus a WebSocket connection

Provider documentationxAI SIP phone calls

### Connecting xAI, Step by Step

#### Part 1 — In the Click2Call portal
Create the xAI profile, put your number on it and turn on encrypted audio.

1

#### Create a new xAI profile

Log in to the portal and open **Voice → Profiles**. Under **Other Profiles**, click **Create New Profile** and set **Connection Type** to **xAI**. Give it a name you will recognise — in our example it is XAI Test.

2

#### Choose your number and save the profile

On the profile, set **Profile Caller ID** to the number the agent will answer — 61721402648 in our example. There is nothing else to type: the **Inbound SIP URI Route** already shows sip:sip.voice.x.ai:5061;transport=tls and the **Number Format** is set to +E.164 for you.
Tick **Recording Enabled** if you want Click2Call to record and transcribe the calls, then click **Save**.

3

#### Put the profile on your number

Go back to **Voice → Line Manager**. In the **Profile** column for your number, choose the xAI profile you just created.
New numbers start on the Default profile, and a number left on Default ignores everything you just set up — calls never leave Click2Call for xAI.

4

#### Open Voice Quality & Codecs for the number

In Line Manager, click the number to open its **Call Flow**. Open the settings menu and, under **Other Settings**, choose **Voice Quality & Codecs**.

5

#### Turn on encrypted audio (SRTP)

Tick **Force calls to use Secure Encrypted RTP?** and click **Save Settings**.
The portal warns that this can make calls fail if the other end is not set up for SRTP. xAI is — it takes calls over TLS with encrypted audio — so turn it on for the number connected to xAI. Leave it off on numbers that ring ordinary desk phones or softphones unless they are set up for SRTP.

#### Part 2 — In the xAI console
Create the voice agent and register your Click2Call number with it.

6

#### Create your voice agent

In the xAI console, select **Voice Agents** and click **Create agent**. You can start from a template such as Customer Support or Appointment Scheduler, or from scratch. Set up the agent’s instructions and voice, then **Publish** it.

7

#### Set up a phone number for the agent

Open the agent. On its **Configuration** tab, next to Set up a phone number to call your agent, click **Set up**.

8

#### Fill in the form with your Click2Call number

Choose the **Direct SIP** tab (not Twilio) and fill it in:

- **Name** — anything you like, for example Click2Call Demo.

- **Phone number** — your Click2Call number in international format with the plus sign: +61721402648 in our example.

- **SIP URI** — fills itself in, for example sip:+61721402648@sip.voice.x.ai;transport=tls. You do not need to copy it into Click2Call; the xAI profile already sends calls there.

- **Allowed addresses** — add 52.63.154.234, the address Click2Call sends calls from.

- **Authentication** — leave it blank. Click2Call is trusted by its address, so no username or password is needed for inbound calls.

Click **Add number**.
xAI shows a **signing secret** for the number once and never again. Store it before you close the screen — your webhook needs it to check that events really come from xAI.

#### Part 3 — Your webhook
The step that makes the agent actually pick up. This is code you host yourself.

9

#### Set up the webhook that answers each call

xAI does not answer a call on its own. When a call arrives it sends a realtime.call.incoming event to your webhook URL, and the call is only answered if your application responds. Your webhook needs to:

- Be set as the webhook URL for the number in xAI, and be reachable from the internet.

- Check the event’s signature with the signing secret, then read the call_id.

- Open a WebSocket to wss://api.x.ai/v1/realtime with the call_id and your xAI API key.

- Send session.update to set up the agent for the call, then response.create when it should start speaking.

xAI’s SIP documentation has the event format and example code. For how webhooks work on the Click2Call side — for example sending call details to your CRM — see [using the API and webhooks](https://www.click2call.com.au/help/webhooks-and-api-during-your-trial).
Without a working webhook the call reaches xAI, starts ringing and then drops about half a second later with **486 Rejected**. See Troubleshooting below.

10

#### Test the call

Ring your number from a mobile. Your webhook should log a realtime.call.incoming event, and the agent answers once your WebSocket session is open. The call also shows in your Click2Call call history.

### Troubleshooting

#### It rings, then drops after about half a second (486 Rejected)
The call is reaching xAI — it answers with 100 Trying and 180 Ringing — but then rejects it, because no application took the call. Check, in order: the number is registered in xAI as **Direct SIP** with your number in +E.164 format; a webhook URL is set for it; your webhook is receiving the realtime.call.incoming event; it reads the call_id and opens the WebSocket; and session.update and response.create are sent without errors or timeouts. xAI’s logs in the console show errors with routing, webhook delivery or starting the agent.

#### The provider replies 407 Proxy Authentication Required
xAI is asking our call for a username and password, which means 52.63.154.234 is not in the number’s **Allowed addresses**. Click2Call cannot answer that challenge, so add the address in xAI and leave Authentication blank. While this is happening, callers hear “the number you have called is not available from this service”.

#### xAI rejects the call before it rings
The **Allowed addresses** list does not include the address Click2Call is calling from. Add 52.63.154.234, or ask [support](https://www.click2call.com.au/support/) for the current address.

#### Calls fail as soon as they connect
Check that **Force calls to use Secure Encrypted RTP** is ticked under **Voice Quality & Codecs** for the number (step 5). xAI expects encrypted audio.

#### Webhook signature verification fails
The signing secret is only shown when the number is created. If it was not stored, add the number again in xAI to get a new one.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the xAI profile, so the call never leaves Click2Call. Check the Profile column in Line Manager.

### Frequently Asked Questions

#### Do I need to write code?
Yes — a webhook and a WebSocket. The xAI console creates the agent and registers the number, but a call is only answered when your webhook picks up the incoming-call event. Same shape as [OpenAI](https://www.click2call.com.au/help/how-to-connect-openai). For a dashboard-only agent, use [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai) or [Synthflow](https://www.click2call.com.au/help/how-to-connect-synthflow).

#### What does Direct SIP mean?
That the number is yours and arrives over your own SIP connection from Click2Call, rather than being a number xAI supplied (in xAI’s API this is origin: byo_trunk). xAI does not provide Australian numbers, so this is how an Australian number reaches a Grok voice agent.

#### Why port 5061 and TLS?
xAI takes SIP calls over TLS, with encrypted audio. The built-in profile already uses sip:sip.voice.x.ai:5061;transport=tls, so there is nothing to change on the profile — just turn on SRTP for the number (step 5).

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Connecting Twilio to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-twilio

If your call logic already lives in Twilio — a Studio Flow, an IVR, a Flex contact centre — but you want an Australian number with local porting and local support, the built-in Twilio Integration profile routes calls straight into your Twilio SIP Domain.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### At a glance

Mandatory Click2Call field**Twilio Subdomain** — the first label only

Where Click2Call sends callssip:<subdomain>.sip.twilio.com:5060;transport=tcp

Twilio productSIP Domain (Programmable Voice) — not Elastic SIP Trunking

AuthenticationIP Access Control List on the Twilio SIP Domain — add 52.63.154.234

Number format+E.164, set automatically

Code requiredNo, if you use a Studio Flow or TwiML Bin

Provider documentationTwilio: sending SIP into Twilio

### Connecting Twilio, Step by Step

1

#### Create a SIP Domain in Twilio

In the Twilio Console open **Voice → Manage → SIP Domains** and create a domain. The name you choose becomes <subdomain>.sip.twilio.com.
SIP domain names are unique across every Twilio account, not just yours, so the obvious short names are long gone. Something like acme-voice-au will usually be free.

2

#### Point the domain at your call logic

Set the domain’s **Voice Configuration** Request URL. Twilio fetches it when a call arrives and executes whatever TwiML comes back.
If you would rather not write code, point it at a **Studio Flow** or a **TwiML Bin** — both produce valid TwiML without a server of your own.

3

#### Secure the domain with an IP Access Control List

Twilio will not accept SIP traffic to a domain that has neither an IP Access Control List nor a Credential List. Create an **IP Access Control List** and add the Click2Call signalling addresses.
Use an IP Access Control List, not a Credential List. Click2Call cannot present a username and password on an outbound INVITE, so a Credential List alone will reject every call. Add **52.63.154.234** to the Access Control List — that is the address our switch sends INVITEs from.

4

#### Create the profile in Click2Call

In the Click2Call portal open **Voice → Profiles** and set **Connection Type** to **Twilio Integration**.
Enter only the first label in the **Twilio Subdomain** field — if your Twilio domain is acme-voice.sip.twilio.com, type acme-voice. The field is mandatory. Click2Call appends the rest and shows the finished route under the field.

5

#### Assign your number, then check the time zone

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The Default profile applies to every line with no profile assigned, and new numbers land on it automatically — a number left on Default will ignore everything you just configured. While you are in the profile, set the **Time Zone** to where the business operates: business hours, after-hours routing and queue schedules all read it.

6

#### Test the call

Ring the number from a mobile. Twilio should fetch your Voice Configuration URL and run the TwiML it returns. The Twilio Console call logs will show the request and any errors.

### Troubleshooting

#### The provider replies 407 Proxy Authentication Required
The provider is challenging our INVITE for a username and password, which means our signalling address is not on their allowlist. Click2Call cannot answer that challenge on an outbound call, so the fix is always at the provider end — allowlist 52.63.154.234 rather than issuing credentials. While this is happening, callers hear “the number you have called is not available from this service”.

#### The profile will not save
The **Twilio Subdomain** field is empty. It is mandatory. Enter only the first label, not the full hostname and not a sip: prefix.

#### Twilio rejects the call with 403 Forbidden
The IP Access Control List on the SIP domain does not include the address Click2Call is signalling from, or the domain has no ACL and no Credential List at all. Twilio requires at least one.

#### Twilio accepts the call but nothing happens
The Voice Configuration Request URL is missing, unreachable, or returning something that is not valid TwiML. The Twilio Console call logs show the exact response Twilio received.

#### You configured Elastic SIP Trunking and it does not work
Elastic SIP Trunking termination uses a host ending in pstn.twilio.com, which is a different product. The Click2Call profile routes to sip.twilio.com, so you need a **SIP Domain** under Voice → Manage.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the provider profile, so the call never leaves for the provider at all. Check the Profile column in Line Manager.

### Frequently Asked Questions

#### What goes in the Subdomain field?
Only the first label. For acme-voice.sip.twilio.com, enter acme-voice.

#### SIP Domain or Elastic SIP Trunking?
SIP Domain. Elastic SIP Trunking termination ends in pstn.twilio.com and is for sending calls out to the PSTN; a SIP Domain hands the call to your TwiML, Studio Flow or voice application, which is what you want here.

#### Do I need to write code?
Not necessarily — a Studio Flow or a TwiML Bin returns valid TwiML with no server of your own. You only need code if the call logic has to reach your systems.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Connecting Cloudonix to Your Phone Number

Source: https://www.click2call.com.au/help/how-to-connect-cloudonix

Cloudonix is a programmable layer between the carrier and whatever answers the call. Click2Call has a built-in Cloudonix connection profile, so the routing is one dropdown — the work is the voice application at their end.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated September 2026

### Cloudonix is a layer, not an agent
Cloudonix is programmable SIP middleware. It receives the call, runs a voice application you have written, and hands the call on — often to an AI provider such as Vapi or Retell. If all you want is one AI agent answering one number, connect that provider directly and skip the extra hop: [Vapi](https://www.click2call.com.au/help/how-to-connect-vapi), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai), [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs).

### At a glance

Mandatory Click2Call fieldNone — just pick the connection type

Where Click2Call sends callssip:trunk.cloudonix.com:5060;transport=tcp

AuthenticationIP allowlist on the Cloudonix inbound trunk — add 52.63.154.234

Number format+E.164, set automatically

Code requiredYes — a Cloudonix voice application

Provider documentationCloudonix developer resources

### Connecting Cloudonix, Step by Step

1

#### Create a Cloudonix domain

In the Cloudonix portal, create the domain this number belongs to. Each domain gets its own inbound SIP hostname, which appears in the information box at the top of the **Inbound Trunks** section — it looks like <uuid>.sip.cloudonix.net.
You need a separate Cloudonix SIP trunk for each domain, so plan the domain layout before you start wiring numbers up.

2

#### Configure the inbound trunk

In **Inbound Trunks**, set up the trunk that will receive calls from Click2Call and allowlist the Click2Call signalling addresses.
Click2Call cannot present a username and password on an outbound INVITE, so the provider has to trust us by **IP allowlist**. Allowlist **52.63.154.234** — that is the address our switch sends INVITEs from. If a provider will only accept authenticated INVITEs, the connection has to run the other way round — the provider registers to Click2Call as the number, which is the generic method in [connecting an AI voice agent](https://www.click2call.com.au/help/how-to-connect-ai-voice-agent).

3

#### Write the voice application

A Cloudonix voice application is a script that decides what happens to each call. To hand the call to an AI agent platform, use the <Dial><Service> verb.
Until an application is attached to the domain, calls arrive and go nowhere.

4

#### Create the profile in Click2Call

In the Click2Call portal open **Voice → Profiles** and set **Connection Type** to **Cloudonix**.
There are no extra fields. The **Inbound SIP URI Route** line already shows sip:trunk.cloudonix.com:5060;transport=tcp, and the dialled number arrives in +E.164 format for your Cloudonix application to match on.

5

#### Assign your number, then check the time zone

Open **Voice → Line Manager** and set the **Profile** column for your number to the profile you just created.
The Default profile applies to every line with no profile assigned, and new numbers land on it automatically — a number left on Default will ignore everything you just configured. While you are in the profile, set the **Time Zone** to where the business operates: business hours, after-hours routing and queue schedules all read it.

6

#### Test the call

Ring the number from a mobile and watch the Cloudonix call logs. You should see the call arrive and your voice application run.

### Troubleshooting

#### The provider replies 407 Proxy Authentication Required
The provider is challenging our INVITE for a username and password, which means our signalling address is not on their allowlist. Click2Call cannot answer that challenge on an outbound call, so the fix is always at the provider end — allowlist 52.63.154.234 rather than issuing credentials. While this is happening, callers hear “the number you have called is not available from this service”.

#### The call arrives at Cloudonix and stops
No voice application is attached to the domain, or the application is not matching the dialled number. Remember the number arrives in +E.164 format, with the leading plus.

#### Cloudonix rejects the call
The inbound trunk is not accepting traffic from the address Click2Call signals from. Ask [support](https://www.click2call.com.au/support/) for the current addresses and allowlist them.

#### Calls go to Click2Call voicemail instead
The number is still on the Default profile rather than the provider profile, so the call never leaves for the provider at all. Check the Profile column in Line Manager.

#### You are not sure you need Cloudonix at all
If one agent answers one number, you probably do not. Connect the AI provider directly with its own Click2Call profile and remove a hop from the call path.

### Frequently Asked Questions

#### What is Cloudonix for?
Programmable call logic between the carrier and whatever handles the call. It earns its place when routing decisions happen before the agent, when you want to swap AI providers without touching carrier config, or when several services share one number.

#### Do I need it for a single AI agent?
No. Connect the provider directly — [Vapi](https://www.click2call.com.au/help/how-to-connect-vapi), [Retell](https://www.click2call.com.au/help/how-to-connect-retell-ai), [ElevenLabs](https://www.click2call.com.au/help/how-to-connect-elevenlabs) and the rest all have their own built-in profile.

#### Are calls still recorded and transcribed?
Yes, provided **Recording Enabled** is ticked on the profile. Recording, transcription, summaries and sentiment all work as normal on the Click2Call side, stored in Australia and New Zealand. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/).

#### Can I use my existing business number?
Yes — [port it across](https://www.click2call.com.au/number-porting/) first, then assign it to the profile. Local and mobile numbers typically port in 5 to 10 business days.

## Setting Up AI Agents

Source: https://www.click2call.com.au/help/how-to-set-up-ai-agents

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

**AI Agents vs AI Receptionist — what is the difference?** The [AI Receptionist](https://www.click2call.com.au/help/how-to-set-up-ai-receptionist) is an automated call routing tool. It listens to what a caller says and transfers the call to the right department — a real person then answers. An **AI Agent** is fundamentally different: it holds a full, two-way conversation with the caller, answers questions, provides information about your business, and can handle entire calls without any human involvement. AI Agents are trained on your own business knowledge base.

AI Agents are conversational AI voice agents that answer incoming calls, greet callers, and respond to their questions in natural language — 24 hours a day, 7 days a week. This guide walks you through creating a Business Profile, configuring your first AI Agent, and assigning it to a phone number.

### How to Set Up an AI Agent, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your user credentials.

2

#### Navigate to AI Agents

In the top navigation bar, click **AI**. In the left-hand sidebar, click **AI Agents**. You will see the AI Agents overview page, which shows a blue information banner explaining that you can train AI Voice Agents by uploading documents to your Knowledge Base. Before you can create an agent, you must first set up a Business Profile.

3

#### Create your Business Profile

Click the **Create Business Profile** button. The Business Profile is the knowledge base your AI Agent will draw on when answering caller questions. The more detail you provide here, the more accurately and helpfully your agent will respond. The profile is divided into several sections.

Complete each section of the Business Profile:

- **Business Contact Details:** Enter your Business Name, Phone Number, Email, Website, and Physical Address. This information allows the agent to tell callers how to contact your business.

- **Business Category:** Enter your industry type, for example Telecommunications, Accounting, or Retail. This helps the AI understand the context of your business.

- **Business Description:** Write a clear description of your business and any important information you want the agent to share with callers. Include your key services, what makes your business different, and any details callers commonly ask about.

- **Operating Hours:** Enter your Regular Operating Hours (for example, Monday to Friday, 8am to 6pm) and your Public Holiday Hours. The agent can use this information to tell callers when you are open.

- **Products and Pricing:** List the products and services your business offers. You can also include pricing information such as call-out fees or hourly rates, and the payment options you accept (credit card, bank transfer, etc.).

- **Other Information:** This large free-text field (up to 65,535 characters) is where you can add FAQs and any other information you want the agent to know. Format it as question-and-answer pairs for best results — for example: Q: Do you offer after-hours support? A: Yes, emergency support is available 24/7 by calling our after-hours line.

Once all sections are complete, save the Business Profile before proceeding.

4

#### Create a new Agent

Return to the AI Agents page and click **Create a new Agent**. The Create New Agent form will open. At the top right of the form, use the **Enabled** dropdown to set when the agent should be active — for example, At all times, or only during specific hours.

Fill in the **Agent Profile** section:

- **Agent Name:** Give the agent a name that reflects its role, for example Support, Sales, or General Enquiries. This name is used internally in the portal to identify the agent.

- **Welcome Message:** This is the first thing the agent says when a caller connects. Keep it short and natural — for example: Hi, thanks for calling. How can I help you today? The agent will then listen and respond to whatever the caller says.

- **AI Voice Actor:** Choose the voice the agent will use. The default is Alice, which is recommended for conversational speech. The voice selection affects how natural and engaging the agent sounds to callers.

5

#### Configure Agent Call Flow Settings

Scroll down to the **Agent Call Flow Settings** section. This is where you define which phone lines connect to the agent and what happens if a caller asks to speak to a human.

Configure the two panels:

- **Incoming Call Routing:** Select which of your extensions or phone lines should connect directly to this agent. Hold Ctrl (or Command on Mac) and click to select multiple lines. Any call arriving on a selected line will be answered by this AI Agent.

- **If caller asks to speak to a human:** Choose what happens when a caller requests a human. You can keep them connected to the AI, or set a **Default Route** — a phone number or extension where the call will be transferred. Use the **Transfer Availability** dropdown to control when transfers are permitted (for example, only during business hours).

- **Follow call flow for the dialed number:** Toggle this on if you want the agent to follow the existing call flow rules for the dialled number rather than handling the call independently.

When you are satisfied with the settings, click **Create Agent** at the bottom right of the page.

6

#### Test the AI Agent

Call one of the phone lines you assigned to the agent from an external phone. The agent should answer with the Welcome Message you configured. Speak naturally and ask a question that your Business Profile should be able to answer — for example, your business hours, your address, or a question about your services. Verify that the agent responds correctly and sounds natural.

If the agent does not answer a question accurately, return to the Business Profile and add more detail to the relevant section. For frequently asked questions, the **Other Information** field is the most effective place to add specific Q&A pairs. Changes to the Business Profile take effect immediately — no need to recreate the agent.

Also test the human transfer scenario by saying "Can I speak to someone?" or "I'd like to talk to a person" during the call. Confirm the call is handled according to the Agent Transfer Options you configured.

### Frequently Asked Questions About AI Agents

#### What is the difference between an AI Agent and the AI Receptionist?

The AI Receptionist routes calls — it listens to what a caller says and transfers the call to a human in the right department. An AI Agent holds a full conversation with the caller, answers their questions, and can handle the entire call without any human involvement. AI Agents are trained on your Business Profile and knowledge base.

#### Do I need to create a Business Profile before I can set up an AI Agent?

Yes. The Business Profile must be created first. It is the knowledge base the AI Agent uses to answer caller questions. Without a Business Profile, the Create a new Agent button will not be available.

#### How does the AI Agent know what to say to callers?

The agent draws on the information you enter in the Business Profile — your contact details, business description, operating hours, products and pricing, and the Other Information field. The more detail you provide, the more accurately the agent can respond. For specific questions and answers, use the Other Information field and format your content as Q&A pairs.

#### Can I have more than one AI Agent?

Yes. You can create multiple agents, each with a different name, welcome message, voice, and call flow assignment. For example, you might have one agent for general enquiries and another for after-hours support, each assigned to different phone lines.

#### What happens if a caller asks to speak to a human?

This is controlled by the Agent Transfer Options in the Agent Call Flow Settings. You can configure the agent to stay on the call and continue the conversation, or to transfer the caller to a specific phone number or extension. You can also set the Transfer Availability to restrict when transfers are permitted — for example, only during business hours.

#### Can I choose the voice the AI Agent uses?

Yes. When creating the agent, the AI Voice Actor field lets you select from available voices. The default voice (Alice) is recommended for conversational speech. Different voices may suit different business contexts — a professional services firm might prefer a different tone to a casual retail business.

#### How do I update the information the agent uses to answer questions?

Edit your Business Profile at any time from the AI Agents section of the portal. Changes take effect immediately. You do not need to recreate the agent after updating the Business Profile.

#### Can the AI Agent take messages or book appointments?

The AI Agent is designed to answer questions and provide information based on your Business Profile. For more advanced workflows such as appointment booking, contact the Click2Call support team to discuss your requirements. Sending call details to a CRM is done by webhook or the API, set up by your own developer: see [Using the API and webhooks](https://www.click2call.com.au/help/webhooks-and-api-during-your-trial).

#### Is the AI Agent available 24/7?

You control when the agent is active using the Enabled dropdown when creating or editing the agent. You can set it to be active at all times, or restrict it to specific hours. This allows you to use the agent for after-hours coverage while routing calls to your team during business hours.

#### What is the character limit for the Other Information field?

The Other Information field in the Business Profile supports up to 65,535 characters. This is sufficient for a comprehensive FAQ document or a detailed knowledge base. For best results, structure the content as question-and-answer pairs so the AI can locate and deliver specific answers accurately.

## Using AI Speech Tools

Source: https://www.click2call.com.au/help/how-to-use-ai-speech

AI Features
3 min read

## Using AI Speech to Create Voice Recordings

AI Speech is Click2Call's text-to-speech tool. Type any message, choose a voice, and the system generates a professional audio recording instantly — ready to use as a voicemail greeting, auto-attendant announcement, after-hours message, or seasonal recording. No microphone, no re-recording, no waiting for someone to find a quiet room.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

### What is AI Speech used for?

AI Speech replaces the old way of creating phone system recordings — where someone would dial into a voicemail box and read a script out loud, often with background noise or multiple takes. With AI Speech, you type the message you want callers to hear, and the AI reads it in a natural, professional voice. Common uses include voicemail greetings, auto-attendant welcome messages, out-of-hours announcements, public holiday messages, and seasonal recordings such as Christmas closures.

### How to Create a Recording with AI Speech, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your user credentials.

2

#### Navigate to AI Speech

In the top navigation bar, click **AI**. In the left-hand sidebar, click **AI Speech**. The Create AI Voice Recording form will load.

3

#### Choose a Gender and Voice Actor

Use the **Gender** dropdown to select Female or Male. Then use the **Voice Actor** dropdown to choose the specific voice you want. The default voice is Alice, which is recommended for conversational speech and works well for most business recordings. Different voices suit different contexts — a warm, friendly voice works well for a welcome greeting, while a clear, measured voice suits an after-hours announcement.

4

#### Type your Recording Text

Type the message you want the AI to speak into the **Recording Text** field. Write it exactly as you want it to sound — the AI will read it word for word. Use commas, full stops, and other punctuation to control the pacing and add natural pauses between phrases. A comma produces a short pause; a full stop produces a longer one.

Below are some example scripts to get you started:

Voicemail Greeting

"You've reached the voicemail of Acme Plumbing. We're unable to take your call right now. Please leave your name, number, and a brief message, and we'll get back to you as soon as possible. Thank you."

After-Hours Message

"Thank you for calling. Our office is currently closed. Our business hours are Monday to Friday, 8am to 5pm. Please call back during business hours, or leave a message and we will return your call the next business day."

Christmas Closure

"Thank you for calling. Our office is closed for the Christmas and New Year period from the 24th of December, and will reopen on the 6th of January. We wish you a wonderful holiday season, and look forward to speaking with you in the new year."

Auto-Attendant Welcome

"Welcome to Acme Plumbing. For Sales, say Sales. For Support, say Support. Or stay on the line and we will connect you to our team."

**Tip:** To add pauses to the voice recording, use commas, full stops, and other punctuation. Reading your script aloud before generating it is a good way to check the pacing feels natural.

5

#### Generate and save the recording

Click the **Generate AI Voice** button. The portal will process your text and produce an audio file. You can preview the recording before saving it. Once you are happy with the result, save it to your account. The recording will then be available to assign to a voicemail box, auto-attendant, call flow, or any other feature in your phone system that plays an audio message to callers.

If the pacing or emphasis does not sound quite right, adjust the punctuation in your script and regenerate. Adding a comma before a key word will cause the AI to pause slightly, giving that word more weight. Splitting a long sentence into two shorter sentences with a full stop between them will also improve the natural flow of the recording.

### Frequently Asked Questions About AI Speech

#### What can I use AI Speech recordings for?

AI Speech recordings can be used anywhere in your phone system that plays a pre-recorded message to callers. Common uses include voicemail greetings, auto-attendant welcome messages, after-hours announcements, on-hold messages, public holiday closures, and seasonal messages such as Christmas and Easter closures.

#### Do I need any special equipment or a microphone?

No. AI Speech is entirely text-based. You type your message in the portal and the AI generates the audio file. There is no need for a microphone, a recording studio, or a quiet room. This makes it easy to update your recordings at any time, from any device.

#### How do I make the recording sound more natural?

Punctuation controls the pacing. Commas create short pauses, full stops create longer pauses, and ellipses (...) can create a deliberate pause for effect. Write your script the way you would naturally speak it, using short sentences and plain language. Read it aloud yourself before generating it — if it sounds awkward when you say it, it will sound awkward when the AI reads it too.

#### Can I choose different voices?

Yes. The Voice Actor dropdown offers a selection of voices across both Female and Male genders. The default voice Alice is recommended for conversational speech. Try a few different voices with your script to find the one that best suits your business's tone.

#### How do I update a seasonal message, like a Christmas greeting?

Simply return to AI Speech, type your new message, generate a new recording, and replace the existing one in your call flow or voicemail settings. Because the process takes only a minute or two, you can update seasonal messages quickly each year without needing to call anyone or book a recording session.

#### Can I generate a recording in a language other than English?

The available languages depend on the voice actors offered in the portal. Type your script in the desired language and select a voice that supports it. Contact the Click2Call support team if you need assistance with a specific language.

#### Where does the generated recording get saved?

Once generated and saved, the recording is stored in your Click2Call account and becomes available to assign within your phone system — for example, as a voicemail greeting, an auto-attendant prompt, or an on-hold message in a call flow.

#### Can I regenerate a recording if I am not happy with it?

Yes. Simply adjust your script text — tweak the punctuation, rephrase a sentence, or try a different voice actor — and click Generate AI Voice again. You can generate as many versions as you need before saving the final result.

#### Is there a character limit on the Recording Text field?

The Recording Text field is suitable for standard phone system messages. For best results, keep recordings concise — callers generally prefer short, clear messages. A typical voicemail greeting or auto-attendant prompt is between 20 and 60 words.

#### How is AI Speech different from the AI Receptionist or AI Agents?

AI Speech is a recording tool — it generates a static audio file from text that you write. The [AI Receptionist](https://www.click2call.com.au/help/how-to-set-up-ai-receptionist) is a live call routing tool that listens to callers and transfers them to the right department. [AI Agents](https://www.click2call.com.au/help/how-to-set-up-ai-agents) are conversational voice agents that hold full, two-way conversations with callers. AI Speech simply creates the audio files that may be used within those and other phone system features.

## Setting Up AI Voicemail

Source: https://www.click2call.com.au/help/how-to-set-up-ai-voicemail

Greetings

AI Voicemail lets you create professional, consistent voicemail greetings for every extension in your organisation — without anyone having to record their own message. You write the script once, choose a voice, and the system automatically personalises the greeting for each person using their name. Every caller hears the same polished, on-brand experience regardless of whose voicemail they reach.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated August 2026

### Why use AI Voicemail instead of recording your own greeting?

The traditional approach — dialling into a voicemail box and recording a message — produces inconsistent results across a team. Some staff record clear, professional greetings; others record theirs in a noisy environment, forget to update them, or never set them up at all. AI Voicemail solves this by letting an administrator set a single script that applies to every extension automatically. The voice is consistent, the wording is consistent, and each greeting is personalised with the individual's name — all from one place in the portal.

### How to Set Up AI Voicemail, Step by Step

1

#### Log in to the portal

Navigate to portal.click2call.com.au and sign in with your user credentials. You will need administrator access to configure AI Voicemail for your account.

2

#### Navigate to AI Voicemail

In the top navigation bar, click **AI**. In the left-hand sidebar, click **AI Voicemail**. The AI Voicemail configuration page will load.

3

#### Enable AI Voicemail

At the top right of the page you will see a toggle switch. Click it to enable AI Voicemail for your account. When the toggle is green and on, AI-generated greetings will be used across your extensions instead of any individually recorded messages.

4

#### Choose a Gender and AI Voice Actor

Under **AI Message Recordings**, use the **Gender** dropdown to select Female or Male, then choose a specific voice from the **AI Voice Actor** dropdown. The default voice is Alice. This voice will be used for all voicemail greetings across your organisation, so choose one that reflects your business's tone — professional, friendly, or neutral.

5

#### Write your Unavailable and Busy messages

There are two message fields to complete:

- **Unavailable Message:** Played when the extension is not answered — for example, when the person is away from their desk or outside business hours. The default script is: "You have reached the voicemail of MAILBOXNAME. Please leave your message after the tone."

- **Busy Message:** Played when the extension is active on another call. The default script is: "MAILBOXNAME is currently busy. Please leave your message after the tone."

**The MAILBOXNAME placeholder:** Wherever you type `MAILBOXNAME` in your script, the system will automatically replace it with the name entered against each extension or line. This means one script covers your entire team — each person hears their own name in the greeting without you needing to create individual recordings.

You can customise both scripts to match your business's style. Keep the wording clear and concise — callers typically hear the greeting for only a few seconds before the tone. Here are some example variations:

Unavailable — Formal

"You have reached the voicemail of MAILBOXNAME. Please leave your name, number, and a brief message, and we will return your call as soon as possible."

Unavailable — Friendly

"Hi, you've reached MAILBOXNAME. I'm not available right now, but leave me a message and I'll get back to you shortly."

Busy

"MAILBOXNAME is on another call at the moment. Please leave a message after the tone and we'll call you back."

6

#### Preview and save your greetings

Click **Preview Voicemail Messages** to hear how both the Unavailable and Busy greetings will sound before applying them. This lets you check the pacing, wording, and voice before your team or callers hear them. If anything sounds off, adjust the script — adding commas or full stops will create natural pauses — then preview again.

When you are satisfied, click **Save Voicemail Greetings** at the bottom right of the page. The AI-generated greetings will immediately apply to all extensions in your account. No individual setup is required per extension — the system handles personalisation automatically using each person's name.

### Frequently Asked Questions About AI Voicemail

#### What is the MAILBOXNAME placeholder and how does it work?

MAILBOXNAME is a special placeholder you include in your voicemail script. When the system generates a greeting for a specific extension or line, it automatically replaces MAILBOXNAME with the name assigned to that extension in the portal. This means you write one script and every person in your organisation gets a personalised greeting with their own name — without any additional setup.

#### What is the difference between the Unavailable Message and the Busy Message?

The Unavailable Message plays when a call is not answered — for example, when the person is away from their desk, outside business hours, or has not picked up within the ring timeout. The Busy Message plays when the extension is already active on another call. Callers hear different greetings depending on the reason their call was not connected, which gives a more professional and informative experience.

#### Does AI Voicemail apply to all extensions automatically?

Yes. Once you save the AI Voicemail greetings, they apply across all extensions in your account. Individual staff members do not need to configure anything themselves. The system uses the name entered against each extension to personalise the greeting automatically.

#### Can individual users still record their own voicemail greeting?

When AI Voicemail is enabled, the AI-generated greetings take precedence. If you need a specific extension to use a custom recording, contact the Click2Call support team to discuss your options.

#### Can I choose a different voice for different departments?

The AI Voicemail configuration applies a single voice across all extensions. If you need different voices for different departments or teams, contact the Click2Call support team to discuss your requirements.

#### How do I make the greeting sound more natural?

Use punctuation to control pacing. Commas create a short pause; full stops create a longer pause. Read your script aloud before saving — if it sounds rushed or awkward when you say it, add punctuation to slow it down. The Preview Voicemail Messages button lets you hear the result before it goes live.

#### What happens if a person's name is not set on their extension?

If no name has been entered against an extension, the MAILBOXNAME placeholder may be read literally or left blank, depending on the system configuration. To ensure every greeting sounds correct, make sure all extensions have a name assigned in the portal before enabling AI Voicemail.

#### Can I update the voicemail script at any time?

Yes. Return to the AI Voicemail page, update the script, preview it, and save again. The new greeting will apply to all extensions immediately. This makes it easy to refresh your voicemail wording without any individual action required from your team.

#### How is AI Voicemail different from AI Speech?

AI Voicemail is specifically designed to manage voicemail greetings across all extensions in your account, with automatic personalisation using each person's name. [AI Speech](https://www.click2call.com.au/help/how-to-use-ai-speech) is a more general text-to-speech tool used to create individual audio recordings for use anywhere in your phone system — such as auto-attendant messages, on-hold announcements, or seasonal recordings.

#### Do I need to set up AI Voicemail for each user individually?

No. AI Voicemail is configured once at the account level by an administrator. The settings apply to all extensions automatically. This is one of the key advantages over the traditional approach of asking each team member to record their own greeting — it requires no action from individual users and ensures a consistent result across the entire organisation.

## Ring First, Then Let the AI Take a Message

Source: https://www.click2call.com.au/help/how-to-set-up-answer-agent

AI Features
5 min read

## How to Ring Your Phone First, Then Let the AI Take a Message

The Answer Agent is a smart replacement for voicemail. Your phone rings first, and if you cannot get to it the AI answers in a natural voice, asks for the caller’s name, number and reason for calling — waiting for each answer — and emails you the details with a transcript. You can write its introduction and questions yourself and pick the voice.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Setting Up the AI Answer Agent, Step by Step

1

#### Decide how long your phone rings first

Go to **Voice → Line Manager** and click your number to open its Call Flow page. Open the **Incoming Calls** dropdown and choose **Voice Mail**. Set **Call Ringing Time (in seconds)** to how long you want to be able to answer before the AI picks up — the default is 20 seconds. On the same page, tick **Send callers to the AI Answer Agent (instead of voicemail)**, then save.

2

#### Tell it where to email the messages

Still on the **Voice Mail** page, enter your email address in Send a copy of my voicemail messages to the following email address (use a semicolon between several addresses). This is the address your call summaries and transcripts are delivered to. You can also set a per-number address in the **Line Email** column on the Line Manager page.

3

#### Create your business profile

Go to **AI → Answer Agent (Beta)** and click **Create Business Profile**. This holds your business details so the agent can answer simple questions about you. If you only want it to take messages, you can keep the profile brief.

4

#### Choose the mode and the voice

On the General tab, set **Answering mode** to Message only if you just want a smart message-taker, or Answer questions and take messages if it should also answer questions from your business profile. Then pick a **Voice actor** and click **Generate preview** to hear it before you save.

5

#### Write your introduction

The **Welcome message** box is your introduction — replace the default with your own wording, for example: “Hi, you’ve reached Kat at Acme. I’m Maggie, her virtual assistant. Kat can’t get to the phone just now — may I take a few details and she’ll get back to you?” Type `{$biz}` anywhere in the message to have your business name inserted automatically.

6

#### Choose the questions it asks

Under **Fields to Collect**, each row is one question the agent asks, and it waits for an answer before moving on. The defaults are exactly what most businesses want: Full name of the caller, Best contact number, and Message or what they need help with. Edit the wording in the Description box to change how a question is asked, set the Type (Text, Email, Phone or Appointment), tick Required, and use the buttons above the table to add Email Address, Account Number, Company Name, Service Address or a Custom Field.

7

#### Set the closing behaviour and save

Tick **Confirm details before finalising the message** if you want the agent to read the details back to the caller and confirm them before it finishes — this is how the closing works; there is no separate closing script to write. Optionally enable **Appointment Scheduling** further down if you want callers to be able to book a time. Click **Save Details**. Your messages will now arrive by email, and each call is also listed under **AI → Recordings** with its transcript and summary.

**Good to know:** The Answer Agent takes messages. If instead you want callers routed to different people or departments by what they say, that is the [AI Receptionist](https://www.click2call.com.au/help/how-to-set-up-ai-receptionist). Many businesses use the Receptionist during the day and the Answer Agent after hours. Settings can be account-wide or per number — use the Settings Scope dropdown at the top of the Answer Agent page.

**Good to know:** The Answer Agent (Beta) can also book appointments while it takes a call. See [Letting the AI Book Appointments](https://www.click2call.com.au/help/ai-appointment-booking).

## Letting the AI Book Appointments

Source: https://www.click2call.com.au/help/ai-appointment-booking

When it answers a call, the Answer Agent (Beta) can offer the caller times you are free and book an appointment. You set the rules, your hours and your services, and bookings appear in its calendar.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated October 2026

### Before you start

Set up the Answer Agent first, so it answers your calls. See [Setting Up the AI Answer Agent](https://www.click2call.com.au/help/how-to-set-up-answer-agent).

### Turn on booking

- Go to **AI → Answer Agent (Beta)**.
- At **Settings for**, choose **Account defaults**, or one number if only that number should take bookings.
- Open the **Appointments** tab and tick **Enable appointment scheduling**.
- Set the options below, then click **Save changes**.

### Booking settings

| Setting | What it does |
| Appointment mode | Optional takes messages as normal and books only when the caller asks. Required books an appointment with every message. |
| Default duration | How long an appointment lasts, in minutes. The default is 60. |
| Minimum notice | How far ahead a booking must be, in minutes. 1,440 minutes is 24 hours. |
| Slot interval | The spacing between start times: 15, 30 or 60 minutes. |
| Options to offer | How many times the AI suggests. The default is one. |
| Email reminder | How many minutes before the appointment a reminder is set. 0 means no reminder. |

### Set your hours and time zone

Under **Availability**:

- **Timezone** starts on Pacific/Auckland. Change it to your own, for example Australia/Sydney, Australia/Brisbane or Australia/Perth, or appointments will be offered at the wrong times.
- **Working days & hours** start at Monday to Friday, 9am to 5pm.
- **Regular breaks & busy hours** start with a 12:30 to 1:30pm lunch break. Click **+ Add break** for more.
- **Treat NZ public holidays as unavailable** uses New Zealand holidays only. In Australia, leave it off and add your public holidays yourself (see below).

#### Australian public holidays

Add them as custom holiday dates: open the number in **Voice → Line Manager**, choose **Other Settings → Time Schedules**, and click **Click here to add your own custom holiday dates**. You can also block a single day in the calendar with **Add blocked time**.

### Services with different lengths

If your services take different amounts of time, tick **Use service-specific appointment durations** under **Services**. The AI asks the caller which service they want and books the right length.

- Click **Add service** and enter a category, the service name, a short description the AI can say, and its length in minutes. Untick **Active** to hide a service.
- Or click **Import CSV** to load a list. The columns are `category`, `service_name`, `description` and `duration_minutes`.

### The calendar

Click **Open calendar** to see bookings by week or as an agenda.

- **Add appointment** to book one yourself, with the caller’s name and number, notes, and a status: Confirmed, Tentative, Busy or Cancelled.
- **Add blocked time** to stop the AI booking a period, such as a public holiday or a day off.

The calendar shows your available hours, appointments, breaks and blocked time, busy times from an external calendar, and holidays in different colours.

**Good to know:** Check the time zone first. It is the most common reason for appointments offered at the wrong time.

## Recording, Transcription and AI Analysis: Free vs Premium

Source: https://www.click2call.com.au/help/ai-settings-free-vs-premium

AI Settings is where you turn on call recording for the whole account and choose what the AI does with each call: transcripts, summaries, sentiment and profanity detection. Most of it is free. AI Premium adds speed, accuracy and more.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated December 2026

### Turn it on

- Go to **AI → Settings**.
- Under **Call recording**, tick **Enable account-wide call recording**.
- Under **Transcription & analysis**, tick what you want.
- Click **Save changes**.

Account-wide recording records calls on every number. If you only want some numbers recorded, for example the sales line but not the owner's direct number, leave the account-wide box unticked and turn recording on for each line instead, under **Voice → Line Manager**, **Other Settings → Call Recording**. See [viewing call recordings](https://www.click2call.com.au/help/how-to-view-call-recordings) for the per-line settings.

The AI can only work on calls that were recorded. Transcripts, summaries, sentiment and profanity detection all start from the recording, so a call made while recording was off has nothing to analyse. Voicemail transcripts are the exception: they work from the voicemail message itself.

| Setting | What it does |
| Transcribe calls | Turns call recordings into text. |
| Transcribe voicemail | Turns voicemail messages into text. |
| Analyse sentiment | Rates the tone of each conversation. |
| Generate call summaries | Writes the main points of each call. |
| Detect profanity | Flags swearing in conversations. |

You find the results in **AI → Recordings**: search by number or by words said on the call, play the recording, and read the summary and transcript.

Each recorded call gets a written transcript, a short summary of two sentences or so, and a score showing how the conversation went. Auto language translation is included in the free tier too. The same results appear on **Account → Records**, where the icons next to each call open the sentiment, play the recording and show the transcript. If you use webhooks, the AI Analysis webhook sends the summary and transcript to your own system once processing finishes.

### What these settings feed

Several other AI tools read the same transcripts, so they only work once these settings are on:

- **AI → Reports** charts sentiment by user, call categories, call length by user and names spoken. It needs sentiment and summaries turned on. See [AI call reports](https://www.click2call.com.au/help/ai-call-reports).
- **AI → Alerts** emails you when chosen words are said, a call back is promised, swearing is detected or a caller sounds unhappy. It needs recording and transcription on.
- **AI → Custom Queries** asks the AI your own question about every call, such as “Did the caller book a job?”. It also needs recording and transcription on.

### Free vs AI Premium

| Feature | Free | AI Premium |
| Recording, transcript and summary by email | Within about an hour | Within about an hour |
| Sentiment, profanity, translation, alerts and custom query answers | Included; can take several hours | Priority, usually within minutes |
| Voicemail transcripts | Included | Included |
| Who said what (speaker identification) | Not included | Included |
| Most accurate transcription model | Not included | Included |
| Transcribe older recordings | Not included | The past 12 months |
| Custom queries | 1 | Up to 5 |

AI Premium is $10 + GST per billing cycle. It changes how fast and how accurately your calls are written up after they end. The AI receptionist and the voices stay the same: all 48 voices are on every plan.

**Who Premium suits:**

- Tradies and service businesses who call leads back quickly.
- Teams that review calls for quality or training.
- Anyone who wants the last 12 months of calls searchable.

**To upgrade:**

- Log in to the portal and go to **AI → Settings**. If you have changed any settings on the page, click **Save changes** first.
- Click **Upgrade to AI Premium**.
- Two Premium-only settings now appear: **Identify individual speakers** and **Transcribe historical recordings**. Tick the ones you want and save.

**What changes with Premium:**

- **Speed.** An office that uses alerts to call back unhappy customers the same morning needs transcripts within minutes, not hours. Alerts and custom query answers can only arrive once the transcript is done.
- **Who said what.** Speaker identification splits the transcript by speaker. That matters when you check what a staff member promised a customer, or settle a dispute about a quote given on the phone.
- **Older calls.** If recording was on before you turned transcription on, Premium can transcribe recordings from the past 12 months, so they become searchable by the words said.
- **More questions.** The free tier allows 1 custom query. Premium allows up to 5, for example one each for bookings, complaints, product interest, quotes given and follow-ups.

Recordings, transcripts, summaries and everything else the AI produces are stored on servers in Australia and New Zealand, on both tiers. See [AI voice tools](https://www.click2call.com.au/ai-voice-tools/) for the full feature list.

### Telling callers they are recorded

To comply with Australian law, the people on a call must know it is being recorded. To tell callers, open the number in **Voice → Line Manager**, choose **Other Settings → Call Recording** and tick the option to play a message before the call starts.

Callers then hear a short recording notice before they are connected. Staff should know too: let them know recording is on before you switch it on, and mention it when you call customers out, since outgoing calls are recorded as well.

### If something is missing

- **No transcript on a call.** Check the call was recorded. If recording is per line, the line the call used may not have it on. The emailed transcript arrives within about an hour of the call if email copies are on; in the portal, allow longer on the free tier.
- **AI reports are empty.** Turn on **Analyse sentiment** and **Generate call summaries**.
- **You can’t find the Premium-only settings.** They only appear after you click **Upgrade to AI Premium**.

**Good to know:** To stop a staff login deleting recordings, edit the login under **Account → Logins** and tick **Prevent recording deletion**.

## AI Call Reports, Alerts and Custom Queries

Source: https://www.click2call.com.au/help/ai-call-reports

Three AI tools in the portal read your call transcripts. **Reports** turn them into charts: how calls felt, what they were about, how long each person spends on the phone, and who was named. **Alerts** email you when something needs attention. **Custom Queries** answer your own question about every call. This guide covers all three.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### Before you start

All three tools work from call transcripts, so call recording and transcription must be on. Turn them on under **AI → Settings**, or turn recording on for single lines only. See [Recording, Transcription and AI Analysis](https://www.click2call.com.au/help/ai-settings-free-vs-premium) and [Call Recording](https://www.click2call.com.au/help/how-to-view-call-recordings).

- **Reports** also need **Analyse sentiment** and **Generate call summaries** ticked.
- **Alerts** and **Custom Queries** can only run once the AI analysis of a call is done. On the free tier that can take several hours. AI Premium ($10 + GST per billing cycle) gives it priority, usually within minutes. This is separate from the emailed recording, transcript and summary, which arrive within about an hour of the call.
- A call made while recording was off has nothing to analyse, so it won’t appear in reports, alerts or query answers.

### AI call reports: charts of sentiment, categories and call length

- Go to **AI → Reports**.
- Choose the **Range**: the past month, the past week, a specific month, or a custom date range.
- Choose the **Calls**: all, inbound, outbound or queue calls.
- Click **Run report**, then pick a report, or **All reports**.

| Report | Shows |
| Sentiment by user | Each person’s average sentiment score, above or below the average for the calls you chose. |
| Category volume | How many calls fell into each category the AI found. |
| Call length by user | Each person’s average call length. |
| Speaking names | The names of people who spoke on calls. |
| Mentioned names | Names mentioned during calls. |

Previous months include the whole month; the current month runs to today.

A few ways an Australian business might use them. A trades office runs **Category volume** on last month’s inbound calls to see how much of the phone time goes on quotes versus existing jobs. A practice manager compares **Call length by user** on queue calls to spot who is carrying the load. A score below average in **Sentiment by user** isn’t proof of a problem on its own: play a few of that person’s calls in **AI → Recordings** before drawing conclusions.

For call counts, missed calls and billing detail rather than AI analysis, use [Reports and Records](https://www.click2call.com.au/help/how-to-use-reports-and-records). For what is happening right now, use the [live call dashboard](https://www.click2call.com.au/help/how-to-use-live-call-dashboard).

### AI alerts: email alerts from your calls

AI Alerts reads each transcript and emails you when something needs attention: words you choose, a promised call back, swearing, or a caller who sounds unhappy.

- Go to **AI → Alerts** and tick **Enable email alerts**.
- Choose the recipients: **Use account email addresses** (this follows any later change to them), or **Use custom recipients** and add each address.
- Choose the triggers below.
- Click **Save changes**.

| Trigger | Sends an alert when |
| Keywords or phrases | Any of your words or phrases is said. Separate them with commas. |
| Follow-up actions | The AI hears an action agreed on a call, such as a promised call back. |
| Profanity detected | Swearing is detected. |
| Negative sentiment | Dissatisfaction or frustration is above the threshold you set, for example 30%. |

For example, a keyword list of `cancel, refund, complaint` sends the office manager an email whenever a customer raises one of those words, so someone can ring back the same day. **Follow-up actions** catches the “I’ll call you back this afternoon” promises that are easy to forget. Start with a negative sentiment threshold around 30% and raise it if you get too many emails.

Turning alerts off keeps your recipients and triggers, so you can turn them back on later.

### Custom queries: ask the AI the same question about every call

A custom query is a question the AI answers about every call from its transcript, such as “Did the caller book a job?” or “What product did they ask about?”. The answers are saved with each call. The free tier has 1 query; AI Premium has up to 5.

- Go to **AI → Custom Queries** and click **Create query**.
- Give it a **Name** and, if you like, a **Description**.
- Write the **Question**, and any **Additional instructions** to guide the answer.
- Choose the **Response type** (below).
- Make sure **Enabled** is ticked, and click **Save changes**.

| Response type | The answer is |
| Free text | A short written answer. |
| Single choice | One of the choices you list. |
| Multiple choice | Any of the choices you list, with a minimum and maximum number. |
| Yes / No | Yes or no. |
| Score | A score between a minimum and maximum you set. |
| Number | A number. |
| Support ticket | A support-ticket style summary of the call. |

Pick the narrowest response type that fits. “Did the caller book a job?” works best as **Yes / No**. “Which service did they ask about?” works best as **Single choice** with your list of services, so the answers can be counted. Use **Additional instructions** to settle edge cases, for example “Count a booking only if a date was agreed.”

Each call’s answers are saved with its AI analysis. If you use webhooks, they are sent as `custom_responses` in the call summary. See [Using the API and Webhooks](https://www.click2call.com.au/help/webhooks-and-api-during-your-trial).

To free up a slot, archive a query instead of deleting it. A query that already has results can be archived: click **Archive query**, it stops running, its past answers stay, and the slot is free for a new query.

### If something is missing

- **Reports are empty.** Turn on **Analyse sentiment** and **Generate call summaries** under **AI → Settings**. Only calls after that point are analysed.
- **No alert arrived.** Check that the line the call used is recorded, that transcription is on, and that the alert recipients are right. On the free tier, allow several hours.
- **You can’t create another query.** All your slots are in use. Archive one, or upgrade to AI Premium for up to 5.

## Geo Routing: Send Callers to Their Nearest Location

Source: https://www.click2call.com.au/help/ai-geo-routing

If your business has several locations, Geo Routing asks each caller for their address or postcode and connects them to the nearest one.

Reviewed by [Royce Clark](https://www.click2call.com.au/about/), Director · Updated November 2026

### When to use it

Geo Routing suits a business with one advertised number and several branches, depots or stores, where callers don't know which one is closest. A plumbing business with depots across Sydney, for example, can put one number on its vans and website. A caller who says “Castle Hill” is put through to the nearest depot, without having to pick from a menu. If callers already know which branch they want, a simple [auto attendant menu](https://www.click2call.com.au/help/how-to-set-up-call-flow) works too. See the [three-depot plumbing example](https://www.click2call.com.au/case-studies/plumbing-business-cloud-pbx/) for a full set-up.

### What callers hear

The caller hears your greeting and says their suburb, address or postcode. Geo Routing works out which of your locations is nearest and connects the call to that location's number. If it can't match what the caller said, the call goes to your default location, so nobody is left without an answer.

### Set your locations

- Go to **AI → Geo Routing**.
- Under **Locations**, click **Add location**. Enter the address and postcode, an optional name, and choose where calls for that location go.
- Tick **Make this the default location** on one of them. It takes calls when no location can be matched.
- Click **Save location**. Repeat for each location.

To load many at once, click **Import** and choose a CSV or TSV file with a header row and the columns Address, Post Code and Number (Label is optional), up to 5 MB.

#### Planning your locations

- **Use the real street address and postcode** of each site, since that is what distance is measured from. Give each one a clear name, such as Parramatta depot, so you can tell them apart later.
- **Send each location's calls where a person will answer.** To ring everyone at a branch, point the location at a number or extension that has its own [ring group](https://www.click2call.com.au/help/how-to-create-ring-group).
- **Make your busiest site or head office the default.** It takes every call that can't be placed, including callers outside your area.

The import file needs one row per location under the header row. It's easiest to build in a spreadsheet and save as CSV.

### Choose the numbers and hours

- Under **Routing settings**, choose the incoming numbers that use Geo Routing.
- Choose the **Routing hours**, for example at all times or outside work hours.
- Click **Save routing settings**.

Pick the hours to match how you work. A chain of stores that are all open during the day would route at all times. A business whose office answers everything in the day, but whose sites each have their own after-hours contact, would route outside work hours only. Routing hours follow the time zone in the line's profile, which starts on Brisbane time, so check it if you're in another state.

### The greeting

Under **Greeting**, write what callers hear (up to 500 characters), for example “Please tell me your suburb or postcode so I can connect you to your nearest store.” Choose a voice, click **Preview greeting** to hear it, then **Save greeting**.

Keep it short and tell callers exactly what to say. Start with your business name, so they know they've reached the right place, then ask one clear question: “Thanks for calling Harbourside Plumbing. To reach your nearest depot, please say your suburb or postcode.” Asking for a suburb or postcode usually works better than a full address, which takes longer to say.

### Test before you rely on it

- Call your number from a mobile and say a suburb near each location. Check each call reaches the right site.
- Say something that can't be matched, such as a town interstate, and check the call reaches your default location.
- Call outside your routing hours to check the number's usual settings take over.

If calls reach the wrong site, check the address and postcode saved for each location. If Geo Routing doesn't answer at all, check the number is ticked under **Routing settings** and that you called within the routing hours.

**Good to know:** Work hours and other routing hours come from the number’s [time schedules](https://www.click2call.com.au/help/how-to-configure-business-hours).

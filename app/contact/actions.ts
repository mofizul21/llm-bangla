"use server";

export type ContactState = {
  status: "idle" | "sent" | "invalid" | "failed";
  message: string;
  /** What the visitor typed, so a failed attempt does not wipe the form. */
  values?: { name: string; email: string; message: string };
};

export async function sendMessage(_previous: ContactState, form: FormData): Promise<ContactState> {
  const read = (field: string) => String(form.get(field) ?? "").trim();
  const values = { name: read("name"), email: read("email"), message: read("message") };
  const sent: ContactState = { status: "sent", message: "ধন্যবাদ! আপনার বার্তা পৌঁছে গেছে।" };

  // People never see this field, so only a bot fills it in. Let the bot think it worked.
  if (read("website")) return sent;

  if (!values.name || values.name.length > 100) {
    return { status: "invalid", message: "আপনার নাম লিখুন (সর্বোচ্চ ১০০ অক্ষর)।", values };
  }
  if (values.email.length > 200 || !/^[^\s@<>,;"]+@[^\s@<>,;"]+\.[^\s@<>,;"]+$/.test(values.email)) {
    return { status: "invalid", message: "ইমেইল ঠিকানাটি ঠিক নেই। আবার দেখুন।", values };
  }
  if (!values.message || values.message.length > 5000) {
    return { status: "invalid", message: "বার্তা লিখুন (সর্বোচ্চ ৫০০০ অক্ষর)।", values };
  }

  const failed: ContactState = {
    status: "failed",
    message: "দুঃখিত, বার্তাটি পাঠানো যায়নি। একটু পরে আবার চেষ্টা করুন।",
    values,
  };
  const { RESEND_API_KEY, CONTACT_TO_EMAIL } = process.env;
  if (!RESEND_API_KEY || !CONTACT_TO_EMAIL) {
    console.error("Contact form: RESEND_API_KEY or CONTACT_TO_EMAIL is not set.");
    return failed;
  }

  try {
    const response = await fetch("https://api.resend.com/emails", {
      method: "POST",
      headers: { Authorization: `Bearer ${RESEND_API_KEY}`, "Content-Type": "application/json" },
      body: JSON.stringify({
        from: "LLM Bangla <onboarding@resend.dev>",
        to: CONTACT_TO_EMAIL,
        reply_to: values.email,
        subject: `LLM Bangla contact: ${values.name.replace(/\s+/g, " ")}`,
        text: `Name: ${values.name}\nEmail: ${values.email}\n\n${values.message}`,
      }),
      signal: AbortSignal.timeout(10_000),
    });
    if (response.ok) return sent;
    console.error("Contact form: Resend answered", response.status, await response.text());
  } catch (error) {
    console.error("Contact form: could not reach Resend.", error);
  }
  return failed;
}
